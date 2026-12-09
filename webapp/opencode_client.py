"""Talk to the local OpenCode V2 service without exposing its credentials."""

from __future__ import annotations

import base64
import http.client
import ipaddress
import json
import os
import re
import subprocess
import time
from contextlib import suppress
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import SplitResult, quote, urlencode, urlsplit


WEBAPP_DIR = Path(__file__).resolve().parent
REQUEST_TIMEOUT = 5
CATALOG_TIMEOUT = 12
DEFAULT_REWRITE_TIMEOUT = 180

MESSAGES = {
    "opencode_setup_required": "Install Node.js and the OpenCode discovery helper.",
    "opencode_invalid_url": "OPENCODE_BASE_URL must be auto or a loopback HTTP(S) URL without credentials.",
    "opencode_unavailable": "No running OpenCode V2 service could be reached.",
    "opencode_auth_required": "OpenCode rejected the service credentials.",
    "opencode_incompatible": "The OpenCode service did not report a V2 version.",
    "opencode_no_models": "OpenCode has no available chat models. Connect a provider with /connect.",
    "opencode_model_unavailable": "Select an available OpenCode chat model.",
    "opencode_workspace_not_found": "OpenCode could not find the configured workspace.",
    "opencode_timeout": "The OpenCode request timed out.",
    "opencode_request_failed": "The OpenCode request failed.",
    "opencode_rate_limited": "OpenCode hit a model usage limit.",
    "opencode_provider_error": "The selected model provider rejected the request.",
    "opencode_invalid_response": "OpenCode returned an empty or invalid response.",
    "opencode_changed_regions": "The OpenCode rewrite changed code, URLs, paths, or frontmatter.",
}


class OpenCodeError(Exception):
    def __init__(self, code: str, detail: str | None = None) -> None:
        self.code = code
        super().__init__(detail or MESSAGES[code])


def _rewrite_timeout() -> float:
    try:
        seconds = int(os.environ.get("OPENCODE_TIMEOUT", DEFAULT_REWRITE_TIMEOUT))
    except ValueError:
        seconds = DEFAULT_REWRITE_TIMEOUT
    return min(max(seconds, 30), 600)


def _error_detail(payload: dict[str, Any]) -> str:
    """Keep a short provider message for the fallback notice."""
    message = payload.get("message")
    if not isinstance(message, str):
        return ""
    message = re.sub(r"[\x00-\x1f\x7f]+", " ", message)
    message = re.sub(r"(?i)\b(?:bearer|basic)\s+\S+", "[redacted]", message)
    return " ".join(message.split())[:300]


@dataclass(frozen=True)
class OpenCodeModel:
    provider_id: str
    model_id: str
    name: str
    directory: str | None
    workspace_only: bool

    @property
    def key(self) -> str:
        return f"{self.provider_id}/{self.model_id}"

    def ref(self) -> dict[str, str]:
        return {"providerID": self.provider_id, "id": self.model_id}


def _discover() -> tuple[str, str | None]:
    try:
        result = subprocess.run(
            ["node", str(WEBAPP_DIR / "opencode-helper" / "discover.mjs")],
            capture_output=True,
            timeout=REQUEST_TIMEOUT,
        )
    except FileNotFoundError:
        raise OpenCodeError("opencode_setup_required") from None
    except subprocess.TimeoutExpired:
        raise OpenCodeError("opencode_timeout") from None
    except OSError:
        raise OpenCodeError("opencode_unavailable") from None

    if result.returncode == 2:
        raise OpenCodeError("opencode_setup_required")
    if result.returncode == 3:
        raise OpenCodeError("opencode_auth_required")
    if result.returncode:
        raise OpenCodeError("opencode_unavailable")
    try:
        endpoint = json.loads(result.stdout)
        if endpoint is None:
            raise OpenCodeError("opencode_unavailable")
        url = endpoint["url"]
        authorization = endpoint["headers"].get("authorization")
        if isinstance(url, str) and (authorization is None or isinstance(authorization, str)):
            return url, authorization
    except (AttributeError, KeyError, TypeError, ValueError):
        pass
    raise OpenCodeError("opencode_invalid_response")


def _loopback_url(url: str) -> SplitResult:
    try:
        target = urlsplit(url)
        hostname = target.hostname or ""
        target.port  # Validate the port before opening a connection.
        loopback = hostname == "localhost" or ipaddress.ip_address(hostname).is_loopback
    except ValueError:
        raise OpenCodeError("opencode_invalid_url") from None
    if (
        not loopback or target.scheme not in ("http", "https")
        or target.username is not None or target.query or target.fragment
    ):
        raise OpenCodeError("opencode_invalid_url")
    return target


def _read_json(response: http.client.HTTPResponse) -> dict[str, Any]:
    if response.headers.get_content_type() == "application/json":
        try:
            payload = json.loads(response.read())
            if isinstance(payload, dict):
                return payload
        except (ValueError, RecursionError):
            pass
    raise OpenCodeError("opencode_invalid_response")


def _data_object(payload: dict[str, Any]) -> dict[str, Any]:
    data = payload.get("data")
    if not isinstance(data, dict):
        raise OpenCodeError("opencode_invalid_response")
    return data


def _data_rows(payload: dict[str, Any]) -> list[dict[str, Any]]:
    data = payload.get("data")
    if not isinstance(data, list) or not all(isinstance(row, dict) for row in data):
        raise OpenCodeError("opencode_invalid_response")
    return data


def _rewrite_text(text: Any) -> str:
    if not isinstance(text, str) or not text.strip():
        raise OpenCodeError("opencode_invalid_response")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        raise OpenCodeError("opencode_invalid_response") from None
    return text


class OpenCodeClient:
    def __init__(self, url: str, authorization: str | None) -> None:
        self.target = _loopback_url(url)
        self.headers = {"Accept": "application/json"}
        if authorization:
            self.headers["Authorization"] = authorization
        self.version = ""

    @classmethod
    def connect(cls) -> OpenCodeClient:
        url = os.environ.get("OPENCODE_BASE_URL", "").strip() or "auto"
        if url == "auto":
            url, authorization = _discover()
        else:
            password = os.environ.get("OPENCODE_PASSWORD") or os.environ.get("OPENCODE_SERVER_PASSWORD")
            authorization = None
            if password:
                credentials = base64.b64encode(f"opencode:{password}".encode("utf-8")).decode("ascii")
                authorization = f"Basic {credentials}"

        client = cls(url, authorization)
        try:
            version = client._request("GET", "/api/info").get("version")
        except OpenCodeError as exc:
            if exc.code in ("opencode_invalid_response", "opencode_request_failed"):
                raise OpenCodeError("opencode_incompatible") from None
            raise
        if not isinstance(version, str) or not re.fullmatch(r"2\.\d+(?:\.\d+)?(?:[-+][\w.+-]+)?", version):
            raise OpenCodeError("opencode_incompatible")
        client.version = version
        return client

    def _request(
        self,
        method: str,
        path: str,
        body: dict[str, Any] | None = None,
        *,
        deadline: float | None = None,
    ) -> dict[str, Any]:
        timeout = REQUEST_TIMEOUT if deadline is None else deadline - time.monotonic()
        if timeout <= 0:
            raise OpenCodeError("opencode_timeout")
        headers = self.headers.copy()
        payload = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            payload = json.dumps(body).encode("utf-8")

        # http.client connects directly and does not follow redirects.
        connection_type = http.client.HTTPSConnection if self.target.scheme == "https" else http.client.HTTPConnection
        connection = connection_type(self.target.hostname, self.target.port, timeout=timeout)
        try:
            connection.request(method, self.target.path.rstrip("/") + path, body=payload, headers=headers)
            with connection.getresponse() as response:
                if response.status in (401, 403):
                    raise OpenCodeError("opencode_auth_required")
                if response.status == 404 and response.headers.get_content_type() == "application/json":
                    error = _read_json(response)
                    tag = error.get("_tag")
                    if tag in ("ModelNotFoundError", "ProviderNotFoundError"):
                        raise OpenCodeError("opencode_model_unavailable")
                    if tag == "LocationNotFoundError":
                        raise OpenCodeError("opencode_workspace_not_found")
                    raise OpenCodeError("opencode_request_failed", _error_detail(error))
                if response.status == 503:
                    raise OpenCodeError("opencode_unavailable")
                if response.status == 204:
                    return {}
                if response.status == 429:
                    raise OpenCodeError("opencode_rate_limited", _error_detail(_read_json(response)) or None)
                if response.status == 502 and response.headers.get_content_type() == "application/json":
                    error = _read_json(response)
                    detail = _error_detail(error)
                    code = "opencode_rate_limited" if error.get("reason") == "rate_limit" else "opencode_provider_error"
                    raise OpenCodeError(code, detail or None)
                if not 200 <= response.status < 300:
                    raise OpenCodeError("opencode_request_failed")
                return _read_json(response)
        except TimeoutError:
            raise OpenCodeError("opencode_timeout") from None
        except (OSError, http.client.HTTPException):
            raise OpenCodeError("opencode_unavailable") from None
        finally:
            connection.close()

    def models(self) -> dict[str, OpenCodeModel]:
        deadline = time.monotonic() + CATALOG_TIMEOUT
        models, default_directory = self._list_models(None, deadline)
        workspace = os.environ.get("OPENCODE_WORKSPACE", "").strip() or str(WEBAPP_DIR.parent)
        workspace = os.path.abspath(os.path.expanduser(workspace))
        if default_directory and os.path.normcase(os.path.abspath(default_directory)) == os.path.normcase(workspace):
            return models

        try:
            workspace_models, _ = self._list_models(workspace, deadline)
        except OpenCodeError as exc:
            if exc.code == "opencode_workspace_not_found" and models:
                return models
            raise
        return {**workspace_models, **models}

    def _list_models(self, workspace: str | None, deadline: float) -> tuple[dict[str, OpenCodeModel], str | None]:
        query = "?" + urlencode({"location[directory]": workspace}) if workspace else ""
        catalog = self._request("GET", f"/api/model{query}", deadline=deadline)
        providers = _data_rows(self._request("GET", f"/api/provider{query}", deadline=deadline))
        integrations = _data_rows(self._request("GET", f"/api/integration{query}", deadline=deadline))
        providers_by_id = {row["id"]: row for row in providers if isinstance(row.get("id"), str)}
        connected = {
            row["id"] for row in integrations
            if isinstance(row.get("id"), str) and isinstance(row.get("connections"), list)
            and any(isinstance(connection, dict) and not connection.get("status") for connection in row["connections"])
        }

        location = catalog.get("location")
        directory = location.get("directory") if isinstance(location, dict) else None
        directory = directory if isinstance(directory, str) and directory else workspace
        models = {}
        for row in _data_rows(catalog):
            provider_id, model_id = row.get("providerID"), row.get("id")
            if not (isinstance(provider_id, str) and provider_id and isinstance(model_id, str) and model_id):
                continue
            if row.get("enabled") is not True or row.get("type") not in (None, "", "chat"):
                continue
            provider = providers_by_id.get(provider_id, {})
            integration = provider.get("integrationID")
            if isinstance(integration, str) and integration:
                available = integration in connected
            elif provider.get("activation") == "auto":
                # Claude Agent uses its provider ID for the connection.
                available = provider_id in connected
            else:
                available = provider.get("activation") == "enabled"
            free = provider_id == "opencode" and (model_id == "free" or model_id.endswith("-free"))
            if available or free:
                name = row.get("name")
                model = OpenCodeModel(
                    provider_id=provider_id,
                    model_id=model_id,
                    name=name if isinstance(name, str) and name else model_id,
                    directory=directory,
                    workspace_only=workspace is not None,
                )
                models[model.key] = model
        return models, directory

    def rewrite(self, model_key: Any, prompt: str) -> str:
        models = self.models()
        if not models:
            raise OpenCodeError("opencode_no_models")
        model = models.get(model_key) if isinstance(model_key, str) else None
        if model is None:
            raise OpenCodeError("opencode_model_unavailable")

        deadline = time.monotonic() + _rewrite_timeout()
        if not model.workspace_only:
            try:
                response = self._request(
                    "POST", "/api/experimental/generate/text", {"prompt": prompt, "model": model.ref()},
                    deadline=deadline,
                )
                return _rewrite_text(_data_object(response).get("text"))
            except OpenCodeError as exc:
                # The server's default location can have models absent from its base config.
                if exc.code != "opencode_model_unavailable" or not model.directory:
                    raise
        return self._rewrite_in_session(model, prompt, deadline)

    def _rewrite_in_session(self, model: OpenCodeModel, prompt: str, deadline: float) -> str:
        deny_tools = [{"action": "*", "resource": "*", "effect": "deny"}]
        session = _data_object(self._request(
            "POST", "/api/session",
            {"title": "Humanizer rewrite", "location": {"directory": model.directory}, "permissions": deny_tools},
            deadline=deadline,
        ))
        session_id = session.get("id")
        if not isinstance(session_id, str) or not session_id.startswith("ses"):
            raise OpenCodeError("opencode_invalid_response")

        session_path = f"/session/{quote(session_id, safe='')}"
        resource = f"/api{session_path}"
        submitted = False
        try:
            if session.get("permissions") != deny_tools:
                raise OpenCodeError("opencode_invalid_response")
            self._request("POST", f"{resource}/model", {"model": model.ref()}, deadline=deadline)
            submitted = True
            admitted = _data_object(self._request("POST", f"{resource}/prompt", {"text": prompt}, deadline=deadline))
            prompt_id = admitted.get("id")
            if not isinstance(prompt_id, str) or not prompt_id:
                raise OpenCodeError("opencode_invalid_response")
            self._request("POST", f"/api/experimental{session_path}/wait", deadline=deadline)
            messages = _data_rows(self._request("GET", f"{resource}/message?limit=200&order=desc", deadline=deadline))
            text = self._session_text(messages, prompt_id, model)
            submitted = False
            return text
        finally:
            if submitted:
                with suppress(OpenCodeError):
                    self._request("POST", f"{resource}/interrupt", deadline=time.monotonic() + 2)
            with suppress(OpenCodeError):
                self._request("DELETE", resource, deadline=time.monotonic() + 2)

    @staticmethod
    def _session_text(messages: list[dict[str, Any]], prompt_id: str, model: OpenCodeModel) -> str:
        # A new, tool-free session should fit in one page. Only use this prompt's turn.
        turn = []
        for message in messages:
            if message.get("type") == "user":
                if message.get("id") != prompt_id:
                    raise OpenCodeError("opencode_invalid_response")
                break
            if message.get("type") in ("idle", "assistant"):
                turn.append(message)
        else:
            raise OpenCodeError("opencode_invalid_response")
        if not turn or turn[0].get("type") != "idle":
            raise OpenCodeError("opencode_invalid_response")
        if turn[0].get("outcome") != "succeeded":
            raise OpenCodeError("opencode_request_failed")

        assistant = next((message for message in turn[1:] if message.get("type") == "assistant"), {})
        selected = assistant.get("model")
        if not isinstance(selected, dict) or any(selected.get(key) != value for key, value in model.ref().items()):
            raise OpenCodeError("opencode_invalid_response")
        if assistant.get("error") or assistant.get("finish") in ("length", "content-filter", "error", "tool-calls"):
            raise OpenCodeError("opencode_request_failed")
        parts = assistant.get("content")
        if not isinstance(parts, list) or not all(isinstance(part, dict) for part in parts):
            raise OpenCodeError("opencode_invalid_response")
        texts = [part.get("text") for part in parts if part.get("type") == "text"]
        if not all(isinstance(text, str) for text in texts):
            raise OpenCodeError("opencode_invalid_response")
        return _rewrite_text("\n".join(texts))

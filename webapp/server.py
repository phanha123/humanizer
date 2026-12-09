"""HTTP server for the Bilingual Humanizer Web App.

Runs on localhost with zero external web-framework dependencies and automatic
error handling for malformed requests, oversized inputs, and port conflicts.
"""

from __future__ import annotations

import argparse
import json
import mimetypes
import os
import socket
import sys
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from webapp.humanizer_engine import HumanizerEngine, MAX_INPUT_CHARS
from webapp.opencode_client import OpenCodeClient, OpenCodeError
from webapp.samples import get_all_samples
from webapp.skill_parser import SkillSpec


STATIC_DIR = Path(__file__).resolve().parent / "static"
MAX_BODY_BYTES = 256 * 1024  # 256 KB


def build_app_state() -> tuple[SkillSpec, HumanizerEngine, list[dict[str, str]]]:
    spec = SkillSpec()
    engine = HumanizerEngine(spec)
    samples = get_all_samples(spec)
    return spec, engine, samples


class HumanizerRequestHandler(BaseHTTPRequestHandler):
    server_version = "HumanizerWeb/4.0"

    # Attached by server setup
    spec: SkillSpec
    engine: HumanizerEngine
    samples: list[dict[str, str]]

    def log_message(self, format: str, *args: Any) -> None:
        # Clean concise request logs
        sys.stdout.write(f"[humanizer] {self.address_string()} - {format % args}\n")
        sys.stdout.flush()

    def _send_json(self, status: int, payload: dict[str, Any]) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _send_error_json(self, status: int, code: str, message: str) -> None:
        self._send_json(status, {"ok": False, "error": {"code": code, "message": message}})

    def _read_json_body(self) -> dict[str, Any]:
        raw_len = self.headers.get("Content-Length")
        if raw_len is None:
            raise ValueError("Missing Content-Length header.")
        try:
            length = int(raw_len)
        except ValueError as exc:
            raise ValueError("Invalid Content-Length header.") from exc
        if length <= 0:
            raise ValueError("Request body is empty.")
        if length > MAX_BODY_BYTES:
            raise OverflowError(f"Request body exceeds {MAX_BODY_BYTES // 1024} KB limit.")

        raw = self.rfile.read(length)
        try:
            parsed = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError(f"Invalid JSON payload: {exc}") from exc
        if not isinstance(parsed, dict):
            raise ValueError("JSON body must be an object.")
        return parsed

    def _serve_static(self, rel_path: str) -> None:
        clean_rel = rel_path.lstrip("/") or "index.html"
        target = (STATIC_DIR / clean_rel).resolve()
        if not str(target).startswith(str(STATIC_DIR.resolve())) or not target.is_file():
            self._send_error_json(HTTPStatus.NOT_FOUND, "not_found", f"Resource not found: /{clean_rel}")
            return

        ctype, _ = mimetypes.guess_type(str(target))
        if not ctype:
            ctype = "application/octet-stream"
        if ctype.startswith("text/") or ctype == "application/javascript":
            ctype = f"{ctype}; charset=utf-8"

        data = target.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path in ("/api/health", "/health"):
            self._send_json(
                HTTPStatus.OK,
                {
                    "ok": True,
                    "version": self.spec.version,
                    "pattern_count": len(self.spec.patterns),
                    "max_input_chars": MAX_INPUT_CHARS,
                },
            )
            return

        if path == "/favicon.ico":
            self.send_response(HTTPStatus.NO_CONTENT)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return

        if path == "/api/patterns":
            self._send_json(HTTPStatus.OK, {"ok": True, **self.spec.metadata_dict()})
            return

        if path == "/api/samples":
            self._send_json(HTTPStatus.OK, {"ok": True, "samples": self.samples})
            return

        if path in ("/api/opencode/status", "/api/opencode/models"):
            try:
                client = OpenCodeClient.connect()
                models = client.models()
            except OpenCodeError as exc:
                self._send_error_json(HTTPStatus.SERVICE_UNAVAILABLE, exc.code, str(exc))
                return
            payload: dict[str, Any] = {
                "ok": True,
                "status": "ready" if models else "no_models",
                "version": client.version,
                "model_count": len(models),
            }
            if path == "/api/opencode/models":
                payload["models"] = [
                    {"id": model.key, "providerID": model.provider_id, "modelID": model.model_id, "name": model.name}
                    for model in models.values()
                ]
            self._send_json(HTTPStatus.OK, payload)
            return

        if path == "/" or not path.startswith("/api/"):
            self._serve_static("index.html" if path == "/" else path)
            return

        self._send_error_json(HTTPStatus.NOT_FOUND, "not_found", f"Unknown endpoint: {path}")

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/api/humanize":
            self._send_error_json(HTTPStatus.NOT_FOUND, "not_found", f"Unknown endpoint: {parsed.path}")
            return

        try:
            body = self._read_json_body()
            text = body.get("text", "")
            language = str(body.get("language", "auto"))
            mode = str(body.get("mode", "auto"))
            voice_sample = str(body.get("voice_sample", "") or "")
            llm_config = body.get("llm") if isinstance(body.get("llm"), dict) else None

            result = self.engine.humanize(
                text=text,
                language=language,
                mode=mode,
                voice_sample=voice_sample,
                llm_config=llm_config,
            )
            self._send_json(HTTPStatus.OK, {"ok": True, "result": result})
        except OverflowError as exc:
            self._send_error_json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, "payload_too_large", str(exc))
        except ValueError as exc:
            self._send_error_json(HTTPStatus.BAD_REQUEST, "invalid_input", str(exc))
        except Exception as exc:  # noqa: BLE001 - Catch-all prevents raw HTML tracebacks
            self._send_error_json(HTTPStatus.INTERNAL_SERVER_ERROR, "internal_error", f"Unexpected error: {exc}")


def find_available_port(host: str, preferred_port: int, max_tries: int = 10) -> int:
    for offset in range(max_tries):
        candidate = preferred_port + offset
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            # Windows treats SO_REUSEADDR as permission to share a live port,
            # which let several Humanizer processes answer on port 8000.
            if os.name == "nt":
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
            else:
                sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind((host, candidate))
                return candidate
            except OSError:
                continue
    raise OSError(f"No available port found in range {preferred_port}..{preferred_port + max_tries - 1}")


class HumanizerHTTPServer(ThreadingHTTPServer):
    allow_reuse_address = os.name != "nt"
    daemon_threads = True

    def server_bind(self) -> None:
        if os.name == "nt":
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def create_server(host: str = "127.0.0.1", port: int = 8000) -> ThreadingHTTPServer:
    spec, engine, samples = build_app_state()

    class BoundHandler(HumanizerRequestHandler):
        pass

    BoundHandler.spec = spec
    BoundHandler.engine = engine
    BoundHandler.samples = samples

    last_error: OSError | None = None
    for _ in range(10):
        actual_port = find_available_port(host, port)
        try:
            return HumanizerHTTPServer((host, actual_port), BoundHandler)
        except OSError as exc:
            # Another process can take the port between the probe and bind.
            last_error = exc
            if port == 0:
                raise
            port = actual_port + 1
    raise OSError(f"No available port found in range {port}..{port + 9}") from last_error


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the Bilingual Humanizer web server.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8000, help="Preferred port (default: 8000)")
    args = parser.parse_args()

    server = create_server(host=args.host, port=args.port)
    bound_host, bound_port = server.server_address
    print(f"Humanizer v{server.RequestHandlerClass.spec.version} listening at http://{bound_host}:{bound_port}")
    print(f"Loaded {len(server.RequestHandlerClass.spec.patterns)} patterns from SKILL.md")
    sys.stdout.flush()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Humanizer server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

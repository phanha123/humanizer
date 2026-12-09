"""Automated tests for SKILL.md parser, bilingual engine, and HTTP server."""

from __future__ import annotations

import json
import socket
import sys
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from webapp.humanizer_engine import HumanizerEngine, detect_language
from webapp.samples import get_all_samples
from webapp.server import create_server, find_available_port
from webapp.skill_parser import SkillSpec


class TestSkillParser(unittest.TestCase):
    def setUp(self) -> None:
        self.spec = SkillSpec()

    def test_parses_all_26_patterns_and_categories(self) -> None:
        self.assertEqual(self.spec.version, "4.0.0")
        self.assertEqual(len(self.spec.patterns), 26)
        self.assertEqual([c["code"] for c in self.spec.categories], ["A", "B", "C", "D", "E", "F"])
        self.assertTrue(self.spec.patterns[8].weak_alone)
        self.assertFalse(self.spec.patterns[1].weak_alone)
        self.assertIn("delve", [w.lower() for w in self.spec.patterns[12].watch_for])
        self.assertGreaterEqual(len(self.spec.readme_examples), 2)


class TestBilingualEngine(unittest.TestCase):
    def setUp(self) -> None:
        self.spec = SkillSpec()
        self.engine = HumanizerEngine(self.spec)

    def test_english_readme_hero_example(self) -> None:
        hero = next(s for s in get_all_samples(self.spec) if s["id"] == "readme-shared-drafts")
        res = self.engine.humanize(hero["before"])
        self.assertEqual(res["language"], "en")
        self.assertNotIn("Let that sink in", res["after"])
        self.assertNotIn("🚀", res["after"])
        self.assertNotIn("—", res["after"])
        self.assertIn("final_v7.docx", res["after"])
        self.assertGreater(res["metrics"]["tells_found"], 0)

    def test_vietnamese_ai_text(self) -> None:
        vi_text = (
            "Câu hỏi rất hay! Dưới đây là tổng quan về hệ thống:\n\n"
            "Đây không chỉ là một công cụ, mà còn là một bước ngoặt lớn giúp nâng tầm hiệu suất. "
            "Hãy cùng tìm hiểu cách hoạt động — với tốc độ nhanh hơn 40% — qua đó thể hiện cam kết đổi mới. "
            "Hãy suy ngẫm về điều đó. Hy vọng điều này hữu ích!"
        )
        res = self.engine.humanize(vi_text)
        self.assertEqual(res["language"], "vi")
        self.assertNotIn("Câu hỏi rất hay!", res["after"])
        self.assertNotIn("Hy vọng điều này hữu ích!", res["after"])
        self.assertNotIn("Hãy suy ngẫm về điều đó", res["after"])
        self.assertNotIn("—", res["after"])
        self.assertIn("40%", res["after"])
        self.assertTrue(res["facts_preserved"]["ok"])

    def test_protects_code_and_urls(self) -> None:
        text = (
            "Great question! Use `git clone https://github.com/blader/humanizer` — and delve into the docs at "
            "https://example.com/some-path/with--dashes.\n\n"
            "```bash\npython scripts/validate-package.py --strict\n```"
        )
        res = self.engine.humanize(text)
        self.assertIn("`git clone https://github.com/blader/humanizer`", res["after"])
        self.assertIn("https://example.com/some-path/with--dashes", res["after"])
        self.assertIn("python scripts/validate-package.py --strict", res["after"])
        self.assertNotIn("Great question!", res["after"])

    def test_voice_sample_overrides_dash_rule(self) -> None:
        sample = "I like quick notes — short and direct — without much ceremony — really."
        text = "Additionally, the update — announced yesterday — improves startup time. Let that sink in."
        res = self.engine.humanize(text, voice_sample=sample)
        self.assertTrue(res["voice_profile"]["uses_dashes"])
        self.assertIn("—", res["after"])
        self.assertNotIn("Let that sink in", res["after"])

    def test_informal_human_text_preserved(self) -> None:
        rant = "lol idk bro, tried restarting it twice — still broken tbh, lmk when fixed"
        res = self.engine.humanize(rant)
        self.assertTrue(res["informal_preserved"])
        self.assertEqual(res["after"], rant)

    def test_llm_missing_key_falls_back_cleanly(self) -> None:
        res = self.engine.humanize(
            "Great question! Let's dive into why caching matters.",
            llm_config={"enabled": True, "provider": "openai", "api_key": ""},
        )
        self.assertIsNotNone(res["fallback_notice"])
        self.assertNotIn("Great question!", res["after"])

    def test_language_detection(self) -> None:
        self.assertEqual(detect_language("Xin chào, đây là văn bản tiếng Việt."), "vi")
        self.assertEqual(detect_language("Hello, this is a plain English paragraph."), "en")


class TestHttpServer(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server = create_server(host="127.0.0.1", port=0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()

    def _get_json(self, path: str) -> tuple[int, dict]:
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))

    def test_health_patterns_samples(self) -> None:
        status, health = self._get_json("/api/health")
        self.assertEqual(status, 200)
        self.assertTrue(health["ok"])
        self.assertEqual(health["pattern_count"], 26)

        status, patterns = self._get_json("/api/patterns")
        self.assertEqual(status, 200)
        self.assertEqual(len(patterns["patterns"]), 26)

        status, samples = self._get_json("/api/samples")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(samples["samples"]), 5)

    def test_does_not_share_a_port_that_is_already_listening(self) -> None:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as held:
            held.bind(("127.0.0.1", 0))
            held.listen()
            held_port = held.getsockname()[1]
            if held_port >= 65535:
                self.skipTest("No adjacent port available for this check")
            self.assertNotEqual(find_available_port("127.0.0.1", held_port, max_tries=2), held_port)
            server = create_server(host="127.0.0.1", port=held_port)
            try:
                self.assertNotEqual(server.server_address[1], held_port)
            finally:
                server.server_close()

    def test_humanize_post_and_error_handling(self) -> None:
        req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/humanize",
            data=json.dumps({"text": "Great question! Let's dive in. It's not just fast, it's reliable."}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        self.assertTrue(data["ok"])
        self.assertNotIn("Great question!", data["result"]["after"])

        # Empty text -> 400 JSON error
        bad_req = urllib.request.Request(
            f"http://127.0.0.1:{self.port}/api/humanize",
            data=json.dumps({"text": "   "}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            urllib.request.urlopen(bad_req)
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()

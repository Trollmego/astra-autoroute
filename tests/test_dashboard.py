"""Exercise the CLI and parser with isolated, synthetic Codex records."""

import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "astra-autoroute" / "scripts"
sys.path.insert(0, str(SCRIPTS))

import dashboard


OPENING = (
    "**Selected reasoning level: Medium (worker target).**\n"
    "**Refined prompt:** PrivateExampleText\n"
    "**Routing profile: Economy.**"
)


def record(kind, day=8, **payload):
    return {"timestamp": f"2026-06-{day:02d}T13:15:00Z", "type": kind, "payload": payload}


def tokens(count, day=8, **usage):
    info = {"total_token_usage": {"total_tokens": count, **usage}, "last_token_usage": {"total_tokens": count}}
    return record("event_msg", day, type="token_count", info=info)


def message(text=OPENING, day=8):
    return record("event_msg", day, type="agent_message", message=text)


def response(text=OPENING, role="assistant"):
    return record("response_item", role=role, type="message", content=[{"type": "output_text", "text": text}])


class DashboardTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def write(self, *records, name="sample.jsonl"):
        path = self.root / name
        path.write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
        return path

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", str(SCRIPTS / "dashboard.py"), *args],
                              cwd=self.root, capture_output=True, text=True, check=False)

    def test_headers_count_assistant_only_across_both_record_formats(self):
        self.write(message(), response(), response(role="user"), message("Quoted\n" + OPENING),
                   message("**Selected reasoning level: Low.**\nNo matching restatement"),
                   response("**Selected reasoning level: Low.**\n**Refined prompt:** More"),
                   message("**Escalated reasoning level: High (worker target).**\nA check failed."))
        result = dashboard.summarize([self.root])
        self.assertEqual((result["routes"], result["worker_targets"], result["escalations"]), (2, 1, 1))
        self.assertEqual(result["profiles"]["Economy"], 1)
        self.assertEqual(result["profiles"]["Unspecified"], 1)
        self.assertEqual(result["levels"]["Medium"], 1)
        self.assertEqual(result["levels"]["Low"], 1)
        self.assertEqual(result["worker_sessions"], 0)

    def test_worker_metadata_is_independent_and_does_not_repeat_parent_headers(self):
        self.write(record("session_meta", id="worker", source={"subagent": {"thread_spawn": {}}}),
                   record("turn_context", model="gpt-6.3-astra", effort="xhigh"),
                   message(), tokens(42))
        data = dashboard.summarize([self.root])
        self.assertEqual((data["worker_sessions"], data["routes"]), (1, 0))
        self.assertEqual(data["contexts"], [{"model": "gpt-6.3-astra", "effort": "XHigh", "total_tokens": 42}])

    def test_cumulative_counts_and_context_changes(self):
        usage = dict(input_tokens=80, output_tokens=20, cached_input_tokens=60, reasoning_output_tokens=4)
        self.write(record("turn_context", model="gpt-5", effort="high"),
                   tokens(100, **usage), tokens(100, **usage), tokens(20),
                   record("turn_context", model="gpt-6.3-astra", effort="medium"),
                   tokens(120, input_tokens=90, output_tokens=30, cached_input_tokens=68, reasoning_output_tokens=6))
        report = dashboard.summarize([self.root])
        self.assertEqual(report["usage"], dict(total_tokens=120, input_tokens=90, output_tokens=30,
                                              cached_input_tokens=68, reasoning_output_tokens=6))
        self.assertEqual([r["total_tokens"] for r in report["contexts"]], [100, 20])
        self.assertEqual(report["diagnostics"]["decreasing_totals"], 1)

    def test_utc_days_include_today_and_subtract_previous_baseline(self):
        early = tokens(53, day=8)
        early["timestamp"] = "2026-06-08T00:15:00+02:00"
        self.write(tokens(50, day=7), early, message(day=7), tokens(65, day=8), tokens(82, day=9))
        data = dashboard.summarize([self.root], days=1, today=date(2026, 6, 8))
        self.assertEqual(data["usage"]["total_tokens"], 12)
        self.assertEqual(data["daily"], [{"date": "2026-06-08", "routes": 0, "escalations": 0, "total_tokens": 12}])

    def test_overlapping_paths_and_duplicate_session_copies(self):
        meta = record("session_meta", id="duplicate")
        path = self.write(meta, message(), tokens(25))
        self.write(meta, message(), tokens(50), name="newer.jsonl")
        data = dashboard.summarize([path, self.root])
        self.assertEqual((data["sessions"], data["routes"], data["usage"]["total_tokens"]), (1, 1, 50))
        self.assertEqual(data["diagnostics"]["duplicate_sessions"], 1)

    def test_malformed_large_and_incomplete_lines(self):
        path = self.write(record("event_msg", type="token_count", info=None),
                          record("event_msg", type="token_count", info={"last_token_usage": {"total_tokens": 200}}),
                          tokens(True), record("turn_context", effort=None))
        with path.open("ab") as handle:
            handle.write(b"a" * (dashboard.LINE_LIMIT + 1) + b"\n")
            handle.write(json.dumps(tokens(60)).encode() + b"\n")
            handle.write(b'{"partial": ')
        data = dashboard.summarize([self.root])
        self.assertEqual(data["usage"]["total_tokens"], 60)
        self.assertEqual(data["diagnostics"], {"invalid_lines": 1, "oversized_lines": 1, "missing_totals": 2})

    def test_cli_metadata_only_and_safe_replacement(self):
        self.write(record("session_meta", id="SensitiveSession", cwd="SensitiveDirectory"),
                   record("turn_context", model="</td><script>alert(1)</script>", effort="SensitiveEffort"),
                   message(), response(role="user"), tokens(1234))
        args = ("--sessions", ".", "--output", "index.html", "--json", "data.json")
        first = self.cli(*args)
        self.assertEqual(first.returncode, 0, first.stderr)
        html = (self.root / "index.html").read_text(encoding="utf-8")
        raw = (self.root / "data.json").read_text(encoding="utf-8")
        self.assertEqual(json.loads(raw)["usage"]["total_tokens"], 1234)
        self.assertIn("1,234", html)
        self.assertIn("default-src 'none'", html)
        for excluded in ("Sensitive", "PrivateExampleText", "sample.jsonl", "<script>", "https://", str(self.root)):
            self.assertNotIn(excluded, html + raw + first.stdout + first.stderr)
        self.assertNotEqual(self.cli(*args).returncode, 0)
        self.assertEqual(self.cli(*args, "--force").returncode, 0)

    def test_cli_requires_explicit_inputs_and_protects_logs(self):
        path = self.write(tokens(20))
        before = path.read_bytes()
        for args in (("--output", "index.html"),
                     ("--sessions", ".", "--output", "index.html", "--days", "0"),
                     ("--sessions", ".", "--output", "sample.jsonl", "--force"),
                     ("--sessions", ".", "--output", "index.html", "--json", "sample.jsonl", "--force")):
            self.assertNotEqual(self.cli(*args).returncode, 0)
        self.assertEqual(path.read_bytes(), before)
        self.assertFalse((self.root / "index.html").exists())


if __name__ == "__main__":
    unittest.main()

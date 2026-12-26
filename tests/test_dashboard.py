"""Exercise the CLI and parser with isolated, synthetic Codex records."""

import base64
import csv
import hashlib
import io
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

    def test_weekly_and_monthly_rollups_include_boundary_and_undated(self):
        def on(event, timestamp):
            event["timestamp"] = timestamp
            return event

        self.write(on(tokens(10), "2025-12-28T23:59:59Z"),  # Sunday
                   on(tokens(40), "2025-12-31T23:30:00Z"),
                   on(message(), "2026-01-01T01:15:00+02:00"),  # Dec 31 in UTC
                   on(tokens(75), "2026-01-04T23:59:59Z"),
                   on(tokens(95), "2026-01-05T00:00:00Z"),
                   on(tokens(98), None))
        report = dashboard.summarize([self.root])
        weeks = {r["date"]: r["total_tokens"] for r in report["weekly"]}
        months = {r["date"]: r["total_tokens"] for r in report["monthly"]}
        self.assertEqual(weeks, {"2025-12-22": 10, "2025-12-29": 65, "2026-01-05": 20, "Undated": 3})
        self.assertEqual(months, {"2025-12": 40, "2026-01": 55, "Undated": 3})
        self.assertEqual(report["history"][0]["date_utc"], "2025-12-31")
        for key in ("daily", "weekly", "monthly"):
            self.assertEqual(sum(row["routes"] for row in report[key]), 1)
            self.assertEqual(sum(row["total_tokens"] for row in report[key]), 98)
        clipped = dashboard.summarize([self.root], days=2, today=date(2026, 1, 5))
        self.assertEqual([r["total_tokens"] for r in clipped["weekly"]], [20, 35])
        self.assertEqual(clipped["monthly"][0]["total_tokens"], 55)
        self.assertEqual(clipped["history"], [])

    def test_history_is_anonymous_and_matches_deduplicated_announcement_counts(self):
        meta = record("session_meta", id="never-export-this")
        escalation = "**Escalated reasoning level: High.**\nPrivateExampleText"
        self.write(meta, message(), response(), message(), message(escalation), response(escalation), tokens(300))
        self.write(meta, message(), tokens(50), name="copy.jsonl")
        self.write(record("session_meta", source="subagent"), message(), tokens(100), name="worker.jsonl")
        report = dashboard.summarize([self.root])
        self.assertEqual(len(report["history"]), report["routes"] + report["escalations"])
        self.assertEqual(len(report["history"]), 3)
        self.assertEqual(report["history"][0], {"date_utc": "2026-06-08", "event": "Initial route",
                                               "effort": "Medium", "profile": "Economy", "worker_target": "Yes"})
        self.assertEqual(report["history"][-1], {"date_utc": "2026-06-08", "event": "Escalation",
                                                "effort": "High", "profile": "Unspecified", "worker_target": "Unmarked"})
        self.assertNotIn("never-export-this", json.dumps(report))
        self.assertNotIn("PrivateExampleText", json.dumps(report))

    def test_measured_comparison_handles_increases_ties_and_missing_usage(self):
        self.write(message())
        report = dashboard.summarize([self.root], baseline_tokens=100)
        self.assertIsNone(report["comparison"]["difference_tokens"])
        self.assertIsNone(report["comparison"]["difference_percent"])
        self.assertIn("No positive usage", dashboard.render(report))
        self.write(message(), tokens(80))
        self.write(record("session_meta", source="subagent"), tokens(20), name="worker.jsonl")
        self.assertIsNone(dashboard.summarize([self.root])["comparison"])
        for baseline, delta, percent, label in ((125, 25, 20, "25 fewer tokens (20.0%)"),
                                                (100, 0, 0, "Same token count"),
                                                (80, -20, -25, "20 more tokens (25.0%)")):
            with self.subTest(baseline=baseline):
                report = dashboard.summarize([self.root], baseline_tokens=baseline)
                self.assertEqual(report["comparison"], {"baseline_tokens": baseline,
                                                        "difference_tokens": delta,
                                                        "difference_percent": percent})
                self.assertIn(label, dashboard.render(report))

    def test_cli_csv_preserves_privacy_and_existing_outputs(self):
        path = self.write(record("session_meta", id="PrivateIdentifier"),
                          message(OPENING + "\n=2+2"), response(), tokens(620))
        original = path.read_bytes()
        args = ("--sessions", ".", "--output", "report.html", "--json", "report.json")
        for extra in (("--csv", "sample.jsonl", "--force"), ("--baseline-tokens", "0"),
                      ("--baseline-tokens", "-1"), ("--baseline-tokens", str(2**63))):
            self.assertNotEqual(self.cli(*args, *extra).returncode, 0)
        self.assertEqual(path.read_bytes(), original)
        self.assertFalse((self.root / "report.html").exists())
        self.assertFalse((self.root / "report.json").exists())
        csv_path = self.root / "history.csv"
        csv_path.write_text("preserve", encoding="utf-8")
        args += ("--csv", "history.csv", "--baseline-tokens", "800")
        self.assertNotEqual(self.cli(*args).returncode, 0)
        self.assertEqual(csv_path.read_text(encoding="utf-8"), "preserve")
        self.assertFalse((self.root / "report.html").exists())
        run = self.cli(*args, "--force")
        self.assertEqual(run.returncode, 0, run.stderr)
        raw = (self.root / "report.json").read_text(encoding="utf-8")
        report = json.loads(raw)
        self.assertEqual(report["comparison"]["difference_tokens"], 180)
        with csv_path.open(encoding="utf-8", newline="") as stream:
            self.assertEqual(list(csv.DictReader(stream)), report["history"])
        html = (self.root / "report.html").read_text(encoding="utf-8")
        for item in ("Private", "sample.jsonl", "=2+2", str(self.root), "https://"):
            self.assertNotIn(item, csv_path.read_text(encoding="utf-8") + raw + html + run.stdout + run.stderr)

    def test_csv_formula_guard_and_empty_export(self):
        output = io.StringIO()
        dashboard.write_csv(output, [])
        self.assertEqual(list(csv.reader(io.StringIO(output.getvalue()))), [list(dashboard.HISTORY_FIELDS)])
        values = ['=1,"hi"', " +formula", "-1", "@cmd", "\ttext"]
        output = io.StringIO()
        dashboard.write_csv(output, [dict(zip(dashboard.HISTORY_FIELDS, values))])
        self.assertEqual(list(csv.reader(io.StringIO(output.getvalue())))[1], ["'" + v for v in values])

    def test_offline_script_is_static_and_hash_authorized(self):
        scripts = []
        for text in (OPENING, OPENING.replace("Medium", "Ultra") + "\n</script><script>alert(1)</script>"):
            self.write(message(text), tokens(20))
            html = dashboard.render(dashboard.summarize([self.root]))
            self.assertEqual(html.count("<script"), 1)
            self.assertNotIn("alert(1)", html)
            script = html.split('<script type="text/javascript">')[1].split("</script>")[0]
            digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode("ascii")
            self.assertIn("script-src 'sha256-" + digest + "'", html)
            self.assertIn("default-src 'none'", html)
            for label in ("Daily", "Weekly", "Monthly", "Search history", "Export filtered CSV",
                          "System", "Light", "Dark", "100.0%"):
                self.assertIn(label, html)
            scripts.append(script)
        self.assertEqual(scripts[0], scripts[1])


if __name__ == "__main__":
    unittest.main()

"""Build an offline Astra AutoRoute report from explicitly selected Codex JSONL logs."""

import argparse
import json
import os
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path
from string import Template


LEVELS = ("Low", "Medium", "High", "XHigh", "Max", "Ultra")
PROFILES = ("Economy", "Balanced", "Quality", "Unspecified")
HEADER = re.compile(
    r"^\s*\*\*(Selected|Escalated) reasoning level:\s*("
    + "|".join(LEVELS)
    + r")( \(worker target\))?\.?\*\*\.?[ \t]*\r?(?:\n|$)", re.I
)
PROFILE = re.compile(r"^\*\*Routing profile: (Economy|Balanced|Quality)\.?\*\*\.?$", re.M | re.I)
# Deliberately avoid arbitrary provider slugs, user-defined aliases and paths in the report.
MODEL = re.compile(r"(?:gpt-[0-9](?:\.[0-9]{1,2}|o)?|o[134])(?:-(?:astra|codex|mini|max|nano|pro))*")
METRICS = ("total_tokens", "input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens")
LINE_LIMIT = 4 * 1024 * 1024


def labels(value):
    """Canonicalize only known labels."""
    return next((level for level in LEVELS if level.lower() == str(value).lower()), "Unknown")


def utc_day(value):
    try:
        stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if stamp.tzinfo:
            return stamp.astimezone(timezone.utc).date().isoformat()
    except (AttributeError, TypeError, OverflowError, ValueError):
        pass
    return "Undated"


def announcement(text):
    if not isinstance(text, str):
        return None
    head = HEADER.match(text)
    if not head:
        return None
    kind, level, target = head.groups()
    if kind.lower() == "selected" and not text[head.end():].lstrip().startswith("**Refined prompt:**"):
        return None
    profile = PROFILE.search(text.replace("\r\n", "\n"))
    return (kind.lower(), labels(level), bool(target), profile[1].title() if profile else "Unspecified")


def records(path, diagnostics):
    # Bound memory even for large tool results, images and truncated records.
    with path.open("rb") as stream:
        while line := stream.readline(LINE_LIMIT):
            if len(line) == LINE_LIMIT and not line.endswith(b"\n"):
                while line and not line.endswith(b"\n"):
                    line = stream.readline(LINE_LIMIT)
                diagnostics["oversized_lines"] += 1
                continue
            if not line.strip():
                continue
            try:
                row = json.loads(line)
            except (ValueError, UnicodeError, RecursionError):
                row = None
            if not isinstance(row, dict) or not isinstance(row.get("payload"), dict):
                diagnostics["invalid_lines"] += 1
                continue
            yield row.get("type"), row["payload"], utc_day(row.get("timestamp"))


@dataclass
class Session:
    worker: bool = False
    active: bool = False
    peaks: Counter = field(default_factory=Counter)
    events: Counter = field(default_factory=Counter)
    messages: Counter = field(default_factory=Counter)
    daily: dict = field(default_factory=lambda: defaultdict(Counter))
    by_context: Counter = field(default_factory=Counter)

    def usage(self, info, day, included, context, diagnostics):
        if not isinstance(info, dict):
            return
        totals = info.get("total_token_usage")
        if not isinstance(totals, dict):
            if info.get("last_token_usage"):
                diagnostics["missing_totals"] += 1
            return
        values = {k: v for k, v in totals.items()
                  if k in METRICS and type(v) is int and 0 <= v < 2**63}
        if "total_tokens" not in values:
            if not {"input_tokens", "output_tokens"} <= values.keys():
                diagnostics["missing_totals"] += 1
                return
            values["total_tokens"] = values["input_tokens"] + values["output_tokens"]
        if values["total_tokens"] < self.peaks["total_tokens"]:
            diagnostics["decreasing_totals"] += 1
            return
        # Advance baselines even outside the selected period. A replay of the same
        # cumulative snapshot contributes zero, regardless of last_token_usage.
        delta = Counter(values) - self.peaks
        self.peaks.update(delta)
        if included and delta:
            self.active = True
            self.daily[day].update(delta)
            if delta["total_tokens"]:
                self.by_context[context] += delta["total_tokens"]


def read_session(path, start, end, diagnostics):
    session = Session()
    identity = None
    context = ("Unknown", "Unknown")
    for kind, data, day in records(path, diagnostics):
        included = start is None or start <= day <= end
        if kind == "session_meta":
            if isinstance(data.get("id"), str) and data["id"]:
                identity = data["id"]
            source = data.get("source")
            session.worker |= (source == "subagent" or
                               (isinstance(source, dict) and "subagent" in source))
        elif kind == "turn_context":
            model = data.get("model")
            if not isinstance(model, str) or not MODEL.fullmatch(model):
                model = "Other" if model else "Unknown"
            context = (model, labels(data.get("effort") or data.get("reasoning_effort")))
            session.active |= included
        elif kind == "event_msg" and data.get("type") == "token_count":
            session.usage(data.get("info"), day, included, context, diagnostics)
        elif included and not session.worker:
            parsed = None
            if kind == "event_msg" and data.get("type") == "agent_message":
                parsed = announcement(data.get("message"))
            elif kind == "response_item" and data.get("type") == "message" and data.get("role") == "assistant":
                parts = data.get("content")
                if isinstance(parts, list):
                    parsed = announcement("".join(
                        part["text"] for part in parts if isinstance(part, dict)
                        and part.get("type") == "output_text" and isinstance(part.get("text"), str)
                    ))
            if parsed:
                session.active = True
                counts = session.events if kind == "event_msg" else session.messages
                counts[(day, *parsed)] += 1
    return identity, session


def files(paths):
    result = set()
    for path in paths:
        if path.is_symlink() or not path.exists():
            raise ValueError("Supply existing local JSONL files or session directories without symbolic links.")
        if path.is_file() and path.suffix.lower() == ".jsonl":
            result.add(path.resolve())
        elif path.is_dir():
            def failed(error):
                raise error
            for root, dirs, names in os.walk(path, onerror=failed, followlinks=False):
                for name in names:
                    item = Path(root) / name
                    if item.suffix.lower() == ".jsonl" and not item.is_symlink() and item.is_file():
                        result.add(item.resolve())
        else:
            raise ValueError("Each input must be a local JSONL file or session directory.")
    if not result:
        raise ValueError("No JSONL files found in the selected inputs.")
    return sorted(result)


def summarize(paths, days=None, today=None):
    today = today or datetime.now(timezone.utc).date()
    start = (today - timedelta(days=days - 1)).isoformat() if days else None
    end = today.isoformat()
    diagnostics = Counter()
    sessions = {}
    for path in files(paths):
        identity, session = read_session(path, start, end, diagnostics)
        # Prefer the most complete copy when archived and active roots overlap.
        key = identity or path
        if key in sessions:
            diagnostics["duplicate_sessions"] += 1
            def score(item):
                return item.peaks["total_tokens"], sum((item.events | item.messages).values())
            if score(session) <= score(sessions[key]):
                continue
        sessions[key] = session

    active = [s for s in sessions.values() if s.active]
    levels = dict.fromkeys(LEVELS, 0)
    profiles = dict.fromkeys(PROFILES, 0)
    targets = escalations = 0
    daily = defaultdict(Counter)
    contexts = Counter()
    usage = Counter(dict.fromkeys(METRICS, 0))
    for session in active:
        contexts.update(session.by_context)
        for day, counts in session.daily.items():
            daily[day]["total_tokens"] += counts["total_tokens"]
            usage.update(counts)
        if session.worker:
            continue
        # Codex can store two representations of a single assistant message.
        for (day, kind, level, worker, profile), count in (session.events | session.messages).items():
            if kind == "escalated":
                escalations += count
                daily[day]["escalations"] += count
            else:
                levels[level] += count
                profiles[profile] += count
                targets += count if worker else 0
                daily[day]["routes"] += count

    return {
        "period": {"start_utc": start, "end_utc": end if start else None},
        "sessions": len(active), "worker_sessions": sum(s.worker for s in active),
        "routes": sum(levels.values()), "worker_targets": targets, "escalations": escalations,
        "levels": levels, "profiles": profiles, "usage": dict(usage),
        "contexts": [{"model": model, "effort": effort, "total_tokens": tokens}
                     for (model, effort), tokens in contexts.most_common()],
        "daily": [{"date": day, "routes": counts["routes"], "escalations": counts["escalations"],
                   "total_tokens": counts["total_tokens"]} for day, counts in sorted(daily.items(), reverse=True)],
        "diagnostics": dict(diagnostics),
    }


def render(report):
    def number(n):
        return f"{n:,}"

    def bars(counts):
        total = sum(counts.values())
        return "".join(
            f'<div class="bar"><span>{escape(label)}</span><meter max="{total or 1}" value="{value}" '
            f'aria-label="{escape(label)}"></meter><b>{number(value)}</b></div>'
            for label, value in counts.items()
        )

    def rows(records):
        return "".join("<tr>" + "".join(
            f"<td>{number(value) if isinstance(value, int) else escape(value)}</td>"
            for value in record.values()) + "</tr>" for record in records
        ) or '<tr><td colspan="4">No matching records</td></tr>'

    period = report["period"]
    window = (f'{period["start_utc"]} to {period["end_utc"]} UTC'
              if period["start_utc"] else "All selected history")
    notes = " · ".join(f'{k.replace("_", " ")}: {number(v)}' for k, v in sorted(report["diagnostics"].items()))
    page = Path(__file__).with_name("dashboard.html").read_text(encoding="utf-8")
    return Template(page).substitute(
        window=escape(window), notes=escape(notes or "No skipped records detected"),
        levels=bars(report["levels"]), profiles=bars(report["profiles"]),
        contexts=rows(report["contexts"]), daily=rows(report["daily"]),
        **{k: number(v) for k, v in report.items() if isinstance(v, int)},
        **{k: number(v) for k, v in report["usage"].items()},
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sessions", type=Path, required=True, action="append",
                        help="Local JSONL file or directory to scan recursively. Repeat for multiple inputs.")
    parser.add_argument("--days", type=int, help="Last N UTC calendar days, including today. Default is all history.")
    parser.add_argument("--output", type=Path, required=True, help="Destination .html file.")
    parser.add_argument("--json", type=Path, help="Optional aggregate .json export.")
    parser.add_argument("--force", action="store_true", help="Allow replacing existing report files.")
    args = parser.parse_args()
    if args.days is not None and not 1 <= args.days <= 36500:
        parser.error("--days must be between 1 and 36500.")
    try:
        for path, suffix in ((args.output, ".html"), (args.json, ".json")):
            if path is None:
                continue
            if path.suffix.lower() != suffix or path.is_symlink() or not path.parent.is_dir():
                parser.error(f"Use a {suffix} file in an existing folder, without a symbolic link.")
            if path.exists() and (not args.force or not path.is_file() or path.stat().st_nlink != 1):
                parser.error("Choose a new output name or use --force to replace a regular report file.")
        report = summarize(args.sessions, args.days)
        content = render(report)
        mode = "w" if args.force else "x"
        with args.output.open(mode, encoding="utf-8") as handle:
            handle.write(content)
        if args.json:
            with args.json.open(mode, encoding="utf-8") as handle:
                json.dump(report, handle, indent=2)
                handle.write("\n")
    except ValueError as error:
        parser.error(str(error))
    except OSError:
        parser.error("Could not read inputs or write reports. Check access and destination folders.")
    print(f"Report ready. {report['sessions']} sessions, {report['routes']} routing announcements.")


if __name__ == "__main__":
    main()

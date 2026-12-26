# Local routing history

Build an offline HTML report from Codex session logs you choose. Python 3.10 or newer is sufficient. Keep `scripts/dashboard.py` and `scripts/dashboard.html` together.

## Run it

Start in the repository root. For a first report, point to one local rollout file or a folder containing only the sessions you want to include.

```sh
python skills/astra-autoroute/scripts/dashboard.py --sessions "path/to/session.jsonl" --output routing.html
```

For a 30-day snapshot with a machine-readable export, choose the appropriate command for your shell. These examples assume the default Codex home. Replace the path if you use a different home.

**PowerShell**

```powershell
python skills/astra-autoroute/scripts/dashboard.py --sessions "$HOME\.codex\sessions" --days 30 --output routing.html --json routing.json --csv history.csv
```

**macOS or Linux**

```sh
python3 skills/astra-autoroute/scripts/dashboard.py --sessions "$HOME/.codex/sessions" --days 30 --output routing.html --json routing.json --csv history.csv
```

When running from an installed skill folder, shorten the script path to `scripts/dashboard.py`. Open the resulting HTML in a browser. The report works offline without a server or account. Charts and tables remain readable without JavaScript. A built-in script enables filtering, CSV download and manual theme selection.

- Repeat `--sessions` to include other files or directories. Each directory is scanned recursively for `.jsonl` files. Use narrow local paths, especially on shared machines.
- Omit `--days` for all available records. A day window includes today in UTC. The reader still processes earlier records to establish cumulative token baselines. Records with missing or unrecognized timestamps appear as **Undated** only in the all-history view.
- Choose output files in an existing directory. A second run needs new names or `--force` to replace previous reports. Use `--force` only for files you intend to overwrite.

## Explore your history

- Switch **Token usage** between **Daily**, **Weekly** and **Monthly**. The bars scale to the busiest period in that view. Weeks start on Monday in UTC. A partial week or month includes only dates in your selected window. Periods without records are omitted.
- **Selected effort** and **Routing profiles** show counts and shares of initial route announcements. They exclude escalations.
- In **Task history**, search dates and labels, for example `2026-06 Medium`. Filter by event, effort, profile and worker target. **Reset** clears every filter. The charts always reflect your full report.
- **Export filtered CSV** downloads the matching history rows. The CLI option `--csv history.csv` exports all history rows in the report. Both use the columns `date_utc`, `event`, `effort`, `profile` and `worker_target`. Use `--json` for the history, totals, period breakdowns, comparison and diagnostics.
- **Theme** follows your system by default. Choose **Light** or **Dark** to override it for the open page. The report does not save preferences.

## Compare a measured baseline

Only supply `--baseline-tokens` when you have the measured total for equivalent work. For example, if a previous run used 12,000 tokens, select the logs for the repeat run and use the following command.

```sh
python skills/astra-autoroute/scripts/dashboard.py --sessions ./repeat-run --output comparison.html --baseline-tokens 12000
```

Keep the task set, context and quality checks comparable. Include main sessions, workers and retries on both sides. Check **Coverage** for missing records before interpreting a difference.

The report subtracts recorded tokens from the supplied baseline and divides by the baseline for the percentage. A positive difference means fewer tokens, a negative one means more. The estimate stays unavailable without a baseline or positive recorded usage. The tool cannot verify that you selected comparable runs, attribute a difference to routing, or calculate money saved.

## Read the report

| Measure | Evidence and limits |
| --- | --- |
| Initial routes | Assistant openings with the skill's selected-level line and refined prompt. Worker targets count the explicit marker. Announcements indicate intent. |
| Profiles | The optional routing-profile line in that opening. Missing choices stay **Unspecified**, even if a default seems likely. |
| Escalations | Separate assistant updates beginning with the escalated-level marker. Informal changes can be missed. |
| Active sessions | Sessions with a turn context, a counted announcement or a positive usage change during the period. Worker sessions require an explicit subagent source in session metadata. They can include unrelated workers. |
| Recorded tokens | Increases in cumulative usage from selected sessions, including sessions without AutoRoute. Cached input is part of input. Reasoning output is part of output. Missing fields contribute zero. |
| Usage by context | Increases grouped by the latest recorded turn model and effort. Unknown or custom settings are grouped. Turn settings cannot prove which backend served a request. |

Each history row is an announcement. Multiple announcements can belong to one task. **Unmarked** means the worker-target marker was absent. The report cannot link worker sessions or token counts to specific announcements, establish task success or reconstruct the order of events within a day. Missing logs, partial history, copied or forked records, and changing Codex formats can affect totals.

## Counting and privacy

The reader uses `session_meta`, `turn_context`, and `event_msg.token_count.info.total_token_usage`. It recognizes assistant headers in `event_msg.agent_message` and assistant `response_item` messages. For each session, date and header category it keeps the higher count across those two representations. It ignores worker headers to avoid repeating inherited announcements.

Repeated input paths are counted once. For copies with the same session ID, the reader retains the largest observed cumulative total, breaking ties by announcement count. Without a session ID each distinct file is treated independently. A first cumulative snapshot can include earlier usage if the log starts mid-session. A decrease is skipped until the previous high is reached again. A true counter reset can therefore undercount usage. Snapshots with only last-request usage are skipped because they can repeat.

The parser reads local JSONL records, including the assistant text needed to detect announcements. Reports contain only numeric summaries, UTC dates, recognized routing labels, restricted model names and the optional baseline. HTML, JSON and CSV omit prompts, messages, tool output, paths and identifiers. Treat reports as private because dates and usage patterns may still be sensitive. No background process starts, and no logs are uploaded or modified.

Inspect **Coverage** for invalid lines, records over 4 MiB, missing or decreasing totals, and duplicate session files. A blank table or zero count means no matching values were observed. If a live file ends with a partial line, rerun after the write completes.

## Verify locally

From the repository root, run `python -B -m unittest discover -s tests -v`. The tests create temporary synthetic records and do not read your Codex history.

<h1 align="center">Astra AutoRoute</h1>

<p align="center">
  <strong>See how Codex understood your request before it starts work.</strong><br>
  Simple tasks stay in chat. Harder tasks go to one compatible worker when available.
</p>

<p align="center">
  <a href="skills/astra-autoroute/SKILL.md"><img alt="Read the Codex skill" src="https://img.shields.io/badge/Codex-read%20the%20skill-0F766E?style=flat-square"></a>
  <a href="#routing-guide"><img alt="Six reasoning levels" src="https://img.shields.io/badge/reasoning-Low%20to%20Ultra-6554C0?style=flat-square"></a>
  <a href="https://github.com/Trollmego/astra-autoroute/archive/refs/heads/main.zip"><img alt="Download the ZIP" src="https://img.shields.io/badge/download-ZIP-2563EB?style=flat-square"></a>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#automatic-mode">Automatic mode</a> ·
  <a href="#routing-guide">Routing guide</a> ·
  <a href="#try-it">Try it</a> ·
  <a href="#troubleshooting">Troubleshooting</a>
</p>

<p align="center">
  <img src="assets/autoroute-demo.gif" width="860" alt="AutoRoute handles a typo directly at Low, assigns a CSV export to a Medium worker and sends a duplicate payment investigation to a High worker."><br>
  <sub>Illustrative animation · Three requests, three routing decisions</sub>
</p>

<p align="center"><a href="https://trollmego.github.io/astra-autoroute/">Live site &amp; video</a> · <a href="#profiles">Profiles</a> · <a href="#local-dashboard">Dashboard</a> · <a href="BENCHMARKS.md">Benchmarks</a> · <a href="https://github.com/Trollmego/astra-autoroute/releases/latest">Latest release</a></p>

<p align="center">English · <a href="guides/ar.md">العربية</a> · <a href="guides/es.md">Español</a> · <a href="guides/zh-CN.md">简体中文</a></p>

## What you see

Start with a request in your own words.

> Make the export open in Excel without changing any columns.

AutoRoute opens the task with two lines.

> **Selected reasoning level: Medium (worker target).**
>
> **Refined prompt:** Make the export open correctly in Excel while preserving column names, order and data.

You can spot a missed constraint immediately. Codex continues unless a missing detail affects correctness, safety or permission. Here, it should inspect the export before deciding whether the cause is encoding, delimiters or something else.

> [!NOTE]
> **Your main chat keeps its configured model and effort.** A worker target tells you what Codex plans to request. Codex confirms a successful launch separately and reports any fallback.

## Install

Use a Codex client with skills support. Full routing also requires permission to spawn subagents and a compatible model at the chosen effort. Availability varies by account and client.

**[Download the skill ZIP](https://github.com/Trollmego/astra-autoroute/releases/download/v1.0.0/astra-autoroute.zip)** · [Copy installer prompt](https://trollmego.github.io/astra-autoroute/#install)

On Windows, extract the release ZIP and double-click `Install-Windows.cmd` for a user-wide install. It copies the skill only, leaves configuration untouched and refuses to overwrite an existing installation. Or use the installer below.

**1. Send this to Codex using the skill installer.**

```text
$skill-installer install https://github.com/Trollmego/astra-autoroute/tree/main/skills/astra-autoroute
```

<details>
<summary><strong>Prefer to install manually?</strong></summary>

[Download the ZIP](https://github.com/Trollmego/astra-autoroute/archive/refs/heads/main.zip), extract it and copy the inner `skills/astra-autoroute` folder to **one** location.

| Scope | Destination |
| --- | --- |
| One repository | `<repo>/.agents/skills/astra-autoroute/` |
| All projects on macOS or Linux | `~/.agents/skills/astra-autoroute/` |
| All projects on Windows | `%USERPROFILE%\.agents\skills\astra-autoroute\` |

The destination should contain `SKILL.md` and `agents/openai.yaml` directly.

</details>

Alternatively, with Node.js and the [Skills CLI](https://skills.sh/docs), run this in the target repository. Review the selected destination before accepting.

```sh
npx skills add Trollmego/astra-autoroute --skill astra-autoroute -a codex
```

**2. Open a new chat and try a read-only request.**

```text
$astra-autoroute Explain what git status --short shows. Do not run any commands.
```

Look for **Low**, a one-line restatement and a direct explanation. Codex should run no commands.

## Automatic mode

Installation makes the skill discoverable. To request it for **every new task**, append this block to the project's `AGENTS.md` or, for all projects, to `~/.codex/AGENTS.md` in your default Codex home. Keep existing instructions. Pair a global rule with a user-wide installation.

```markdown
For every new main-chat task, apply $astra-autoroute.
Start with the selected effort and a concise English refined prompt.
Handle Low directly. For higher levels, explicitly spawn one compatible
subagent at the selected effort when supported and permitted.
Workers must never route again. Disclose any fallback and verify the result.
```

Start a new chat and repeat the quick-start question without the skill name. Both opening lines should still appear. Higher-priority instructions and client restrictions can override this workflow.

<details>
<summary><strong>Optional · Set Astra Low as your main-chat default</strong></summary>

If supported, select Astra Low in your client or edit these top-level values in your Codex `config.toml`. Keep them above section headers and update existing keys in place. The skill never edits your settings.

```toml
model = "gpt-6.3-astra"
model_reasoning_effort = "low"
```

</details>

## Profiles

| Profile | When the choice is close |
| --- | --- |
| Economy | Try a focused check before spending more effort. |
| Balanced (default) | Raise effort when a concrete risk warrants it. |
| Quality | Add independent scrutiny for mistakes that are hard to reverse. |

Try `$astra-autoroute Economy: fix only the heading typo` or `$astra-autoroute Quality: review this migration for data loss. No edits.` To persist a preference, add `Use the Economy profile for Astra AutoRoute.` to your instructions.

Workers inherit the current model where supported. To keep the original Astra-only behavior, add `Use only gpt-6.3-astra for AutoRoute workers. If unavailable, work locally and report the fallback.` Or specify another supported worker model in your request. The available effort levels depend on your client and model.

## Local dashboard

From a repository checkout, point the optional Python 3.10+ tool at a folder of selected Codex session logs. Replace the example path with your own.

```sh
python skills/astra-autoroute/scripts/dashboard.py --sessions ./selected-sessions --output report.html
```

Open `report.html` locally. Compare announced targets, observed sessions and logged usage. No ongoing collection is required. Keep private logs out of issues and commits. [Dashboard guide](skills/astra-autoroute/references/dashboard.md) · [Benchmark results](BENCHMARKS.md)

## Routing guide

AutoRoute chooses the lowest effort likely to finish reliably. A batch of predictable edits can stay at Low. A single sentence about duplicate charges may warrant High.

| Target | Example | Execution |
| --- | --- | --- |
| **Low** | Explain a flag or fix a typo | Main chat |
| **Medium** | Add a CSV export using an existing pattern | One worker |
| **High** | Diagnose intermittent duplicate payments | One worker |
| **XHigh** | Trace latency across a queue, database and API | One worker |
| **Max** | Plan a multi-region migration with interacting rollback constraints | One worker |
| **Ultra** | Resolve an exceptional design problem with competing system-wide guarantees | One worker |

These are examples. Uncertainty, dependencies and consequences matter. Explicit user preferences take priority within the available capabilities.

1. **Interpret.** Preserve literal names, paths, numbers, exclusions and corrections. Identify what success looks like and what must stay unchanged.
2. **Restate.** Show the target and a concise English version of the task. Omit secrets. A question stays a question.
3. **Route.** For delegated work, request the allowed model with the corresponding lowercase `reasoning_effort` and `fork_turns: "none"`. The worker gets a focused assignment. The main chat retains sensitive operations, shared UI and final review.
4. **Adapt.** If the task gets harder, finish or stop the first worker and escalate only the unresolved part. Reassess every new task independently.
5. **Verify.** Compare the outcome with the original request, check the likeliest failure and report anything still unverified.

### Token use

Delegation adds a worker prompt, context and coordination. It can cost more than direct execution, especially for small tasks. The skill favors Low and Medium and avoids duplicate work. It provides no fixed savings percentage or hard token cap. Compare total usage across the main chat and workers on similar tasks to measure the effect.

## Try it

| Prompt | What to look for |
| --- | --- |
| “Explain this regex. Don't edit anything.” | A simple pattern gets a direct explanation with no edits. |
| “Add pagination using our API conventions. Keep response fields unchanged.” | The restatement preserves compatibility. Look for a Medium worker if this is routine. |
| “Why do two workers sometimes charge the same order? Investigate only.” | The investigation stays read-only. Concurrency and financial impact justify deeper analysis. |
| “Now just fix the typo in the heading.” | A new, straightforward task returns to Low. |

## Troubleshooting

**The selector still says Low.** Expected. The opening announces a routing choice. Check subagent activity or a successful launch confirmation to verify that a worker ran.

**A level is unavailable.** The skill requests the nearest supported effort on the allowed model or falls back to local work and reports the change. It does not silently select another worker model.

**The header is missing.** Try explicit invocation, check for duplicate skill folders and restart Codex. For automatic mode, confirm that the rule is in scope for the current project.

**Update or uninstall.** Replace the installed folder with a reviewed newer copy to update. To uninstall, remove only that folder and the automatic-mode block you added. Restore your previous model settings if you changed them. Start a fresh session.

## References and feedback

[Contribute](CONTRIBUTING.md) · [MIT license](LICENSE)

[Codex skills](https://developers.openai.com/codex/skills/) · [Subagents](https://developers.openai.com/codex/subagents/) · [AGENTS.md](https://developers.openai.com/codex/guides/agents-md/) · [Configuration](https://developers.openai.com/codex/config-reference/)

If a task gets routed too high or too low, [open an issue](https://github.com/Trollmego/astra-autoroute/issues/new) with a sanitized prompt, expected level, observed level and client version. Leave out credentials, private code and chat logs.

<p align="center"><strong>Did AutoRoute catch a missed detail?</strong> Star the repository to help other Codex users find it.</p>

---

Astra AutoRoute is an independent community project. The package contains [instructions](skills/astra-autoroute/SKILL.md) and [UI metadata](skills/astra-autoroute/agents/openai.yaml). The optional dashboard runs locally. The package includes no proxy, background service, API key handling or telemetry.

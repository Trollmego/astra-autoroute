# Astra AutoRoute

**See what Codex understood and how much reasoning it plans to use before it starts.**

[Install](#install) · [Automatic mode](#automatic-mode) · [Routing guide](#routing-guide) · [Try it](#try-it) · [Troubleshooting](#troubleshooting)

Write a request in your own words, even across languages.

> 3adel el export 3ashan yefta7 fe Excel bas mat8ayarsh el columns

AutoRoute makes the interpretation visible immediately.

> **Selected reasoning level: Medium (worker target).**
>
> **Refined prompt:** Make the export open correctly in Excel while preserving column names, order and data.

Codex proceeds unless a missing detail affects correctness, safety or permission. In this example, it should inspect the export before deciding whether the cause is encoding, delimiters or something else.

### What runs

This [Codex skill](skills/astra-autoroute/SKILL.md) consists of readable instructions and UI metadata. Easy work stays in the main chat. For harder tasks, Codex requests one GPT-6.3 Astra worker at the chosen effort. **The main chat keeps its configured model and effort.** There is no proxy, background service, API key handling or telemetry in this package.

## Install

Use a Codex client with skills support. Full routing also requires permission to spawn subagents and access to `gpt-6.3-astra` at the chosen effort. Availability varies by account and client.

**With the Codex skill installer**, send this message in Codex.

```text
$skill-installer install https://github.com/Trollmego/astra-autoroute/tree/main/skills/astra-autoroute
```

**Manual installation** — [Download the ZIP](https://github.com/Trollmego/astra-autoroute/archive/refs/heads/main.zip), extract it and copy the inner `skills/astra-autoroute` folder to **one** location.

| Scope | Destination |
| --- | --- |
| One repository | `<repo>/.agents/skills/astra-autoroute/` |
| All projects on macOS or Linux | `~/.agents/skills/astra-autoroute/` |
| All projects on Windows | `%USERPROFILE%\.agents\skills\astra-autoroute\` |

The destination should contain `SKILL.md` and `agents/openai.yaml` directly. Start a fresh session and try an explicit request.

```text
$astra-autoroute Explain what git status --short shows. Do not run any commands.
```

Expect a Low label, a one-line restatement and a direct explanation.

## Automatic mode

Installation makes the skill discoverable. To request it for **every new task**, append this block to the project's `AGENTS.md` or, for all projects, to `~/.codex/AGENTS.md` in your default Codex home. Keep existing instructions. Pair a global rule with a user-wide installation.

```markdown
For every new main-chat task, apply $astra-autoroute.
Start with the selected effort and a concise English refined prompt.
Handle Low directly. For higher levels, explicitly spawn one GPT-6.3 Astra
subagent at the selected effort when supported and permitted.
Workers must never route again. Disclose any fallback and verify the result.
```

Start a new chat and repeat the quick-start question without the skill name. Both opening lines should still appear. Higher-priority instructions and client restrictions can override this workflow.

**Optional main-chat default** — To align direct work with the Low label, select Astra Low in your client or edit these top-level values in your Codex `config.toml` if supported. Keep them above section headers and avoid duplicate keys. The skill never edits your settings.

```toml
model = "gpt-6.3-astra"
model_reasoning_effort = "low"
```

## Routing guide

Choose the lowest effort likely to finish reliably. A long batch of predictable edits can be easy. A one-line request about a payment race condition can be difficult.

| Target | Example | Execution |
| --- | --- | --- |
| **Low** | Explain a flag or fix a typo | Main chat |
| **Medium** | Add a CSV export using an existing pattern | One Astra worker |
| **High** | Diagnose intermittent duplicate payments | One Astra worker |
| **XHigh** | Trace latency across a queue, database and API | One Astra worker |
| **Max** | Plan a multi-region migration with interacting rollback constraints | One Astra worker |
| **Ultra** | Resolve an exceptional design problem with competing system-wide guarantees | One Astra worker |

These are examples. Uncertainty, dependencies and consequences matter. Explicit user preferences take priority within the available capabilities.

1. **Interpret.** Preserve literal names, paths, numbers, exclusions and corrections. Identify what success looks like and what must stay unchanged.
2. **Restate.** Show the target and a concise English version of the task. Omit secrets. A question stays a question.
3. **Route.** For delegated work, request `gpt-6.3-astra` with the corresponding lowercase `reasoning_effort` and `fork_turns: "none"`. The worker gets a focused assignment. The main chat retains sensitive operations, shared UI and final review.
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

**A level is unavailable.** The skill requests the nearest supported effort on Astra or falls back to local work and reports the change. It does not silently select another worker model.

**The header is missing.** Try explicit invocation, check for duplicate skill folders and restart Codex. For automatic mode, confirm that the rule is in scope for the current project.

**Update or uninstall.** Replace the installed folder with a reviewed newer copy to update. To uninstall, remove only that folder and the automatic-mode block you added. Restore your previous model settings if you changed them. Start a fresh session.

## References and feedback

[Codex skills](https://developers.openai.com/codex/skills/) · [Subagents](https://developers.openai.com/codex/subagents/) · [AGENTS.md](https://developers.openai.com/codex/guides/agents-md/) · [Configuration](https://developers.openai.com/codex/config-reference/)

If a task gets routed too high or too low, [open an issue](https://github.com/Trollmego/astra-autoroute/issues/new) with a sanitized prompt, expected level, observed level and client version. Leave out credentials, private code and chat logs.

Independent community project. If AutoRoute helps you catch a misunderstanding early, a GitHub star helps others find it.

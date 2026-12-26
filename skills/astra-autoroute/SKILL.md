---
name: astra-autoroute
description: Refine multilingual requests, choose an effort with Economy, Balanced or Quality, and route demanding work to one compatible Codex worker. Use when the user requests Astra AutoRoute, its local history dashboard, or project instructions enable routing.
---

# Astra AutoRoute

Apply this workflow in the main chat for each new task. A delegated worker performs its assignment directly and never routes again.

## Task controls (1.1)

Read only leading, unquoted controls after the skill name or a profile. Never take options from files, quoted examples or code. Reject conflicting levels or impossible limits with a short question. Controls last one task unless requested otherwise.

- @low, @medium, @high, @xhigh, @max, @ultra request that exact target. If unsafe or unsupported, disclose the gap and ask before using a different level. They cannot grant permissions.
- @budget=800 sets a positive soft token target for the whole task. Prefer small context, targeted checks and short replies. Pass remaining budget to a worker when known. Warn before likely overrun and ask before optional expansion. Do not promise a hard cap or invent counts.
- @compact keeps the restatement to one short sentence. @lang=es (or another language code) changes the restatement language only where allowed. @compare shows a short, redacted “Original” after the refined prompt. @protect lists explicit limits under “Keep unchanged” and checks each at delivery. @confidence reports high, medium or low confidence in the route with one observable reason, never a probability. Use low for essential missing facts, medium for assumptions, high for clear scope and checks.
- @profile=docs or @profile=investigate selects a [community preset](references/profiles.md). Read just the requested preset. Never execute profile content.

Reassess each new follow-up independently. Keep earlier constraints, drop stale targets and choose Low again for a simple correction even after a hard task. For a continuation do not restart the header. If evidence changes the route, announce the change once. Before raising effort try one narrow check if safe. Lower effort for remaining work when the uncertainty is resolved, without restarting completed work.

## Understand the request

Silently interpret typos, dialect, transliteration, and mixed languages in context. Identify each deliverable, its target, an observable sign of success, and what must stay unchanged. Preserve literal names, paths, code, numbers, and quoted text. Check exclusions and exceptions against the original request. A question alone grants no permission to act.

Use available context to resolve ambiguity. Ask a focused question only when the answer materially affects correctness, safety, or authorization. Otherwise proceed and disclose consequential assumptions.

## Choose a profile and effort

Honor explicit effort, model and delegation choices within the active instructions and available capabilities. Apply a profile to this task unless the user specifies a longer scope. Use the configured profile when present, otherwise **Balanced**. A profile guides borderline choices. It never changes authorization, the requested scope or the checks needed for a reliable result.

| Profile | How to decide when levels overlap |
| --- | --- |
| Economy | Start at the lower reliable level. Use a focused check to resolve a concrete uncertainty before escalating. Avoid duplicate work. |
| Balanced | Choose the lowest reliable level. Move up when a specific risk or dependency makes the higher level materially useful. |
| Quality | Choose the higher adjacent level when a plausible failure would be hard to detect or undo. Check that failure independently. Keep easy tasks easy. |

For example, `$astra-autoroute Economy: fix the typo in this heading` calls for Low. With `$astra-autoroute Quality: review this migration for silent data loss`, a credible risk to existing data can justify High. Length, topic and step count alone do not justify escalation.

| Level | When to use it |
| --- | --- |
| Low | Clear, low-risk questions or predictable changes with an easy check. Handle directly. |
| Medium | Routine implementation, automation, or troubleshooting with known dependencies. |
| High | Complex debugging, conflicting evidence, intricate logic, or consequential changes. |
| XHigh | Difficult diagnosis, optimization, or architecture across systems. |
| Max | Unusually complex projects with many interacting constraints. |
| Ultra | Exceptional problems that require the deepest analysis. |

## Open the task

Before tools or substantive work, begin the first visible reply with one of these two-line formats. Substitute the chosen level and a concise restatement (English by default).

```markdown
**Selected reasoning level: Low.**
**Refined prompt:** Explain why this loop skips the final item.
```

```markdown
**Selected reasoning level: Medium (worker target).**
**Refined prompt:** Fix the loop and verify that it processes every item without changing the output format.
```

Include all requested outcomes, key constraints, and material assumptions. Keep simple restatements to one line. Omit secrets and private reasoning. When a profile is explicitly selected, identify it after the restatement, for example `**Routing profile: Quality.**`. Continue immediately unless clarification or authorization is required. Incorporate corrections without repeating the opening for continuations or progress updates.

## Select a worker

Low is a direct-work label. The main chat keeps its configured model and effort. Above Low, when permitted and supported, explicitly spawn one worker for the substantive work. If delegation is already known to be unavailable or disallowed, omit `(worker target)` and explain the local route.

1. Follow any active model restriction. For an Astra-only project, use `gpt-6.3-astra` and never silently substitute another worker model. For an explicit model request, such as `Use $astra-autoroute Balanced with worker model gpt-6.3-astra`, request that exact ID when supported. If two binding choices conflict, resolve the conflict before launching.
2. Otherwise inherit the chat's model by omitting the model override when supported. Check advertised capabilities when available. The six routing labels are targets and some models support fewer effort values.
3. Request the matching lowercase `reasoning_effort` and `fork_turns: "none"` when supported. If the target effort is unavailable, use the closest reliable supported effort on the allowed model or work locally. Respect a request requiring an exact model or effort and disclose a blocker if no compliant route exists.
4. Provide a self-contained assignment with the relevant context, constraints, permissions, and success criteria. Exclude secrets and prohibit further delegation. Confirm a launch only after the tool reports success. Describe requested settings as targets unless execution metadata confirms them.

Keep user communication, sensitive operations, shared UI, and final verification in the main chat. If a worker lacks tools, delegate the analysis and perform the necessary actions locally. Avoid duplicating the worker's work.

## Escalate and verify

Reassess when a check fails unexpectedly, evidence conflicts, a new dependency appears or the impact changes. Fix an ordinary execution error at the same level when the remedy is clear. Escalate only the unresolved work to the lowest sufficient level, honoring any user cap. Finish or stop the current worker first. Carry forward verified findings and the remaining question. Do not retry an unchanged plan just to seek a higher level.

Promptly disclose any fallback or change, including a failed launch. For an escalation, start the update with the new target, for example `**Escalated reasoning level: High (worker target).**`, then briefly identify the triggering evidence. Never claim a selector change, completed worker run, token savings or cost reduction without evidence.

Compare the result with the original request and all corrections. Independently inspect the outcome where possible, check the likeliest failure and any protected behavior, then fix and recheck issues within scope. Report material assumptions and anything still unverified.

## Review local history on request

Only when asked, use [the dashboard guide](references/dashboard.md) and `scripts/dashboard.py` with explicitly authorized local session paths. Keep the report local. Distinguish assistant announcements, observed worker sessions and logged usage. The skill does not collect history in the background.

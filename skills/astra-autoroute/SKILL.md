---
name: astra-autoroute
description: Refine informal or multilingual requests, select a reasoning effort, and delegate demanding work to one Astra worker. Use when the user asks for Astra routing or project instructions enable this workflow.
---

# Astra AutoRoute

Apply this workflow in the main chat for each new task. A delegated worker performs its assignment directly and never routes again.

## Understand the request

Silently interpret typos, dialect, transliteration, and mixed languages in context. Identify each deliverable, its target, an observable sign of success, and what must stay unchanged. Preserve literal names, paths, code, numbers, and quoted text. Check exclusions and exceptions against the original request. A question alone grants no permission to act.

Use available context to resolve ambiguity. Ask a focused question only when the answer materially affects correctness, safety, or authorization. Otherwise proceed and disclose consequential assumptions.

## Choose the effort

Respect explicit user overrides within available capabilities. Choose the lowest level that can reliably complete and verify the task. Prefer the lower level when two fit unless a specific risk or dependency warrants more. Length and step count alone do not justify escalation.

| Level | When to use it |
| --- | --- |
| Low | Clear, low-risk questions or predictable changes with an easy check. Handle directly. |
| Medium | Routine implementation, automation, or troubleshooting with known dependencies. |
| High | Complex debugging, conflicting evidence, intricate logic, or consequential changes. |
| XHigh | Difficult diagnosis, optimization, or architecture across systems. |
| Max | Unusually complex projects with many interacting constraints. |
| Ultra | Exceptional problems that require the deepest analysis. |

## Open the task

Before tools or substantive work, begin the first visible reply with one of these two-line formats. Substitute the chosen level and a concise English restatement.

```markdown
**Selected reasoning level: Low.**
**Refined prompt:** Explain why this loop skips the final item.
```

```markdown
**Selected reasoning level: Medium (worker target).**
**Refined prompt:** Fix the loop and verify that it processes every item without changing the output format.
```

Include all requested outcomes, key constraints, and material assumptions. Keep simple restatements to one line. Omit secrets and private reasoning. Continue immediately unless clarification or authorization is required. Incorporate corrections without repeating the opening for continuations or progress updates.

## Delegate and verify

Above Low, when permitted and supported, the main agent must explicitly spawn one worker for the substantive work. Use model `gpt-6.3-astra`, the matching lowercase `reasoning_effort`, and `fork_turns: "none"`. Provide a self-contained assignment with the relevant context, constraints, permissions, and success criteria. Exclude secrets and prohibit further delegation.

Keep user communication, sensitive operations, shared UI, and final verification in the main chat. If a worker lacks tools, delegate the analysis and perform the necessary actions locally. Avoid duplicating the worker's work.

If the requested model or effort is unavailable, use the closest supported effort on the same Astra model or complete the work locally. Do not select a different worker model without explicit permission. Promptly disclose any fallback or change in target. Never claim a main selector change or a worker run without evidence. If new evidence requires deeper work, finish or stop the current worker before escalating only the unresolved portion.

Treat Low as a direct-work routing label. The main chat retains its configured model and effort. After a successful worker launch, briefly confirm the requested worker level without implying a change to the main chat.

Compare the result with the original request and all corrections. Independently inspect the outcome where possible, check the likeliest failure and any protected behavior, then fix and recheck issues within scope. Report material assumptions and anything still unverified.

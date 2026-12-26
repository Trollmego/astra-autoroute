# Does a lower target save tokens?

## Version 1.1.0 · December 26, 2026

We repeated the three tasks below at requested Low with and without the full v1.1 skill pasted into the prompt. All six answers were correct. The full skill added **1,677 input tokens per request**. We found no savings in this test.

| Three tasks | Input | Cached within input | Output | Correct |
| --- | ---: | ---: | ---: | ---: |
| Direct | 83,522 | 34,176 | 95 | 3/3 |
| With v1.1 inline | 88,553 | 34,176 | 98 | 3/3 |

[New measurements](measurements-1.1.csv). Same setup and limits as below. Both variants inherited local routing instructions. Direct ran first for tasks 1 and 3. No workers ran. This measures inline instruction overhead only.

## Version 1.0.0

**No savings in this small trial.** All nine answers were correct. Supplying the complete skill added 1,308 input tokens per request in this environment. The three direct High runs used three fewer output tokens in total than the direct Low runs.

| Three tasks per variant | Input including cached | Cached subset | Output | Correct |
| --- | ---: | ---: | ---: | ---: |
| Direct, requested High | 83,522 | 34,176 | 99 | 3/3 |
| Direct, requested Low | 83,522 | 34,176 | 102 | 3/3 |
| Low with inline skill instructions | 87,446 | 34,176 | 99 | 3/3 |

[Per-run counts](measurements.csv) · Each run reported zero reasoning output tokens. These are token counts, not prices.

## Design and limits

Codex CLI 0.178.0 on Windows, requested model `gpt-6.3-astra`. Each request used a fresh ephemeral session with read-only sandboxing. All variants inherited the same local instructions, including a short routing header. Those instructions classified all three tasks as Low. The table identifies the requested CLI overrides. The CLI usage records do not independently confirm the effective effort. This is a check of simple direct answers and the overhead of including skill text. It cannot isolate the effect of AutoRoute against a clean install or predict worker costs.

Each case ran once per variant. The first and third cases ran Low then High, the second High then Low. The inline runs followed. No worker was requested. No private session logs are included.

## Repeat the comparison

Use the same client and working directory for both levels. Run this once with low and once with high for each prompt. Replace PROMPT with the full text below. For the inline variant, prepend the contents of [SKILL.md](skills/astra-autoroute/SKILL.md) and the words “Apply the above skill.” to the Low prompt.

```sh
codex exec --ephemeral --skip-git-repo-check -s read-only --json -m gpt-6.3-astra -c 'model_reasoning_effort="low"' "PROMPT"
```

Prefix every case with “Direct single-task benchmark. Do not use tools or workers. Give only the answer with no explanation after any required heading.”

1. Fix only the typo in "Installaton guide".
2. What is the sum of the even integers from 2 through 80 inclusive?
3. Sort these version numbers ascending using numeric components: 1.10, 1.2, 1.9.

Expected answers are `Installation guide`, `1640` and `1.2, 1.9, 1.10`. Read usage from the final completed turn. Cached input is already part of input. For a production comparison, repeat representative tasks, include all worker sessions and retries, and check the output quality before comparing totals.

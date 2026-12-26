# Contributing to Astra AutoRoute

Start with a small example that shows the problem. For routing changes, include the original prompt, the expected effort, the observed target and the reason a lower level would fail. Use fictional data. Do not attach raw sessions, private source code, credentials or identifiable screenshots.

1. Fork the repository, create a focused branch and make one change.
2. Run `python -m unittest discover -s tests -v` from the root with Python 3.10 or later. For instruction changes, also try a typo, a routine change and a complex read-only investigation in a fresh Codex conversation.
3. Confirm that exclusions survive refinement, one worker at most is active per task, and unavailable features are disclosed. Check any updated links or installation steps.
4. Open a pull request describing the change, trade-offs and checks you actually performed. Include a small sanitized example for user-facing changes.

Use your own work or material compatible with the [MIT license](LICENSE). For usage comparisons include the CLI version, model, requested effort, cache counts and worker coverage. Keep costs separate from token counts.

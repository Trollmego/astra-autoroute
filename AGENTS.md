# Release instructions

For every update, add a short plain-English entry to CHANGELOG.md under Unreleased. Before publishing, move those entries into a dated version section and keep all prior entries. Update README.md, version numbers, benchmarks and demo links where affected. Use tools/package.py to build the ZIP. Test the actual archive in a temporary home, scan it and its extracted files, then update the matching site hash and report. Publish only after checks pass. Verify the public downloads and changelog links. Never publish local logs, source paths or account details.

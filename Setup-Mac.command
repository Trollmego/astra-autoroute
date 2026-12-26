#!/bin/bash
cd "$(dirname "$0")" || exit 1
if ! command -v python3 >/dev/null; then
  echo "Install Python 3.10 or later, or use the Codex instructions in README.md."
  exit 1
fi
python3 -I -B manage.py "$@"

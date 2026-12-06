#!/usr/bin/env bash
cd "$(dirname "$0")" || exit 1
echo
echo "  Starting PharmaBot..."
echo
if command -v python3 >/dev/null 2>&1; then
  exec python3 run.py
elif command -v python >/dev/null 2>&1; then
  exec python run.py
else
  echo "  Python was not found. Install Python 3.8 or newer and try again."
  exit 1
fi

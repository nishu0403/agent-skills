#!/bin/sh
# One-command install: ./install.sh claude|codex|generic|all [options]
exec python3 "$(dirname "$0")/install.py" "$@"

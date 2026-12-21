#!/usr/bin/env bash
# macOS / Linux: ./start.sh   (add --demo for sample data, --host 0.0.0.0 for the school network)
cd "$(dirname "$0")" && python3 run.py "$@"

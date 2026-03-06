#!/usr/bin/env bash
set -euo pipefail

REPORT_PATH="${1:-legacy-flake8-report.txt}"

# Non-blocking visibility into legacy debt.
python -m flake8 --exit-zero pact settings > "$REPORT_PATH"

# Print summary tail to CI logs for quick triage.
echo "Wrote legacy lint report to $REPORT_PATH"
tail -n 40 "$REPORT_PATH" || true

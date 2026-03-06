#!/bin/bash

set -euo pipefail

echo "setup.sh is deprecated. Running scripts/bootstrap.sh instead."
exec ./scripts/bootstrap.sh "$@"

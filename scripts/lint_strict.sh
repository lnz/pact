#!/usr/bin/env bash
set -euo pipefail

# Blocking lint gate for maintained/new surfaces.
python -m flake8 pact/doctor.py tests scripts

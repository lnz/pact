# Install

## Prerequisites

- Python 3.9-3.14 (CI-tested support window)
- `git`
- `go`
- `curl`
- `tar`
- C build toolchain

## Bootstrap

From repository root:

```bash
./scripts/bootstrap.sh
```

This will:

1. Clone and build BalancedGo (pinned commit).
2. Download/build nauty (pinned version).
3. Install PACT in editable mode.
4. Run `pact-doctor --strict`.

## Manual install only

```bash
python -m pip install -e '.[dev]'
python -m pact.doctor
```

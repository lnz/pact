# Native Dependencies

PACT relies on external native tools for decomposition and optional isomorphism acceleration.

## BalancedGo

- Used for decomposition in `pact.simple.setup_pattern_for_homcount`.
- Resolved from:
  1. `$PACT_BALGO_PATH`
  2. `lib/BalancedGo/BalancedGo`
  3. `BalancedGo` on `PATH`

If missing, run:

```bash
./scripts/bootstrap.sh
```

## nauty / pynauty

- `pynauty` is required for nauty-accelerated hombase paths.
- Baseline functionality can still use slower alternatives where supported.

## Diagnostics

```bash
python -m pact.doctor
python -m pact.doctor --strict
```

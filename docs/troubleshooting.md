# Troubleshooting

## `BalancedGo binary not found`

Run:

```bash
./scripts/bootstrap.sh
```

If using a custom location:

```bash
export PACT_BALGO_PATH=/abs/path/to/BalancedGo
python -m pact.doctor
```

## `pynauty is not installed`

Install dependencies again:

```bash
python -m pip install -e '.[dev]'
```

Then rerun diagnostics:

```bash
python -m pact.doctor
```

## Runtime smoke test fails

Run strict diagnostics and include output in bug reports:

```bash
python -m pact.doctor --strict
```

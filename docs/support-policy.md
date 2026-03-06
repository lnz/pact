# Support Policy

This project sets version limits from explicit policy, not guesswork.

## Python version policy

`requires-python` follows this rule:

1. Lower bound = oldest Python version in CI matrix.
2. Upper bound = next minor after newest Python version in CI matrix.

Current values:

- CI tests: 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
- Package metadata: `>=3.9,<3.15`

If CI support changes, update both CI matrix and `requires-python` together.

## Dependency bound policy

Dependency ranges follow this rule:

1. Use minimum versions known to work with current code/tests.
2. Prefer major-version upper bounds (`<N+1`) only.
3. Use tighter caps only when there is a known incompatibility.

Current examples:

- `networkx>=2.8,<4`
- `pandas>=1.5,<3`
- `numpy>=1.24,<3`

## Release discipline

When changing support policy:

1. Update CI matrix first.
2. Run tests/lint across full matrix.
3. Update `pyproject.toml` bounds.
4. Update this page if policy changes.

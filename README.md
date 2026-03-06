# PACT: Pattern Counting Toolkit

PACT is a Python toolkit for exact graph pattern counting, including directed and undirected subgraph counting workflows.

## Quickstart

```bash
./scripts/bootstrap.sh
python -m pact.doctor --strict
python ./scripts/quickstart.py
```

## Documentation

- Local docs source: `docs/`
- Build and serve docs locally:

```bash
python -m pip install -e '.[docs]'
mkdocs serve
```

## Public API

End-user v1 API lives in `pact.simple`:

- `setup_pattern_for_homcount(...)`
- `count_homs(...)`

Low-level modules are considered internal/advanced.

## Notebooks

Existing notebooks remain available for exploratory workflows:

- `Tutorial 1 -- The Basics.ipynb`
- `Standard Counting.ipynb`
- `Standard Precomputations.ipynb`
- `Treelets -- Generate Raw Graphs.ipynb`

## Version Policy

Support-window and dependency-bound rationale is documented in [docs/support-policy.md](/Users/lnz/code/pacttest/docs/support-policy.md).

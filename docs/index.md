# PACT

PACT is a toolkit for exact graph pattern counting.

## Audience

This documentation is optimized for first-time public users who want to:

1. Install the toolkit reproducibly.
2. Run a first counting example quickly.
3. Understand required native dependencies.

## Main entrypoints

Use `pact.simple` for end-user workflows:

- `setup_pattern_for_homcount(F, threads=1, retries=5)`
- `count_homs(F, G, weight_df=None, per_vertex=True)`

Low-level modules in `pact.*` are advanced/internal unless explicitly documented.

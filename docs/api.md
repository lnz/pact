# API

## Public module

Use `pact.simple` as the public v1 API.

## `setup_pattern_for_homcount(F, threads=1, retries=5)`

- Input:
  - `F`: `networkx.Graph` or `pact.graphwrapper.GraphWrapper`
  - `threads`: decomposition worker processes
  - `retries`: decomposition attempts
- Output:
  - `GraphWrapper` with decomposition (`td`) and execution plan (`plan`) populated.
- Failure modes:
  - Raises runtime errors when BalancedGo is unavailable or returns invalid output.
  - Error message includes `pact.doctor` remediation.

## `count_homs(F, G, weight_df=None, per_vertex=True)`

- Input:
  - `F`: prepared or raw pattern graph
  - `G`: host graph
  - `weight_df`: optional weighted counting DataFrame
  - `per_vertex`: return per-vertex map if true, aggregate count if false
- Output:
  - `dict` (per-vertex mode) or aggregate numeric count.
- Behavior:
  - If `F.plan` is missing, setup is run automatically.

## Deprecated aliases

`setup_pattern` and `homcount` remain available with deprecation warnings.

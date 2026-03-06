# Quickstart

## 1. Validate setup

```bash
python -m pact.doctor --strict
```

## 2. Run scripted example

```bash
python ./scripts/quickstart.py
```

Expected output includes a non-negative homomorphism count.

## 3. Use API directly

```python
import networkx as nx
from pact.simple import setup_pattern_for_homcount, count_homs

F = nx.path_graph(2)
G = nx.path_graph(5)
F = setup_pattern_for_homcount(F, threads=1, retries=1)
print(count_homs(F, G, per_vertex=False))
```

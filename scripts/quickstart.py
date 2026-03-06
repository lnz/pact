#!/usr/bin/env python3
"""Minimal scripted quickstart equivalent to notebook intro."""

import networkx as nx

from pact.simple import count_homs, setup_pattern_for_homcount


def main() -> None:
    pattern = nx.path_graph(2)
    host = nx.path_graph(5)

    prepared = setup_pattern_for_homcount(pattern, threads=1, retries=1)
    total = count_homs(prepared, host, per_vertex=False)

    print("PACT quickstart")
    print(f"pattern_nodes={len(pattern.nodes())} host_nodes={len(host.nodes())}")
    print(f"hom_count={total}")


if __name__ == "__main__":
    main()

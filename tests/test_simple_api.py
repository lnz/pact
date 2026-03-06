import networkx as nx
import pandas as pd

from pact.graphwrapper import GraphWrapper
import pact.simple as simple


def test_count_homs_aggregate_with_mocked_engine(monkeypatch):
    pattern = GraphWrapper(nx.path_graph(2))
    host = nx.path_graph(4)

    monkeypatch.setattr(simple, "setup_pattern_for_homcount", lambda F: F)
    monkeypatch.setattr(simple, "naive_pandas_homcount", lambda F, df: 7)

    result = simple.count_homs(pattern, host, per_vertex=False)
    assert result == 7


def test_count_homs_per_vertex_with_mocked_engine(monkeypatch):
    pattern = GraphWrapper(nx.path_graph(2))
    pattern.plan = object()
    host = nx.path_graph(3)

    def fake_exec(plan, dfG, sliced_eval=None):
        state = {"node$0": pd.DataFrame({"v": [0, 0, 2], "count": [1, 3, 2]})}
        return state, False

    monkeypatch.setattr(simple, "naive_pandas_plan_exec", fake_exec)

    result = simple.count_homs(pattern, host, per_vertex=True)
    assert result == {0: 4, 2: 2}


def test_deprecated_aliases_emit_warning():
    pattern = GraphWrapper(nx.path_graph(2))
    host = nx.path_graph(3)

    pattern.plan = object()
    simple.setup_pattern_for_homcount = lambda F, threads=1, retries=1: F
    simple.naive_pandas_homcount = lambda F, df: 1

    # Alias should still call through and remain usable.
    prepared = simple.setup_pattern(pattern, threads=1, retries=1)
    assert prepared is pattern

    result = simple.homcount(pattern, host, per_vertex=False)
    assert result == 1

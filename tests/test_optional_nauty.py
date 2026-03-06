import pytest

import pact.hombase as hombase
from pact.graphwrapper import GraphWrapper
import networkx as nx


def test_hombase_nauty_missing_gives_actionable_error(monkeypatch):
    monkeypatch.setattr(hombase, "pynauty", None)

    g = GraphWrapper(nx.path_graph(2))
    with pytest.raises(ImportError) as exc:
        hombase.hombase_coeffs_nauty(g, spasm_space={})

    message = str(exc.value)
    assert "python -m pact.doctor --strict" in message

from langgraph.pregel import Pregel

from flows.extractor.graph import graph


def test_extractor_graph_is_compiled_pregel() -> None:
    assert isinstance(graph, Pregel)
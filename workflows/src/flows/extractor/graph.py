from __future__ import annotations

from langgraph.graph import END, StateGraph

from flows.extractor.nodes.extract import extract_node
from flows.extractor.state import State

builder = StateGraph(State)

builder.add_node("extractor", extract_node)
builder.set_entry_point("extractor")
builder.add_edge("extractor", END)

graph = builder.compile()
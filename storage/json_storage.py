
"""
JSON serialization and deserialization for graphs.
"""

import json
import os
from model.graph import Graph
from model.graph_types import DirectedGraph, UndirectedGraph, WeightedGraph


def save_graph(graph: Graph, filepath: str) -> None:
    """Save graph to JSON file."""
    data = graph.to_dict()
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"Graph saved to {filepath}")


def load_graph(filepath: str) -> Graph:
    """Load graph from JSON file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File '{filepath}' not found.")

    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)

    graph_type = data.get("type", "")
    type_map: dict[str, type[Graph]] = {
        "directed": DirectedGraph,
        "undirected": UndirectedGraph,
        "weighted": WeightedGraph,
    }

    if graph_type not in type_map:
        raise ValueError(f"Unknown graph type in file: '{graph_type}'")

    return type_map[graph_type].from_dict(data)


"""
Factory pattern for creating different graph types.
"""

from model.graph import Graph
from model.graph_types import DirectedGraph, UndirectedGraph, WeightedGraph


class GraphFactory:
    """Factory class to create graph instances by type."""

    _types: dict[str, type[Graph]] = {
        "directed": DirectedGraph,
        "undirected": UndirectedGraph,
        "weighted": WeightedGraph,
    }

    @classmethod
    def create_graph(cls, graph_type: str) -> Graph:
        """
        Create a graph of the specified type.
        Args:
            graph_type: 'directed', 'undirected', or 'weighted'.
        Returns:
            Graph instance.
        Raises:
            ValueError if type is unknown.
        """
        graph_type = graph_type.lower().strip()
        if graph_type not in cls._types:
            raise ValueError(
                f"Unknown graph type: '{graph_type}'. "
                f"Available: {list(cls._types.keys())}"
            )
        return cls._types[graph_type]()

    @classmethod
    def get_available_types(cls) -> list[str]:
        return list(cls._types.keys())

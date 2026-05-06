"""
Concrete graph types: Directed, Undirected, Weighted.
Demonstrates inheritance and polymorphism.
"""

from model.graph import Graph, GraphNode


class DirectedGraph(Graph):
    """Directed graph. Edge goes from -> to only."""

    def add_edge(self, from_name: str, to_name: str, weight: float = 1.0) -> None:
        if from_name not in self._nodes or to_name not in self._nodes:
            raise ValueError("Both nodes must exist.")
        from_node = self._nodes[from_name]
        to_node = self._nodes[to_name]
        if to_node not in self._adj_list[from_node]:
            self._adj_list[from_node].append(to_node)

    def to_dict(self) -> dict:
        return {
            "type": "directed",
            "nodes": list(self._nodes.keys()),
            "edges": [
                {"from": u.name, "to": v.name}
                for u, neighbors in self._adj_list.items()
                for v in neighbors
            ]
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'DirectedGraph':
        g = cls()
        for name in data["nodes"]:
            g.add_node(name)
        for edge in data["edges"]:
            g.add_edge(edge["from"], edge["to"])
        return g


class UndirectedGraph(Graph):
    """Undirected graph. Edge goes both ways."""

    def add_edge(self, from_name: str, to_name: str, weight: float = 1.0) -> None:
        if from_name not in self._nodes or to_name not in self._nodes:
            raise ValueError("Both nodes must exist.")
        from_node = self._nodes[from_name]
        to_node = self._nodes[to_name]
        if to_node not in self._adj_list[from_node]:
            self._adj_list[from_node].append(to_node)
            self._adj_list[to_node].append(from_node)

    def remove_edge(self, from_name: str, to_name: str) -> None:
        if from_name not in self._nodes or to_name not in self._nodes:
            raise ValueError("Node not found.")
        from_node = self._nodes[from_name]
        to_node = self._nodes[to_name]
        if to_node in self._adj_list[from_node]:
            self._adj_list[from_node].remove(to_node)
            self._adj_list[to_node].remove(from_node)

    def to_dict(self) -> dict:
        seen = set()
        edges = []
        for u, neighbors in self._adj_list.items():
            for v in neighbors:
                key = tuple(sorted((u.name, v.name)))
                if key not in seen:
                    edges.append({"from": u.name, "to": v.name})
                    seen.add(key)
        return {
            "type": "undirected",
            "nodes": list(self._nodes.keys()),
            "edges": edges
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'UndirectedGraph':
        g = cls()
        for name in data["nodes"]:
            g.add_node(name)
        for edge in data["edges"]:
            g.add_edge(edge["from"], edge["to"])
        return g


class WeightedGraph(Graph):
    """Weighted directed graph with edge weights."""

    def __init__(self):
        super().__init__()
        self._weights: dict[tuple[GraphNode, GraphNode], float] = {}

    @property
    def weights(self) -> dict[tuple[GraphNode, GraphNode], float]:
        return self._weights

    def add_edge(self, from_name: str, to_name: str, weight: float = 1.0) -> None:
        if weight < 0:
            raise ValueError("Weight must be non-negative.")
        if from_name not in self._nodes or to_name not in self._nodes:
            raise ValueError("Both nodes must exist.")
        from_node = self._nodes[from_name]
        to_node = self._nodes[to_name]
        if to_node not in self._adj_list[from_node]:
            self._adj_list[from_node].append(to_node)
            self._weights[(from_node, to_node)] = weight

    def get_weight(self, from_name: str, to_name: str) -> float:
        if from_name not in self._nodes or to_name not in self._nodes:
            raise ValueError("Node not found.")
        from_node = self._nodes[from_name]
        to_node = self._nodes[to_name]
        return self._weights.get((from_node, to_node), float('inf'))

    def to_dict(self) -> dict:
        return {
            "type": "weighted",
            "nodes": list(self._nodes.keys()),
            "edges": [
                {"from": u.name, "to": v.name, "weight": w}
                for (u, v), w in self._weights.items()
            ]
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'WeightedGraph':
        g = cls()
        for name in data["nodes"]:
            g.add_node(name)
        for edge in data["edges"]:
            g.add_edge(edge["from"], edge["to"], edge.get("weight", 1.0))
        return g

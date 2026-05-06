"""
Base classes for graph representation.
GraphNode and Graph with common operations.
"""

from typing import Optional, Any


class GraphNode:
    """Represents a vertex in a graph."""

    def __init__(self, name: str, data: Optional[Any] = None):
        self._name = name
        self._data = data

    @property
    def name(self) -> str:
        return self._name

    @property
    def data(self) -> Optional[Any]:
        return self._data

    @data.setter
    def data(self, value: Any) -> None:
        self._data = value

    def __str__(self) -> str:
        return f"Node({self._name})"

    def __repr__(self) -> str:
        return self.__str__()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, GraphNode):
            return False
        return self._name == other._name

    def __hash__(self) -> int:
        return hash(self._name)


class Graph:
    """Base class for all graph types."""

    def __init__(self):
        self._nodes: dict[str, GraphNode] = {}
        self._adj_list: dict[GraphNode, list[GraphNode]] = {}

    @property
    def nodes(self) -> dict[str, GraphNode]:
        return self._nodes

    @property
    def adj_list(self) -> dict[GraphNode, list[GraphNode]]:
        return self._adj_list

    def add_node(self, name: str, data: Any = None) -> GraphNode:
        """Add a vertex. Raises ValueError if name already exists."""
        if name in self._nodes:
            raise ValueError(f"Node '{name}' already exists.")
        node = GraphNode(name, data)
        self._nodes[name] = node
        self._adj_list[node] = []
        return node

    def remove_node(self, name: str) -> None:
        """Remove a vertex and all its edges."""
        if name not in self._nodes:
            raise ValueError(f"Node '{name}' not found.")
        node = self._nodes[name]
        del self._adj_list[node]
        del self._nodes[name]
        for n in self._adj_list:
            self._adj_list[n] = [v for v in self._adj_list[n] if v != node]

    def add_edge(self, from_name: str, to_name: str, weight: float = 1.0) -> None:
        """Add an edge. Override in subclasses for specifics."""
        raise NotImplementedError

    def remove_edge(self, from_name: str, to_name: str) -> None:
        """Remove an edge."""
        if from_name not in self._nodes or to_name not in self._nodes:
            raise ValueError("Node not found.")
        from_node = self._nodes[from_name]
        to_node = self._nodes[to_name]
        if to_node in self._adj_list[from_node]:
            self._adj_list[from_node].remove(to_node)

    def get_neighbors(self, name: str) -> list[GraphNode]:
        """Return neighbors of a node."""
        if name not in self._nodes:
            raise ValueError(f"Node '{name}' not found.")
        return self._adj_list[self._nodes[name]]

    def has_node(self, name: str) -> bool:
        return name in self._nodes

    def has_edge(self, from_name: str, to_name: str) -> bool:
        if from_name not in self._nodes or to_name not in self._nodes:
            return False
        return self._nodes[to_name] in self._adj_list[self._nodes[from_name]]

    def node_count(self) -> int:
        return len(self._nodes)

    def edge_count(self) -> int:
        return sum(len(neighbors) for neighbors in self._adj_list.values())

    def to_dict(self) -> dict:
        """Serialize graph to dictionary."""
        pass

    @classmethod
    def from_dict(cls, data: dict) -> 'Graph':
        """Create graph from dictionary."""
        pass

    def __str__(self) -> str:
        result = f"{self.__class__.__name__}:\n"
        for node, neighbors in self._adj_list.items():
            result += f"  {node.name} -> {[n.name for n in neighbors]}\n"
        return result


"""
Depth-First Search (DFS) algorithm for graph traversal.
"""

from model.graph import Graph, GraphNode


def dfs_recursive(graph: Graph, start_name: str) -> list[str]:
    """Recursive DFS traversal."""
    if start_name not in graph.nodes:
        raise ValueError(f"Node '{start_name}' not found.")

    visited: set[GraphNode] = set()
    order: list[str] = []

    def _dfs(node: GraphNode) -> None:
        visited.add(node)
        order.append(node.name)
        for neighbor in graph.adj_list[node]:
            if neighbor not in visited:
                _dfs(neighbor)

    _dfs(graph.nodes[start_name])
    return order


def dfs_iterative(graph: Graph, start_name: str) -> list[str]:
    """Iterative DFS using a stack."""
    if start_name not in graph.nodes:
        raise ValueError(f"Node '{start_name}' not found.")

    start = graph.nodes[start_name]
    visited: set[GraphNode] = set()
    order: list[str] = []
    stack: list[GraphNode] = [start]

    while stack:
        current = stack.pop()
        if current not in visited:
            visited.add(current)
            order.append(current.name)
            for neighbor in reversed(graph.adj_list[current]):
                if neighbor not in visited:
                    stack.append(neighbor)

    return order


"""
Dijkstra's algorithm for shortest path in weighted graphs.
"""

import heapq
from model.graph import Graph, GraphNode
from model.graph_types import WeightedGraph


def dijkstra(graph: Graph, start_name: str, end_name: str) -> tuple[list[str], float]:
    """
    Find shortest path and its total weight.
    Works on WeightedGraph (uses get_weight method).
    Returns (path_list, total_weight).
    """
    if not isinstance(graph, WeightedGraph):
        raise TypeError("Dijkstra requires a WeightedGraph.")

    if start_name not in graph.nodes or end_name not in graph.nodes:
        raise ValueError("Nodes not found.")

    start = graph.nodes[start_name]
    end = graph.nodes[end_name]

    distances: dict[GraphNode, float] = {node: float('inf') for node in graph.nodes.values()}
    distances[start] = 0
    previous: dict[GraphNode, GraphNode | None] = {node: None for node in graph.nodes.values()}
    pq: list[tuple[float, GraphNode]] = [(0, start)]
    visited: set[GraphNode] = set()

    while pq:
        current_dist, current = heapq.heappop(pq)

        if current in visited:
            continue
        visited.add(current)

        if current == end:
            break

        for neighbor in graph.adj_list[current]:
            weight = graph.get_weight(current.name, neighbor.name)
            distance = current_dist + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current
                heapq.heappush(pq, (distance, neighbor))

    if distances[end] == float('inf'):
        return [], float('inf')

    path = []
    node: GraphNode | None = end
    while node is not None:
        path.append(node.name)
        node = previous[node]
    return path[::-1], distances[end]

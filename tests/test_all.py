"""
Tests for Graph Navigator.
Positive, negative, and boundary cases.
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from model.graph import GraphNode  # noqa: E402
from model.graph_types import DirectedGraph, UndirectedGraph, WeightedGraph  # noqa: E402
from factory.graph_factory import GraphFactory  # noqa: E402
from algorithms.bfs import bfs, bfs_shortest_path  # noqa: E402
from algorithms.dfs import dfs_recursive, dfs_iterative  # noqa: E402
from algorithms.dijkstra import dijkstra  # noqa: E402
from storage.json_storage import save_graph, load_graph  # noqa: E402


class TestGraphNode(unittest.TestCase):
    """GraphNode tests."""

    def test_create_node(self):
        n = GraphNode("A")
        self.assertEqual(n.name, "A")

    def test_node_equality(self):
        self.assertEqual(GraphNode("A"), GraphNode("A"))

    def test_node_hash(self):
        s = {GraphNode("A"), GraphNode("B")}
        self.assertIn(GraphNode("A"), s)


class TestDirectedGraph(unittest.TestCase):
    """Directed graph tests."""

    def setUp(self):
        self.g = DirectedGraph()
        self.g.add_node("A")
        self.g.add_node("B")

    def test_add_node(self):
        self.assertEqual(self.g.node_count(), 2)

    def test_add_duplicate_node(self):
        with self.assertRaises(ValueError):
            self.g.add_node("A")

    def test_add_edge(self):
        self.g.add_edge("A", "B")
        self.assertTrue(self.g.has_edge("A", "B"))
        self.assertFalse(self.g.has_edge("B", "A"))

    def test_add_edge_missing_node(self):
        with self.assertRaises(ValueError):
            self.g.add_edge("A", "C")

    def test_remove_node(self):
        self.g.add_edge("A", "B")
        self.g.remove_node("B")
        self.assertFalse(self.g.has_node("B"))
        self.assertEqual(self.g.edge_count(), 0)


class TestUndirectedGraph(unittest.TestCase):
    """Undirected graph tests."""

    def setUp(self):
        self.g = UndirectedGraph()
        self.g.add_node("X")
        self.g.add_node("Y")

    def test_edge_bidirectional(self):
        self.g.add_edge("X", "Y")
        self.assertTrue(self.g.has_edge("X", "Y"))
        self.assertTrue(self.g.has_edge("Y", "X"))


class TestWeightedGraph(unittest.TestCase):
    """Weighted graph tests."""

    def setUp(self):
        self.g = WeightedGraph()
        self.g.add_node("S")
        self.g.add_node("T")

    def test_weight(self):
        self.g.add_edge("S", "T", 5.0)
        self.assertEqual(self.g.get_weight("S", "T"), 5.0)

    def test_negative_weight(self):
        with self.assertRaises(ValueError):
            self.g.add_edge("S", "T", -1.0)


class TestGraphFactory(unittest.TestCase):
    """Factory tests."""

    def test_create_directed(self):
        g = GraphFactory.create_graph("directed")
        self.assertIsInstance(g, DirectedGraph)

    def test_create_unknown(self):
        with self.assertRaises(ValueError):
            GraphFactory.create_graph("hyper")


class TestBFS(unittest.TestCase):
    """BFS tests."""

    def setUp(self):
        self.g = DirectedGraph()
        for name in "ABCD":
            self.g.add_node(name)
        self.g.add_edge("A", "B")
        self.g.add_edge("A", "C")
        self.g.add_edge("B", "D")

    def test_traversal(self):
        order = bfs(self.g, "A")
        self.assertEqual(order[0], "A")

    def test_shortest_path(self):
        path = bfs_shortest_path(self.g, "A", "D")
        self.assertEqual(path, ["A", "B", "D"])

    def test_no_path(self):
        path = bfs_shortest_path(self.g, "D", "A")
        self.assertEqual(path, [])


class TestDFS(unittest.TestCase):
    """DFS tests."""

    def setUp(self):
        self.g = DirectedGraph()
        for name in "ABCD":
            self.g.add_node(name)
        self.g.add_edge("A", "B")
        self.g.add_edge("A", "C")
        self.g.add_edge("B", "D")

    def test_recursive(self):
        order = dfs_recursive(self.g, "A")
        self.assertEqual(order[0], "A")
        self.assertIn("D", order)

    def test_iterative(self):
        order = dfs_iterative(self.g, "A")
        self.assertEqual(order[0], "A")


class TestDijkstra(unittest.TestCase):
    """Dijkstra tests."""

    def setUp(self):
        self.g = WeightedGraph()
        for name in "ABC":
            self.g.add_node(name)
        self.g.add_edge("A", "B", 1)
        self.g.add_edge("B", "C", 2)
        self.g.add_edge("A", "C", 10)

    def test_path(self):
        path, dist = dijkstra(self.g, "A", "C")
        self.assertEqual(path, ["A", "B", "C"])
        self.assertEqual(dist, 3)

    def test_no_path(self):
        self.g.add_node("D")
        path, dist = dijkstra(self.g, "A", "D")
        self.assertEqual(path, [])
        self.assertEqual(dist, float('inf'))


class TestJSON(unittest.TestCase):
    """JSON save/load tests."""

    def setUp(self):
        self.filename = "test_graph.json"
        self.g = DirectedGraph()
        self.g.add_node("A")
        self.g.add_node("B")
        self.g.add_edge("A", "B")

    def tearDown(self):
        if os.path.exists(self.filename):
            os.remove(self.filename)

    def test_save_load(self):
        save_graph(self.g, self.filename)
        loaded = load_graph(self.filename)
        self.assertTrue(loaded.has_node("A"))
        self.assertTrue(loaded.has_edge("A", "B"))


if __name__ == "__main__":
    unittest.main()

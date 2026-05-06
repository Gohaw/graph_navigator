
"""
Main entry point — Controller in MVC pattern.
Connects Model, View, and algorithms.
"""

from model.graph import Graph
from factory.graph_factory import GraphFactory
from algorithms.bfs import bfs, bfs_shortest_path
from algorithms.dfs import dfs_iterative
from algorithms.dijkstra import dijkstra
from storage.json_storage import save_graph, load_graph
from view.console_view import ConsoleView


class GraphController:
    """Main application controller."""

    def __init__(self):
        self.view = ConsoleView()
        self.graph: Graph | None = None

    def run(self) -> None:
        """Main loop."""
        self.view.show_welcome()

        while True:
            self.view.show_menu()
            choice = self.view.get_choice()

            try:
                if choice == "0":
                    self.view.show_message("Goodbye!")
                    break
                elif choice == "1":
                    self._create_graph()
                elif choice == "2":
                    self._add_node()
                elif choice == "3":
                    self._remove_node()
                elif choice == "4":
                    self._add_edge()
                elif choice == "5":
                    self._remove_edge()
                elif choice == "6":
                    self._show_graph()
                elif choice == "7":
                    self._bfs_traversal()
                elif choice == "8":
                    self._dfs_traversal()
                elif choice == "9":
                    self._bfs_path()
                elif choice == "10":
                    self._dijkstra_path()
                elif choice == "11":
                    self._save_graph()
                elif choice == "12":
                    self._load_graph()
                else:
                    self.view.show_error("Invalid choice.")
            except Exception as e:
                self.view.show_error(str(e))

    def _require_graph(self) -> Graph:
        if self.graph is None:
            raise ValueError("No graph. Create or load one first.")
        return self.graph

    def _create_graph(self) -> None:
        graph_type = self.view.get_graph_type()
        self.graph = GraphFactory.create_graph(graph_type)
        self.view.show_message(f"Created {graph_type} graph.")

    def _add_node(self) -> None:
        g = self._require_graph()
        name = self.view.get_node_name()
        g.add_node(name)
        self.view.show_message(f"Node '{name}' added.")

    def _remove_node(self) -> None:
        g = self._require_graph()
        name = self.view.get_node_name()
        g.remove_node(name)
        self.view.show_message(f"Node '{name}' removed.")

    def _add_edge(self) -> None:
        g = self._require_graph()
        from_name, to_name = self.view.get_edge_info()
        if hasattr(g, 'get_weight'):
            weight = self.view.get_weight()
            g.add_edge(from_name, to_name, weight)
            self.view.show_message(f"Edge {from_name} -> {to_name} (w={weight}) added.")
        else:
            g.add_edge(from_name, to_name)
            self.view.show_message(f"Edge {from_name} -> {to_name} added.")

    def _remove_edge(self) -> None:
        g = self._require_graph()
        from_name, to_name = self.view.get_edge_info()
        g.remove_edge(from_name, to_name)
        self.view.show_message(f"Edge {from_name} -> {to_name} removed.")

    def _show_graph(self) -> None:
        g = self._require_graph()
        self.view.show_graph(g)
        self.view.show_message(f"Nodes: {g.node_count()}, Edges: {g.edge_count()}")

    def _bfs_traversal(self) -> None:
        g = self._require_graph()
        start = self.view.get_start_node("start")
        order = bfs(g, start)
        self.view.show_traversal(order)

    def _dfs_traversal(self) -> None:
        g = self._require_graph()
        start = self.view.get_start_node("start")
        order = dfs_iterative(g, start)
        self.view.show_traversal(order)

    def _bfs_path(self) -> None:
        g = self._require_graph()
        start = self.view.get_start_node("start")
        end = self.view.get_start_node("end")
        path = bfs_shortest_path(g, start, end)
        self.view.show_path(path)

    def _dijkstra_path(self) -> None:
        g = self._require_graph()
        start = self.view.get_start_node("start")
        end = self.view.get_start_node("end")
        path, distance = dijkstra(g, start, end)
        self.view.show_path(path, distance)

    def _save_graph(self) -> None:
        g = self._require_graph()
        filename = self.view.get_filename()
        save_graph(g, filename)

    def _load_graph(self) -> None:
        filename = self.view.get_filename()
        self.graph = load_graph(filename)
        self.view.show_message(f"Graph loaded from {filename}")


def main():
    app = GraphController()
    app.run()


if __name__ == "__main__":
    main()

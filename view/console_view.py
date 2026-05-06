
"""
Console View (MVC) — handles all input and output.
"""


class ConsoleView:
    """Displays menus, gets user input, prints results."""

    @staticmethod
    def show_welcome() -> None:
        print("=" * 50)
        print("  GRAPH NAVIGATOR")
        print("  Work with graphs: BFS, DFS, Dijkstra, JSON")
        print("=" * 50)

    @staticmethod
    def show_menu() -> None:
        print("\n--- MAIN MENU ---")
        print(" 1. Create new graph")
        print(" 2. Add node")
        print(" 3. Remove node")
        print(" 4. Add edge")
        print(" 5. Remove edge")
        print(" 6. Show graph")
        print(" 7. BFS traversal")
        print(" 8. DFS traversal")
        print(" 9. Find shortest path (BFS)")
        print("10. Find shortest path (Dijkstra)")
        print("11. Save to JSON")
        print("12. Load from JSON")
        print(" 0. Exit")

    @staticmethod
    def get_choice() -> str:
        return input("\nYour choice: ").strip()

    @staticmethod
    def get_graph_type() -> str:
        print("\nAvailable types: directed, undirected, weighted")
        return input("Graph type: ").strip().lower()

    @staticmethod
    def get_node_name() -> str:
        name = input("Node name: ").strip()
        if not name:
            raise ValueError("Node name cannot be empty.")
        return name

    @staticmethod
    def get_edge_info() -> tuple[str, str]:
        from_name = input("From node: ").strip()
        to_name = input("To node: ").strip()
        if not from_name or not to_name:
            raise ValueError("Node names cannot be empty.")
        return from_name, to_name

    @staticmethod
    def get_weight() -> float:
        try:
            w = float(input("Edge weight: ").strip())
            if w < 0:
                raise ValueError("Weight must be non-negative.")
            return w
        except ValueError:
            raise ValueError("Invalid weight. Must be a non-negative number.")

    @staticmethod
    def get_start_node(label: str = "start") -> str:
        name = input(f"Enter {label} node: ").strip()
        if not name:
            raise ValueError("Node name cannot be empty.")
        return name

    @staticmethod
    def get_filename() -> str:
        name = input("Filename (e.g., graph.json): ").strip()
        if not name.endswith(".json"):
            name += ".json"
        return name

    @staticmethod
    def show_message(msg: str) -> None:
        print(f"[INFO] {msg}")

    @staticmethod
    def show_error(msg: str) -> None:
        print(f"[ERROR] {msg}")

    @staticmethod
    def show_graph(graph) -> None:
        print(str(graph))

    @staticmethod
    def show_path(path: list[str], distance: float = None) -> None:
        if not path:
            print("No path found.")
            return
        arrow = " -> "
        print(f"Path: {arrow.join(path)}")
        if distance is not None:
            print(f"Total distance: {distance}")

    @staticmethod
    def show_traversal(order: list[str]) -> None:
        if not order:
            print("No nodes visited.")
            return
        arrow = " -> "
        print(f"Traversal order: {arrow.join(order)}")

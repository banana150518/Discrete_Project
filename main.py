import sys
import argparse

from graph import load_graph_from_file, Graph
from traversal import run_dfs_bfs
from dijkstra import dijkstra


def print_dijkstra_result(graph: Graph, src: int, dest: int) -> None:
    """คำนวณและแสดงเส้นทางสั้นที่สุดจาก src ไป dest."""
    try:
        distance, path = dijkstra(graph, src, dest)

        if path:
            print(f"Shortest distance: {distance}")
            print("Path:", " -> ".join(map(str, path)))
        else:
            print(f"No path found from {src} to {dest}.")

    except ValueError as error:
        print(f"Error: {error}")


def run_menu_mode(graph: Graph) -> None:
    """Run interactive CLI menu for selecting graph algorithms."""
    while True:
        print("\n" + "=" * 45)
        print("              Algorithm Menu")
        print("=" * 45)
        print("1. DFS & BFS (Graph Traversal)")
        print("2. Dijkstra (Shortest Path)")
        print("3. Prim (Minimum Spanning Tree) [TODO]")
        print("4. Kruskal (Minimum Spanning Tree) [TODO]")
        print("5. Show Graph Structure (Adjacency & Edge List)")
        print("0. Exit")
        print("-" * 45)

        choice = input("Select an option (0-5): ").strip()

        if choice == "1":
            try:
                start = int(input(
                    f"Enter start vertex (0 to {graph.num_vertices - 1}): "
                ))

                if not (0 <= start < graph.num_vertices):
                    print(
                        f"Error: Vertex must be between "
                        f"0 and {graph.num_vertices - 1}."
                    )
                    continue

                print(f"\n[DFS & BFS] Start vertex: {start}")
                run_dfs_bfs(graph, start, mode="dfs_bfs")

            except ValueError:
                print("Error: Please enter a valid integer.")

        elif choice == "2":
            try:
                src = int(input(
                    f"Enter source vertex (0 to {graph.num_vertices - 1}): "
                ))
                dest = int(input(
                    f"Enter destination vertex (0 to {graph.num_vertices - 1}): "
                ))

                if not (
                    0 <= src < graph.num_vertices
                    and 0 <= dest < graph.num_vertices
                ):
                    print(
                        f"Error: Vertices must be between "
                        f"0 and {graph.num_vertices - 1}."
                    )
                    continue

                print(f"\n[Dijkstra] {src} -> {dest}")
                print_dijkstra_result(graph, src, dest)

            except ValueError:
                print("Error: Please enter a valid integer.")

        elif choice == "3":
            try:
                start = int(input(
                    f"Enter start vertex (0 to {graph.num_vertices - 1}): "
                ))

                if not (0 <= start < graph.num_vertices):
                    print(
                        f"Error: Vertex must be between "
                        f"0 and {graph.num_vertices - 1}."
                    )
                    continue

                print(f"\n[Prim] Start vertex: {start} (Not implemented yet)")

            except ValueError:
                print("Error: Please enter a valid integer.")

        elif choice == "4":
            print("\n[Kruskal] (Not implemented yet)")

        elif choice == "5":
            print("\nGraph Structure:")
            print("\n[Adjacency List]")
            for vertex, neighbors in graph.adj_list.items():
                print(f"  {vertex} -> {neighbors}")

            print("\n[Edge List]")
            for u, v, weight in graph.edge_list:
                print(f"  ({u}, {v}) weight={weight}")

        elif choice == "0":
            print("Exiting program.")
            break

        else:
            print("Invalid option. Please select 0-5.")


def run_cli_args_mode(args, graph: Graph) -> None:
    """Run the selected algorithm directly from command-line arguments."""
    algo = args.algo.lower()

    if algo in ("dfs", "bfs", "dfs_bfs"):
        if args.start is None:
            print("Error: Please specify start vertex with --start <node>.")
            return

        if not (0 <= args.start < graph.num_vertices):
            print(
                f"Error: Vertex {args.start} is out of range "
                f"[0, {graph.num_vertices - 1}]."
            )
            return

        print(f"Running {algo.upper()} from vertex {args.start}")
        run_dfs_bfs(graph, args.start, mode=algo)

    elif algo == "dijkstra":
        if args.start is None or args.end is None:
            print(
                "Error: Please specify source and destination with "
                "--start <node> --end <node>."
            )
            return

        if not (
            0 <= args.start < graph.num_vertices
            and 0 <= args.end < graph.num_vertices
        ):
            print(
                f"Error: Vertices must be in range "
                f"[0, {graph.num_vertices - 1}]."
            )
            return

        print(f"Running Dijkstra: {args.start} -> {args.end}")
        print_dijkstra_result(graph, args.start, args.end)

    elif algo == "prim":
        if args.start is None:
            print("Error: Please specify start vertex with --start <node>.")
            return

        if not (0 <= args.start < graph.num_vertices):
            print(
                f"Error: Vertex {args.start} is out of range "
                f"[0, {graph.num_vertices - 1}]."
            )
            return

        print(f"Running Prim from vertex {args.start} (Not implemented yet)")

    elif algo == "kruskal":
        print("Running Kruskal (Not implemented yet)")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="CSS113 Graph Algorithms Project"
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Path to the graph input file (.txt)"
    )
    parser.add_argument(
        "--algo",
        choices=["dfs", "bfs", "dfs_bfs", "dijkstra", "prim", "kruskal"],
        help="Algorithm to run",
    )
    parser.add_argument(
        "--start",
        type=int,
        help="Start vertex (for DFS, BFS, Dijkstra, Prim)"
    )
    parser.add_argument(
        "--end",
        type=int,
        help="Destination vertex (for Dijkstra)"
    )

    args = parser.parse_args()

    filepath = args.file
    if not filepath:
        print("=" * 45)
        print("     CSS113 Graph Algorithms Project")
        print("=" * 45)
        filepath = input(
            "Enter graph file path (e.g., input_sample.txt): "
        ).strip()

    graph = load_graph_from_file(filepath)
    if graph is None:
        sys.exit(1)

    if args.algo:
        run_cli_args_mode(args, graph)
    else:
        run_menu_mode(graph)


if __name__ == "__main__":
    main()
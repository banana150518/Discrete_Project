class Graph:
    """Undirected weighted graph storing adjacency list and edge list."""

    def __init__(self, num_vertices: int):
        self.num_vertices = num_vertices
        self.adj_list = {i: [] for i in range(num_vertices)}
        self.edge_list = []

    def add_edge(self, u: int, v: int, weight: float) -> None:
        """Add an undirected weighted edge between u and v."""
        self.adj_list[u].append((v, weight))
        self.adj_list[v].append((u, weight))
        self.edge_list.append((u, v, weight))


def load_graph_from_file(filepath: str) -> Graph | None:
    """Load an undirected weighted graph from a text file (N M followed by M lines of u v w)."""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]

        if not lines:
            print(f"Error: File '{filepath}' is empty.")
            return None

        first_line = lines[0].split()
        n = int(first_line[0])
        m = int(first_line[1])

        graph = Graph(n)
        seen_edges = set()

        for i in range(1, m + 1):
            if i >= len(lines):
                print(f"Warning: Expected {m} edges, but reached end of file early.")
                break

            parts = lines[i].split()
            u = int(parts[0])
            v = int(parts[1])
            w = float(parts[2]) if "." in parts[2] else int(parts[2])

            if not (0 <= u < n and 0 <= v < n):
                print(f"Error: Vertex ({u}, {v}) is out of range [0, {n - 1}].")
                return None
            if u == v:
                print(f"Error: Self-loop detected at vertex {u}.")
                return None

            edge_key = (min(u, v), max(u, v))
            if edge_key in seen_edges:
                print(f"Error: Duplicate edge ({edge_key[0]}, {edge_key[1]}) detected.")
                return None
            seen_edges.add(edge_key)

            graph.add_edge(u, v, w)

        print(f"Loaded graph: {graph.num_vertices} vertices, {len(graph.edge_list)} edges.")
        return graph

    except FileNotFoundError:
        print(f"Error: File '{filepath}' not found.")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None

import heapq
from graph import Graph


# ---------------------------------------------------------------------------
# Union-Find (Disjoint Set) : used by Kruskal to detect cycles
# ---------------------------------------------------------------------------
class UnionFind:
    """Disjoint-set with path compression and union by rank."""

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        """Return the root (representative) of x's set."""
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path compression
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        """Merge sets of a and b. Return False if already in the same set."""
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True


# ---------------------------------------------------------------------------
# Prim
# ---------------------------------------------------------------------------
def prim(graph: Graph, start: int) -> tuple[list[tuple[int, int, float]], float]:
    """Run Prim's algorithm from start; return (mst_edges, total_weight).

    Each edge is (parent, child, weight). If the graph is disconnected,
    only the component containing start is spanned.
    """
    visited = set()
    mst_edges = []
    total_weight = 0
    # Heap entries: (weight, parent, vertex). Ties broken by smaller ids.
    heap = [(0, -1, start)]

    while heap:
        w, parent, u = heapq.heappop(heap)
        if u in visited:
            continue

        visited.add(u)
        if parent != -1:
            mst_edges.append((parent, u, w))
            total_weight += w

        for v, weight in graph.adj_list[u]:
            if v not in visited:
                heapq.heappush(heap, (weight, u, v))

    return mst_edges, total_weight


# ---------------------------------------------------------------------------
# Kruskal
# ---------------------------------------------------------------------------
def kruskal(graph: Graph) -> tuple[list[tuple[int, int, float]], float]:
    """Run Kruskal's algorithm; return (mst_edges, total_weight).

    If the graph is disconnected, the result is a minimum spanning forest
    (fewer than N-1 edges).
    """
    sorted_edges = sorted(
        graph.edge_list, key=lambda e: (e[2], min(e[0], e[1]), max(e[0], e[1]))
    )
    uf = UnionFind(graph.num_vertices)
    mst_edges = []
    total_weight = 0

    for u, v, w in sorted_edges:
        if uf.union(u, v):  # different sets -> no cycle -> accept
            mst_edges.append((u, v, w))
            total_weight += w
            if len(mst_edges) == graph.num_vertices - 1:
                break

    return mst_edges, total_weight


# ---------------------------------------------------------------------------
# Display
# ---------------------------------------------------------------------------
def print_mst_result(
    method_name: str,
    mst_edges: list[tuple[int, int, float]],
    total_weight: float,
    num_vertices: int,
    start: int | None = None,
) -> None:
    """Display MST edges and total weight."""
    print(f"\n--- Method: {method_name} ---")
    if start is not None:
        print(f"Start vertex: {start}")

    if mst_edges:
        print("MST Edges:")
        for u, v, w in mst_edges:
            print(f"  ({u}, {v}) weight={w}")
    else:
        print("MST Edges: None")

    print(f"Total Weight: {total_weight}")

    expected = num_vertices - 1
    if len(mst_edges) < expected:
        print(
            f"Warning: graph is not connected ({len(mst_edges)} edges, "
            f"a spanning tree needs {expected}). "
            "Result covers only the reachable part / is a spanning forest."
        )


def run_prim(graph: Graph, start: int) -> None:
    """Execute Prim from start and print results."""
    edges, total = prim(graph, start)
    print_mst_result("Prim", edges, total, graph.num_vertices, start=start)


def run_kruskal(graph: Graph) -> None:
    """Execute Kruskal and print results."""
    edges, total = kruskal(graph)
    print_mst_result("Kruskal", edges, total, graph.num_vertices)
from collections import deque
from graph import Graph


def dfs(graph: Graph, start: int) -> tuple[list[int], list[tuple[int, int]]]:
    """Run iterative Depth-First Search from start; return (visit_order, tree_edges)."""
    visited = set()
    visit_order = []
    tree_edges = []
    stack = [(start, None)]

    while stack:
        u, parent = stack.pop()
        if u in visited:
            continue

        visited.add(u)
        visit_order.append(u)
        if parent is not None:
            tree_edges.append((parent, u))

        # Push neighbors in reverse ID order so lower-ID vertices are popped first.
        neighbors = sorted(graph.adj_list[u], key=lambda item: item[0], reverse=True)
        for v, _ in neighbors:
            if v not in visited:
                stack.append((v, u))

    return visit_order, tree_edges


def bfs(graph: Graph, start: int) -> tuple[list[int], list[tuple[int, int]]]:
    """Run Breadth-First Search from start; return (visit_order, tree_edges)."""
    visited = {start}
    visit_order = []
    tree_edges = []
    queue = deque([start])

    while queue:
        u = queue.popleft()
        visit_order.append(u)

        neighbors = sorted(graph.adj_list[u], key=lambda item: item[0])
        for v, _ in neighbors:
            if v not in visited:
                visited.add(v)
                tree_edges.append((u, v))
                queue.append(v)

    return visit_order, tree_edges


def print_traversal_result(
    method_name: str,
    visit_order: list[int],
    tree_edges: list[tuple[int, int]],
    total_vertices: int,
) -> None:
    """Display traversal visit order and search tree edges."""
    order_str = " -> ".join(map(str, visit_order))
    edges_str = ", ".join(f"({u}, {v})" for u, v in tree_edges) if tree_edges else "None"

    print(f"\n--- Method: {method_name} ---")
    print(f"Visit Order ({len(visit_order)}/{total_vertices} vertices): {order_str}")
    print(f"Search Tree Edges ({len(tree_edges)} edges): {edges_str}")


def run_dfs_bfs(graph: Graph, start: int, mode: str = "dfs_bfs") -> None:
    """Execute DFS and/or BFS from start and print results."""
    if mode in ("dfs", "dfs_bfs"):
        dfs_order, dfs_edges = dfs(graph, start)
        print_traversal_result("DFS (Depth-First Search)", dfs_order, dfs_edges, graph.num_vertices)

    if mode in ("bfs", "dfs_bfs"):
        bfs_order, bfs_edges = bfs(graph, start)
        print_traversal_result("BFS (Breadth-First Search)", bfs_order, bfs_edges, graph.num_vertices)

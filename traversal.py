from collections import deque
from graph import Graph


def dfs(graph: Graph, start: int) -> tuple[list[int], list[tuple[int, int]]]:
    """
    Depth-First Search (DFS) แบบใช้ Stack
    คืนค่า (ลำดับการเยี่ยมชม, รายการเส้นเชื่อมของต้นไม้จากการค้นหา)
    """
    visited = set()
    visit_order = []
    tree_edges = []

    # เก็บ (จุดยอดปัจจุบัน, จุดยอดก่อนหน้า) ใน Stack
    stack = [(start, None)]

    while stack:
        u, parent = stack.pop()
        if u in visited:
            continue

        visited.add(u)
        visit_order.append(u)
        if parent is not None:
            tree_edges.append((parent, u))

        # เรียงเพื่อนบ้านจากเลขมากไปน้อยก่อนใส่ Stack
        # เพื่อเวลา pop ออกมา จุดที่เลขน้อยกว่าจะได้ถูกเดินก่อน
        neighbors = sorted(graph.adj_list[u], key=lambda item: item[0], reverse=True)
        for v, _ in neighbors:
            if v not in visited:
                stack.append((v, u))

    return visit_order, tree_edges


def bfs(graph: Graph, start: int) -> tuple[list[int], list[tuple[int, int]]]:
    """
    Breadth-First Search (BFS) แบบใช้ Queue
    คืนค่า (ลำดับการเยี่ยมชม, รายการเส้นเชื่อมของต้นไม้จากการค้นหา)
    """
    visited = {start}
    visit_order = []
    tree_edges = []
    queue = deque([start])

    while queue:
        u = queue.popleft()
        visit_order.append(u)

        # เรียงเพื่อนบ้านจากเลขน้อยไปมากเพื่อให้ลำดับคงที่และอ่านง่าย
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
    """แสดงผลลัพธ์การท่องกราฟ (ส่วนแสดงผลแยกจากส่วนคำนวณ)"""
    order_str = " -> ".join(map(str, visit_order))
    edges_str = ", ".join(f"({u}, {v})" for u, v in tree_edges) if tree_edges else "ไม่มี"

    print(f"\n--- วิธี: {method_name} ---")
    print(f"ลำดับการเยี่ยมชม ({len(visit_order)}/{total_vertices} จุดยอด): {order_str}")
    print(f"เส้นเชื่อมของต้นไม้จากการค้นหา ({len(tree_edges)} เส้น): {edges_str}")


def run_dfs_bfs(graph: Graph, start: int, mode: str = "dfs_bfs") -> None:
    """รัน DFS และ/หรือ BFS แล้วแสดงผลตามโหมดที่เลือก"""
    if mode in ("dfs", "dfs_bfs"):
        dfs_order, dfs_edges = dfs(graph, start)
        print_traversal_result("DFS (Depth-First Search)", dfs_order, dfs_edges, graph.num_vertices)

    if mode in ("bfs", "dfs_bfs"):
        bfs_order, bfs_edges = bfs(graph, start)
        print_traversal_result("BFS (Breadth-First Search)", bfs_order, bfs_edges, graph.num_vertices)

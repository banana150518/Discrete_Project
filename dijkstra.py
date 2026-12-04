import heapq
from graph import Graph


def dijkstra(graph: Graph, src: int, dest: int) -> tuple[float, list[int]]:
    """คืนระยะทางสั้นที่สุดและเส้นทางจาก src ไป dest"""

    if src not in graph.adj_list or dest not in graph.adj_list:
        raise ValueError("Source หรือ destination ไม่มีอยู่ในกราฟ")

    # Dijkstra ใช้กับกราฟที่มีน้ำหนักขอบไม่ติดลบ
    for neighbors in graph.adj_list.values():
        for _, weight in neighbors:
            if weight < 0:
                raise ValueError("Dijkstra ใช้ไม่ได้กับ edge ที่มีน้ำหนักติดลบ")

    distances = {vertex: float("inf") for vertex in graph.adj_list}
    previous = {vertex: None for vertex in graph.adj_list}

    distances[src] = 0
    queue = [(0, src)]

    while queue:
        current_distance, current_vertex = heapq.heappop(queue)

        # ข้ามระยะทางเก่าที่ไม่ใช่ค่าที่ดีที่สุดแล้ว
        if current_distance > distances[current_vertex]:
            continue

        if current_vertex == dest:
            break

        for neighbor, weight in graph.adj_list[current_vertex]:
            new_distance = current_distance + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_vertex
                heapq.heappush(queue, (new_distance, neighbor))

    if distances[dest] == float("inf"):
        return float("inf"), []

    # ย้อนสร้างเส้นทางจาก destination กลับไป source
    path = []
    vertex = dest

    while vertex is not None:
        path.append(vertex)
        vertex = previous[vertex]

    path.reverse()
    return distances[dest], path

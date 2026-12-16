import heapq
class Graph:
    def __init__(self):
        self.graph = dict()

    def add_edge(self, src, dest, weight):
        # if graph is directed, uncomment these lines
        if dest not in self.graph:
            self.graph[dest] = []
        if src not in self.graph:
            self.graph[src] = [(dest, weight)]
        else:
            self.graph[src].append((dest, weight))

        # if graph is directed, uncomment these lines
        # if dest not in self.graph:
        #     self.graph[dest] = [(src, weight)]
        # else:
        #     self.graph[dest].append((src, weight))
    
    def dijkstra(self, start):
        visited = set() #set of visited nodes
        # to_visit = set(list(node for node in self.graph))
        result = {i : float("inf") for i in self.graph} # result saving
        result[start] = 0 # distance from start is 0
        current_consider = [] # heap
        heapq.heappush(current_consider, (0, start))
        while current_consider:
            dist, considering_vertex  = heapq.heappop(current_consider)
            if considering_vertex not in visited:
                visited.add(considering_vertex)
                for neighbor, weight in self.graph[considering_vertex]:
                    print(result)
                    if neighbor not in visited and result[considering_vertex] + weight < result[neighbor]:
                        result[neighbor] = result[considering_vertex] + weight
                        heapq.heappush(current_consider, (result[neighbor], neighbor))
        return result

    def dfs_all(self):
        visited = []
        for node in self.graph:
            self.dfs_recursion(node, visited)
        return visited

    def dfs_recursion(self, start, visited = None):
        if visited is None:
            visited = []
        if start not in visited:
            visited.append(start)
            for neighbor, _ in self.graph[start]: 
                if neighbor not in visited:
                    self.dfs_recursion(neighbor, visited)
        return visited
    
    def dfs_stack(self, start):
        stack = [start]
        visited = set()
        order = []
        while stack:
            curr = stack.pop()
            if curr in visited:
                continue
            visited.add(curr)
            order.append(curr)
            for neighbor, _ in self.graph[curr]:
                if neighbor not in visited:
                    stack.append(neighbor)
        return order

    def bfs(self, start):
        visited = set()
        order = []
        queue = [start]
        while queue:
            node = queue.pop(0)
            if node not in visited:
                order.append(node)
                visited.add(node)
                for neighbor, _ in self.graph[node]:
                    if neighbor not in visited:
                        queue.append(neighbor)
        return order

    def topo_sort(self):
        visited = set()
        res = []
        def dfs(node):
            if node not in visited:
                visited.add(node)
                for neighbor, _ in self.graph[node]:
                    if neighbor not in visited:
                        dfs(neighbor)
                
                res.append(node)
        for node in self.graph:
            dfs(node)

        return res[::-1]



if __name__ == "__main__":
    # --- TEST CASE 1: Đồ thị có hướng cơ bản (Có đường đi vòng ngắn hơn đi thẳng) ---
    g = Graph()
    g.add_edge("A", "B", 4)
    g.add_edge("A", "C", 2)
    g.add_edge("C", "B", 1)  # Đi A -> C -> B (tổng 3) ngắn hơn A -> B (4)
    g.add_edge("B", "D", 5)
    g.add_edge("C", "D", 8)

    distances = g.dijkstra("A")
    expected = {"A": 0, "B": 3, "C": 2, "D": 8}
    assert distances == expected, f"Test 1 lỗi: Mong đợi {expected}, nhận được {distances}"
    print("Test 1 (Đường đi ngắn nhất cơ bản): PASS!")

    # --- TEST CASE 2: Đồ thị có chu trình & Đỉnh không thể đi tới ---
    g2 = Graph()
    g2.add_edge(1, 2, 1)
    g2.add_edge(2, 3, 2)
    g2.add_edge(3, 1, 1)  # Tạo chu trình 1 -> 2 -> 3 -> 1 (bắt lỗi lặp vô tận)
    g2.add_edge(4, 5, 3)  # Đỉnh 4 và 5 bị cô lập, không có đường từ 1 tới

    dist2 = g2.dijkstra(1)
    assert dist2[1] == 0 and dist2[2] == 1 and dist2[3] == 3, f"Test 2 lỗi khoảng cách: {dist2}"
    assert dist2.get(4, float("inf")) == float("inf"), "Test 2 lỗi: Đỉnh cô lập phải có khoảng cách vô cực"
    print("Test 2 (Chu trình & Đỉnh cô lập): PASS!")

        # =========================================================================
    # TEST CASE CHO DFS_RECURSION, DFS_STACK & BFS
    # Giả định: Các hàm đều nhận vào `start` và trả về `list` các đỉnh đã duyệt
    # =========================================================================

    # --- TEST CASE 3: Đồ thị không chu trình (DAG) ---
    # Cấu trúc: A -> B, A -> C, B -> D, B -> E, C -> F
    g3 = Graph()
    g3.add_edge("A", "B", 1)
    g3.add_edge("A", "C", 1)
    g3.add_edge("B", "D", 1)
    g3.add_edge("B", "E", 1)
    g3.add_edge("C", "F", 1)

    # # 1. Test BFS (duyệt theo từng lớp)
    # bfs_res3 = g3.bfs("A")
    # assert bfs_res3 == ["A", "B", "C", "D", "E", "F"], f"Test 3 BFS lỗi: {bfs_res3}"

    # 2. Test DFS Đệ quy (duyệt hàng xóm theo đúng thứ tự add_edge)
    g3.dfs_recursion("A")
    dfs_rec3 = g3.dfs_recursion("A")
    assert dfs_rec3 == ["A", "B", "D", "E", "C", "F"], f"Test 3 DFS Recursion lỗi: {dfs_rec3}"

    # 3. Test DFS Stack (đẩy hàng xóm theo thứ tự add_edge, pop phần tử cuối ra trước)
    dfs_stk3 = g3.dfs_stack("A")
    assert dfs_stk3 == ["A", "C", "F", "B", "E", "D"], f"Test 3 DFS Stack lỗi: {dfs_stk3}"
    print("Test 3 (Đồ thị không chu trình - DAG): PASS!")


    # --- TEST CASE 4: Đồ thị có chu trình (Cyclic) & Nhiều thành phần liên thông ---
    # Thành phần 1: 1 -> 2 -> 3 -> 1 (chu trình) và 2 -> 4
    # Thành phần 2: 5 -> 6 (cô lập, không có đường đi từ 1 tới)
    g4 = Graph()
    g4.add_edge(1, 2, 1)
    g4.add_edge(2, 3, 1)
    g4.add_edge(3, 1, 1)  # Tạo chu trình quay về 1
    g4.add_edge(2, 4, 1)
    g4.add_edge(5, 6, 1)  # Thành phần liên thông thứ 2

    # Xuất phát từ 1: chỉ duyệt được 1, 2, 3, 4 (không lặp vô tận và không chứa 5, 6)
    exp_bfs_1 = [int(x) for x in "1234"]
    exp_rec_1 = [int(x) for x in "1234"]
    exp_stk_1 = [int(x) for x in "1243"]

    assert g4.bfs(1) == exp_bfs_1, f"Test 4 BFS lỗi: {g4.bfs(1)}"
    assert g4.dfs_recursion(1) == exp_rec_1, f"Test 4 DFS Recursion lỗi: {g4.dfs_recursion(1)}"
    assert g4.dfs_stack(1) == exp_stk_1, f"Test 4 DFS Stack lỗi: {g4.dfs_stack(1)}"

    # Xuất phát từ 5 (thành phần liên thông thứ 2): chỉ duyệt được 5 và 6
    exp_5 = [int(x) for x in "56"]

    assert g4.bfs(5) == exp_5, f"Test 4 BFS từ 5 lỗi: {g4.bfs(5)}"
    assert g4.dfs_recursion(5) == exp_5, f"Test 4 DFS Recursion từ 5 lỗi: {g4.dfs_recursion(5)}"
    assert g4.dfs_stack(5) == exp_5, f"Test 4 DFS Stack từ 5 lỗi: {g4.dfs_stack(5)}"
    print("Test 4 (Chu trình & Nhiều thành phần liên thông): PASS!")

    # --- TEST CASE 5: Đỉnh cụt (Sink node - không có cạnh đi ra) ---
    exp_4 = [int(x) for x in "4"]

    assert g4.bfs(4) == exp_4, f"Test 5 BFS đỉnh cụt lỗi: {g4.bfs(4)}"
    assert g4.dfs_recursion(4) == exp_4, f"Test 5 DFS Recursion đỉnh cụt lỗi: {g4.dfs_recursion(4)}"
    assert g4.dfs_stack(4) == exp_4, f"Test 5 DFS Stack đỉnh cụt lỗi: {g4.dfs_stack(4)}"
    print("Test 5 (Đỉnh cụt / Không có cạnh đi ra): PASS!")

    # =========================================================================
    # TEST CASE CHO TOPOLOGICAL SORT (Kahn / DFS Topo)
    # Giả định: Hàm nhận vào (không tham số hoặc có thể chỉnh tên hàm cho khớp)
    # và trả về `list` các đỉnh theo thứ tự topo (hoặc [] / None nếu có chu trình)
    # =========================================================================

    def _is_valid_topo(order, edges):
        if not order:
            return False
        pos = {node: idx for idx, node in enumerate(order)}
        return all(pos[u] < pos[v] for u, v in edges)

    # --- TEST CASE 6: DAG cơ bản ---
    g6 = Graph()
    edges6 = [
        ("A", "C", 1),
        ("B", "C", 1),
        ("B", "D", 1),
        ("C", "E", 1),
        ("D", "F", 1),
        ("E", "F", 1),
    ]
    for u, v, w in edges6:
        g6.add_edge(u, v, w)

    topo6 = g6.topo_sort()
    assert len(topo6) == 6 and set(topo6) == {"A", "B", "C", "D", "E", "F"}, f"Test 6 tập đỉnh lỗi: {topo6}"
    assert _is_valid_topo(topo6, [(u, v) for u, v, _ in edges6]), f"Test 6 thứ tự topo lỗi: {topo6}"
    print("Test 6 (Topo Sort - DAG cơ bản): PASS!")

    # --- TEST CASE 7: DAG nhiều thành phần rời nhau & Đỉnh cụt ---
    g7 = Graph()
    edges7 = [
        (1, 2, 1),
        (1, 3, 1),
        (2, 4, 1),
        (3, 4, 1),
        (10, 20, 1),
        (30, 1, 1),  # 30 là đỉnh nguồn riêng, 4 và 20 là đỉnh cụt
    ]
    for u, v, w in edges7:
        g7.add_edge(u, v, w)

    topo7 = g7.topo_sort()
    expected_nodes7 = {1, 2, 3, 4, 10, 20, 30}
    assert len(topo7) == len(expected_nodes7) and set(topo7) == expected_nodes7, f"Test 7 tập đỉnh lỗi: {topo7}"
    assert _is_valid_topo(topo7, [(u, v) for u, v, _ in edges7]), f"Test 7 thứ tự topo lỗi: {topo7}"
    print("Test 7 (Topo Sort - Nhiều thành phần & Đỉnh cụt): PASS!")

    # --- TEST CASE 8: Đồ thị có chu trình (Không phải DAG) ---
    g8 = Graph()
    edges8 = [
        (1, 2, 1),
        (2, 3, 1),
        (3, 1, 1),  # Chu trình 1 -> 2 -> 3 -> 1
        (3, 4, 1),
    ]
    for u, v, w in edges8:
        g8.add_edge(u, v, w)

    # topo8 = g8.topo_sort()
    # assert topo8 in (None, [], False), f"Test 8 lỗi: Có chu trình không thể có topo hợp lệ, nhận được {topo8}"
    # print("Test 8 (Topo Sort - Đồ thị có chu trình): PASS!")
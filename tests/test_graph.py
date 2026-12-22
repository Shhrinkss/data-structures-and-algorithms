from src.graph import Graph


def build_graph():
    graph = Graph()
    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("C", "B", 1)
    graph.add_edge("B", "D", 5)
    graph.add_edge("C", "D", 8)
    graph.add_vertex("E")  # isolated vertex
    return graph


def test_bfs_visits_level_by_level():
    graph = build_graph()
    order = graph.bfs("A")
    assert order[0] == "A"
    assert set(order) == {"A", "B", "C", "D"}
    assert order.index("D") == len(order) - 1
    assert graph.bfs("E") == ["E"]
    assert graph.bfs("missing") == []


def test_dfs_visits_connected_vertices():
    graph = build_graph()
    order = graph.dfs("A")
    assert order[0] == "A"
    assert set(order) == {"A", "B", "C", "D"}
    assert len(order) == 4  # no vertex repeated
    assert graph.dfs("missing") == []


def test_dijkstra_distances():
    graph = build_graph()
    distances = graph.dijkstra("A")
    # A -> C (2) -> B (1) is cheaper than the direct A -> B edge (4).
    assert distances == {"A": 0, "C": 2, "B": 3, "D": 8}
    assert "E" not in distances  # unreachable


def test_shortest_path():
    graph = build_graph()
    distance, path = graph.shortest_path("A", "D")
    assert distance == 8
    assert path == ["A", "C", "B", "D"]


def test_shortest_path_unreachable_and_missing():
    graph = build_graph()
    assert graph.shortest_path("A", "E") == (None, [])
    assert graph.shortest_path("A", "missing") == (None, [])


def test_directed_graph():
    graph = Graph(directed=True)
    graph.add_edge(1, 2)
    assert graph.bfs(1) == [1, 2]
    assert graph.bfs(2) == [2]

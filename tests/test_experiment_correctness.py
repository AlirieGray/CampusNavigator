from graph import Graph, Edge
from math import inf
import pytest

# Build a fresh graph with definite two-way edges
def make_graph(n, edges):
    vertices = {str(i): [] for i in range(n)}
    vertex_names = [str(i) for i in range(n)]
    matrix = [[inf] * n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = 0
    for a, b, w in edges:
        for u, v in ((a, b), (b, a)):
            vertices[str(u)].append(Edge(str(u), str(v), w, w))
            matrix[u][v] = w
    return Graph(vertices, [r[:] for r in matrix], matrix,
                 {str(i): i for i in range(n)}, vertex_names)

# Enumerate every simple path on a small graph
def brute_force(g, start, end):
    def visit(u, seen, cost):
        if u == end:
            return cost
        best = inf
        for edge in g.vertices[u]:
            if edge.end not in seen:
                best = min(best, visit(edge.end, seen | {edge.end},
                                       cost + edge.weight_no_traffic))
        return best
    return visit(start, {start}, 0)

@pytest.mark.parametrize('name', ['dijkstra', 'dijkstra_array', 'floyd_warshall'])
@pytest.mark.parametrize('start,end,expected', [('0','3',6), ('3','0',6),
                                               ('0','0',0), ('0','4',inf)])
def test_small_graph(name, start, end, expected):
    g = make_graph(5, [(0,1,4),(0,2,2),(1,2,1),(1,3,3),(2,3,5)])
    assert brute_force(g, start, end) == expected
    result, path = getattr(g, name)(start, end, undirected=False)
    if name == 'floyd_warshall':
        actual = result[int(start)][int(end)]
        path = [str(v) for v in path]
    else:
        actual = result[end]
    assert actual == expected
    if expected == inf:
        assert not path, 'Unreachable destination should have no path'
    else:
        assert path[0] == start and path[-1] == end
        cost = sum(min(e.weight_no_traffic for e in g.vertices[u] if e.end == v)
                   for u, v in zip(path, path[1:]))
        assert cost == expected
    
    


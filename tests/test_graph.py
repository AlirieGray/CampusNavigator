import pytest
from utilities import ingest_data
from graph import Graph

def test_data_ingestion():
    v, traffic_matrix, no_traffic_matrix = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    g = Graph(v, traffic_matrix, no_traffic_matrix)
    assert len(g.vertices.keys()) == 5
    assert len(g.vertices['A']) == 2
    for edge in g.vertices['A']:
        assert edge.start == 'A'
        
    assert len(g.adjacency_matrix_traffic) == 5
    assert len(g.adjacency_matrix_traffic[0]) == 5
    assert len(g.adjacency_matrix_no_traffic) == 5
    assert len(g.adjacency_matrix_no_traffic[0]) == 5
        
def test_dijkstra():
    v, _, _ = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    g = Graph(v, _, _)
    
    distances, path = g.dijkstra('A', 'E')
    assert distances['B'] == 3
    assert distances['C'] == 2
    assert distances['D'] == 5
    assert distances['E'] == 6
    assert path[0] == 'A'
    assert path[1] == 'C'
    assert path[2] == 'B'
    assert path[3] == 'E'
    
def test_dijkstra_benchmark(benchmark):
    v, _, _ = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    g = Graph(v, _, _)

    benchmark(g.dijkstra, 'A')
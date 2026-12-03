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
    
    paths = g.dijkstra('A', 'E')
    assert paths['B'] == 3
    assert paths['C'] == 2
    assert paths['D'] == 5
    assert paths['E'] == 6
    
def test_dijkstra_benchmark(benchmark):
    v, _, _ = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    g = Graph(v, _, _)

    benchmark(g.dijkstra, 'A')
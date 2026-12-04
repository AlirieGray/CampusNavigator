import pytest
from utilities import ingest_data
from graph import Graph

@pytest.fixture
def small_dataset_graph():
    v, traffic_matrix, no_traffic_matrix = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    return Graph(v, traffic_matrix, no_traffic_matrix)

def test_data_ingestion(small_dataset_graph):
    assert len(small_dataset_graph.vertices.keys()) == 5
    assert len(small_dataset_graph.vertices['A']) == 2
    for edge in small_dataset_graph.vertices['A']:
        assert edge.start == 'A'
        
    assert len(small_dataset_graph.adjacency_matrix_traffic) == 5
    assert len(small_dataset_graph.adjacency_matrix_traffic[0]) == 5
    assert len(small_dataset_graph.adjacency_matrix_no_traffic) == 5
    assert len(small_dataset_graph.adjacency_matrix_no_traffic[0]) == 5
        
def test_dijkstra(small_dataset_graph):
    distances, path = small_dataset_graph.dijkstra('A', 'E')
    assert distances['B'] == 3
    assert distances['C'] == 2
    assert distances['D'] == 5
    assert distances['E'] == 6
    assert path[0] == 'A'
    assert path[1] == 'C'
    assert path[2] == 'B'
    assert path[3] == 'E'
    
    
def test_floyd_warshall(small_dataset_graph):
    small_dataset_graph.floyd_warshall('A')
    
def test_dijkstra_benchmark(benchmark, small_dataset_graph):
    v, _, _ = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    g = Graph(v, _, _)

    benchmark(small_dataset_graph.dijkstra, 'A', 'E')
import pytest
from utilities import ingest_data
from graph import Graph

def test_data_ingestion():
    v, e = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    g = Graph(v, e)
    assert len(g.vertices) == 7
    assert len(g.edges) == 15
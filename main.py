import csv
from utilities import ingest_data
from graph import Graph

def main():
    v, m_traffic, m_no_traffic, vertex_indices = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    g = Graph(v, m_traffic, m_no_traffic, vertex_indices)
    
    #distances, path = g.dijkstra('A', 'E')
    #print(distances)
    #print(path)
    g.print_adjacency_matrix(g.get_adjacency_matrix())
    fw_matrix, path = g.floyd_warshall('A', 'E')
    g.print_adjacency_matrix(fw_matrix)
    print(path)
if __name__ == "__main__":
    main()
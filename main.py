import csv
from utilities import ingest_data
from graph import Graph
import dijkstra

def main():
    v, m_traffic, m_no_traffic = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    g = Graph(v, m_traffic, m_no_traffic)
    # paths = g.dijkstra('A')
    # print(paths)
    # g.floyd_warshall('A')

    g.print_adjacency_matrix()
    g.print_adjacency_matrix(True)
    g.print_adjacency_matrix(True, True)

if __name__ == "__main__":
    main()
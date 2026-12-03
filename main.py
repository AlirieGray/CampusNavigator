import csv
from utilities import ingest_data
from graph import Graph
import dijkstra

def main():
    v, m_traffic, m_no_traffic = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    g = Graph(v, m_traffic, m_no_traffic)
    
    distances, path = g.dijkstra('A', 'E')
    print(distances)
    print(path)
    #path = g.floyd_warshall('A')
    #print(path)

if __name__ == "__main__":
    main()
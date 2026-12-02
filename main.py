import csv
from utilities import ingest_data
from graph import Graph
import dijkstra

def main():
    v = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    g = Graph(v)
    paths = g.dijkstra('A')
    print(paths)

if __name__ == "__main__":
    main()
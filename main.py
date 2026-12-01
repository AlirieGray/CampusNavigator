import csv
from utilities import ingest_data
from graph import Graph
import dijkstra

def main():
    v, e = ingest_data('test_data/vertices.csv', 'test_data/edges.csv')
    g = Graph(v, e)

if __name__ == "__main__":
    main()
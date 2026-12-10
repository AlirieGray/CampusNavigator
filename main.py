import csv
from utilities import ingest_data
from graph import Graph
import argparse

def main():
    v, m_traffic, m_no_traffic, vertex_indices, vertex_names = ingest_data('test_data/csun_vertices.csv', 'test_data/csun_edges.csv')
    g = Graph(v, m_traffic, m_no_traffic, vertex_indices, vertex_names)
    vertex_names = g.vertices.keys()

    parser = argparse.ArgumentParser()
    parser.add_argument('--traffic', dest='traffic', action='store_true')
    parser.add_argument('--dijkstra-array', dest='dijkstra_array', action='store_true')
    parser.add_argument('--dijkstra-heap', dest='dijkstra_heap', action='store_true')
    parser.add_argument('--floyd-warshall', dest='floyd_warshall', action='store_true')
    parser.add_argument('--start', dest='start')
    parser.add_argument('--end', dest='end')

    args = parser.parse_args()
    traffic = args.traffic
    dijkstra_array = args.dijkstra_array
    dijkstra_heap = args.dijkstra_heap
    floyd_warshall = args.floyd_warshall
    start = args.start
    end = args.end

    if start == None or end == None or start not in vertex_names or end not in vertex_names:
        print("Error: must specify a valid start and end vertex")
        return

    if not floyd_warshall and not dijkstra_array and not dijkstra_heap:
        print("Error: must specify a valid graph algorithm: --dijkstra_heap, --dijkstra_array, --floyd_warshall")
        return

    if traffic == None:
        traffic = False

    if dijkstra_array:
        distances, paths = g.dijkstra_array(start, end, True, traffic)
        print(distances)
        print(paths)

    if dijkstra_heap:
        distances, paths = g.dijkstra(start, end, True, traffic)
        print(distances)
        print(paths)

    if floyd_warshall:
        distances, paths = g.floyd_warshall(start, end, True, traffic)
        print(distances)
        print(paths)

    

if __name__ == "__main__":
    main()
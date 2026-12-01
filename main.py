import csv
import graph
import dijkstra

def ingest_data():
    vertices = []
    vertex_names = []
    edges = []

    vertices_path = 'test_data/vertices.csv'
    f = open(vertices_path, mode="r", encoding="utf-8")
    for line in f:
        row_data = line.split(',')
        vertex_names.append(row_data[0].rstrip('\n'))
        v = graph.Vertex(row_data[0])
        vertices.append(v)
    
    edges_path = 'test_data/edges.csv'
    f = open(edges_path, mode="r", encoding="utf-8")
    next(f)
    for line in f:
        row_data = line.split(',')
        start = row_data[0]
        end = row_data[1]
        if start not in vertex_names or end not in vertex_names:
            print("ERROR: edge " + start + " -> " + end + " contains vertices not found in dataset")
            
        e = graph.Edge(start, end, row_data[2], row_data[3])
        edges.append(e)
        
    return vertices, edges

def main():
    v, e = ingest_data()
    g = graph.Graph(v, e)

if __name__ == "__main__":
    main()
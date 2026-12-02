import graph

def ingest_data(vertices_path, edges_path):
    vertices = {}

    f = open(vertices_path, mode="r", encoding="utf-8")
    for line in f:
        row_data = line.split(',')
        vertices[row_data[0].rstrip('\n')] = []

    f = open(edges_path, mode="r", encoding="utf-8")
    next(f)
    for line in f:
        row_data = line.split(',')
        start = row_data[0]
        end = row_data[1]
        if start not in vertices.keys() or end not in vertices.keys():
            raise ValueError("ERROR: edge " + start + " -> " + end + " contains vertices not found in dataset")

        e = graph.Edge(start, end, int(row_data[2]), int(row_data[3]))
        vertices[start].append(e)

    return vertices
import graph

def ingest_data(vertices_path, edges_path):
    vertices = []
    vertex_names = []
    edges = []

    f = open(vertices_path, mode="r", encoding="utf-8")
    for line in f:
        row_data = line.split(',')
        vertex_names.append(row_data[0].rstrip('\n'))
        v = graph.Vertex(row_data[0])
        vertices.append(v)

    f = open(edges_path, mode="r", encoding="utf-8")
    next(f)
    for line in f:
        row_data = line.split(',')
        start = row_data[0]
        end = row_data[1]
        if start not in vertex_names or end not in vertex_names:
            raise ValueError("ERROR: edge " + start + " -> " + end + " contains vertices not found in dataset")

        e = graph.Edge(start, end, row_data[2], row_data[3])
        edges.append(e)

    return vertices, edges
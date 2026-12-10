import graph

def ingest_data(vertices_path, edges_path):
    vertices = {}
    vertices_indices = {}
    vertex_names = []

    f = open(vertices_path, mode="r", encoding="utf-8")
    for i, line in enumerate(f):
        row_data = line.split(',')[0].rstrip('\n')
        vertices[row_data] = []
        vertex_names.append(row_data)
        vertices_indices[row_data] = i

    n = len(vertices.keys())
    graph_matrix_traffic = [[float('inf') for _ in range(n)] for _ in range(n)]
    graph_matrix_no_traffic = [[float('inf') for _ in range(n)] for _ in range(n)]
    for i in range(n):
        graph_matrix_traffic[i][i] = 0
        graph_matrix_no_traffic[i][i] = 0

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
        
        start_vertex_index = vertices_indices[start]
        end_vertex_index = vertices_indices[end]
        
        graph_matrix_traffic[start_vertex_index][end_vertex_index] = e.weight_traffic
        graph_matrix_no_traffic[start_vertex_index][end_vertex_index] = e.weight_no_traffic

    return vertices, graph_matrix_traffic, graph_matrix_no_traffic, vertices_indices, vertex_names
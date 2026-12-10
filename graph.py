import heapq
        
class Edge:
    def __init__(self, start, end, weight_no_traffic, weight_traffic):
        self.start = start
        self.end = end
        self.weight_no_traffic = weight_no_traffic
        self.weight_traffic = weight_traffic

class Graph:
    def __init__(self, vertices_dict, adjacency_matrix_traffic, adjacency_matrix_no_traffic, vertex_indices, vertex_names):
        self.vertices = vertices_dict # dictionary of vertex key to array of outgoing weighted edges
        self.undirected_vertices_dict = self.get_undirected_vertices_dict()
        self.adjacency_matrix_traffic = adjacency_matrix_traffic
        self.adjacency_matrix_no_traffic = adjacency_matrix_no_traffic
        self.vertex_indices = vertex_indices
        self.vertex_names = vertex_names
        
    # we are assuming that all directed edges A->B have a corresponding edge B->A with the same weight
    def get_undirected_vertices_dict(self):
        undirected_edges = {}
        
        for v in self.vertices.keys():
            undirected_edges[v] = []
            for e in self.vertices[v]:
                undirected_edges[v].append(e)
                if not self.reverse_edge_exists(v, e):
                    reverse_e = Edge(e.end, e.start, e.weight_no_traffic, e.weight_traffic)
                    undirected_edges[v].append(reverse_e)
        return undirected_edges
    
    def get_undirected_adjacency_matrix(self, traffic=False):
        matrix = self.adjacency_matrix_no_traffic
        if traffic:
            matrix = self.adjacency_matrix_traffic
        for i, row in enumerate(matrix):
            for j in range(len(row)):
                matrix[j][i] = matrix[i][j]
                
        return matrix
                
    def reverse_edge_exists(self, vertex, edge):
        for e in self.vertices[vertex]:
            if edge.start == e.end and e.end == edge.start:
                return True
        return False
    
    def get_adjacency_matrix(self, undirected=True, traffic=False):
        matrix = self.get_undirected_adjacency_matrix(False)
        if traffic and undirected:
            matrix = self.get_undirected_adjacency_matrix(True)
        elif traffic and not undirected:
            matrix = self.adjacency_matrix_traffic
        elif not traffic and not undirected:
            matrix = self.adjacency_matrix_no_traffic
        
        return matrix
    
    def print_adjacency_matrix(self, matrix):
        for row in matrix:
            print(row) 
        print()
    
    def dijkstra(self, start_v, end_v, undirected=True, traffic=False):
        vertices = {}
        if undirected:
            vertices = self.undirected_vertices_dict.copy()
        else:
            vertices = self.vertices.copy()
        
        n = len(vertices.keys())
        # initialize empty predecessors dict and initialize all distances to infinity, start vertex to 0
        distances = {}
        predecessors = {}
        for v in self.vertices:
            distances[v] = float('inf')
            predecessors[v] = None
        distances[start_v] = 0
        
        priority_q = [(0, start_v)]
        while priority_q:
            distance, u = heapq.heappop(priority_q)

            for edge in vertices[u]:
                v = edge.end
                
                weight = edge.weight_no_traffic
                if traffic:
                    weight = edge.weight_traffic

                if distances[v] > distances[u] + weight:
                    distances[v] = distances[u] + weight
                    predecessors[v] = u
                    heapq.heappush(priority_q, (weight, v))

        path = []
        if distances[end_v] != float('inf'):
            curr = end_v
            while curr is not None:
                path.append(curr)
                curr = predecessors[curr]
            path.reverse()
        
        return distances, path

    def dijkstra_array(self, start_v, end_v, undirected=True, traffic=False):
        vertices = {}
        if undirected:
            vertices = self.undirected_vertices_dict.copy()
        else:
            vertices = self.vertices.copy()
        
        # initialize empty predecessors dict and initialize all distances to infinity, start vertex to 0
        distances = {}
        predecessors = {}
        for v in self.vertices:
            distances[v] = float('inf')
            predecessors[v] = None
        distances[start_v] = 0
        
        # array of vertices that have not been visited yet (replaces the heap)
        unvisited = list(vertices.keys())
        while unvisited:
            # scan the array to find the unvisited vertex with the smallest distance
            u = unvisited[0]
            for vertex in unvisited:
                if distances[vertex] < distances[u]:
                    u = vertex

            # everything left is unreachable
            if distances[u] == float('inf'):
                break
            unvisited.remove(u)

            for edge in vertices[u]:
                v = edge.end
                
                weight = edge.weight_no_traffic
                if traffic:
                    weight = edge.weight_traffic

                if distances[v] > distances[u] + weight:
                    distances[v] = distances[u] + weight
                    predecessors[v] = u

        path = []
        if distances[end_v] != float('inf'):
            curr = end_v
            while curr is not None:
                path.append(curr)
                curr = predecessors[curr]
            path.reverse()
        
        return distances, path
    
    def floyd_warshall(self, start_v, end_v, undirected=True, traffic=False):
        graph_matrix = self.get_adjacency_matrix(undirected, traffic)
        n = len(graph_matrix)
        predecessors = [[None] * n for _ in range(n)]

        for i in range(n):
            for j in range(n):
                if graph_matrix[i][j] != float('inf'):
                    predecessors[i][j] = j
        
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if graph_matrix[i][k] + graph_matrix[k][j] < graph_matrix[i][j]:
                        graph_matrix[i][j] = graph_matrix[i][k] + graph_matrix[k][j]
                        predecessors[i][j] = predecessors[i][k]

        # walk the path from source vertex to target
        path = []
        u = self.vertex_indices[start_v]
        v = self.vertex_indices[end_v]

        if predecessors[u][v] is not None:
            path = [self.vertex_names[u]]
            while u != v:
                u = predecessors[u][v]
                path.append(self.vertex_names[u])
                        
        return graph_matrix, path
                

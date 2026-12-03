import heapq
        
class Edge:
    def __init__(self, start, end, weight_no_traffic, weight_traffic):
        self.start = start
        self.end = end
        self.weight_no_traffic = weight_no_traffic
        self.weight_traffic = weight_traffic

class Graph:
    def __init__(self, vertices_dict, adjacency_matrix_traffic, adjacency_matrix_no_traffic):
        self.vertices = vertices_dict # dictionary of vertex key to array of outgoing weighted edges
        self.undirected_vertices_dict = self.get_undirected_vertices_dict()
        self.adjacency_matrix_traffic = adjacency_matrix_traffic
        self.adjacency_matrix_no_traffic = adjacency_matrix_no_traffic
        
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
    
    def print_adjacency_matrix(self, traffic=False, undirected=False):
        matrix_to_print = self.get_undirected_adjacency_matrix(False)
        if traffic and undirected:
            matrix_to_print = self.get_undirected_adjacency_matrix(True)
        elif traffic and not undirected:
            matrix_to_print = self.adjacency_matrix_traffic
        elif not traffic and not undirected:
          matrix_to_print = self.adjacency_matrix_no_traffic
        
        for row in matrix_to_print:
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
                    print(predecessors)
                    heapq.heappush(priority_q, (weight, v))

        path = []
        curr = end_v
        while curr is not None:
            path.append(curr)
            curr = predecessors[curr]
        path.reverse()
        
        return distances, path
    
    def floyd_warshall(self, start_v, undirected=True):
        vertices = {}
        if undirected:
            vertices = self.undirected_vertices_dict.copy()
        else:
            vertices = self.vertices.copy()
        
        # Initialize the solution matrix the same as the input graph matrix as a first step.
        keys_array = self.vertices.keys()
        n = len(self.vertices.keys())
        graph_matrix = [[0 for _ in range(n)] for _ in range(n)]
        # print(graph_matrix)
        for i, v in enumerate(keys_array):
            edges = vertices[v]
            for e in edges:
                print(str(i) + e.start + e.end + " " + str(e.weight_no_traffic))
            
        # Then update the solution matrix by considering all vertices as an intermediate vertex.
        # The idea is to pick all vertices one by one and update all shortest paths which include the picked vertex as an intermediate vertex in the shortest path.
        # When we pick vertex number k as an intermediate vertex, we already have considered vertices {0, 1, 2, .. k-1} as intermediate vertices.
        # For every pair (i, j) of the source and destination vertices respectively, there are two possible cases.
            # k is not an intermediate vertex in the shortest path from i to j. We keep the value of dist[i][j] as it is.
            # k is an intermediate vertex in the shortest path from i to j. We update the value of dist[i][j] as dist[i][k] + dist[k][j], if dist[i][j] > dist[i][k] + dist[k][j]
        pass
                
        
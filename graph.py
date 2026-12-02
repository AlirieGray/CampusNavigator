import heapq
        
class Edge:
    def __init__(self, start, end, weight_no_traffic, weight_traffic):
        self.start = start
        self.end = end
        self.weight_no_traffic = weight_no_traffic
        self.weight_traffic = weight_traffic

class Graph:
    def __init__(self, vertices_dict):
        self.vertices = vertices_dict # dictionary of vertex key to array of outgoing weighted edges
        self.undirected_edges = self.get_undirected_edges()
        
    def get_undirected_edges(self):
        undirected_edges = {}
        
        for v in self.vertices.keys():
            undirected_edges[v] = []
            for e in self.vertices[v]:
                undirected_edges[v].append(e)
                if not self.reverse_edge_exists(v, e):
                    reverse_e = Edge(e.end, e.start, e.weight_no_traffic, e.weight_traffic)
                    undirected_edges[v].append(reverse_e)
        return undirected_edges
                
    def reverse_edge_exists(self, vertex, edge):
        for e in self.vertices[vertex]:
            if edge.start == e.end and e.end == edge.start:
                return True
        return False
    
    def get_shortest_path(self, start_v, end_v, algorithm):
        pass
    
    def dijkstra(self, start_v, undirected=True, traffic=False):
        vertices = {}
        if undirected:
            vertices = self.undirected_edges.copy()
        else:
            vertices = self.vertices.copy()
        
        # initialize all distances to infinity, start node to 0
        distances = {}
        for v in self.vertices:
            distances[v] = float('inf')
        distances[start_v] = 0
        
        priority_q = [(0, start_v)]
        while priority_q:
            # extract the min distance vertex from pq. let this vertex be u
            distance, u = heapq.heappop(priority_q)

            # loop through the adjacent vertices of u
            # and do the following for every vertex v
            for edge in vertices[u]:
                v = edge.end
                
                weight = edge.weight_no_traffic
                if traffic:
                    weight = edge.weight_traffic

                if distances[v] > distances[u] + weight:
                    distances[v] = distances[u] + weight
                    heapq.heappush(priority_q, (weight, v))
                    
        return distances
    
    def relax_edges(self, vertex):
        pass
        
                
        
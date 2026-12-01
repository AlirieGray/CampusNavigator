class Vertex:
    def __init__(self, value):
        self.value = value
        
class Edge:
    def __init__(self, start, end, weight_no_traffic, weight_traffic):
        self.start = start
        self.end = end
        self.weight_no_traffic = weight_no_traffic
        self.weight_traffic = weight_traffic

class Graph:
    def __init__(self, vertices, edges):
        self.vertices = vertices
        self.edges = edges
        
    def get_undirected_vertices(self):
        for e in self.edges:
            if not self.reverse_edge_exists(e):
                reverse_e = Edge(e.end, e.start, e.weight_no_traffic, e.weight_traffic)
                self.vertices.append(reverse_e)            
                
    def reverse_edge_exists(self, edge):
        for e in self.edges:
            if edge.start == e.end and e.end == edge.start:
                return True
        return False
            
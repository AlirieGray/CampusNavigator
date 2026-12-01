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
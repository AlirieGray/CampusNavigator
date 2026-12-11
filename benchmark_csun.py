import argparse
import csv
from pathlib import Path
from statistics import median
from time import perf_counter
from utilities import ingest_data
from graph import Graph, Edge

# Locate the project folder so files can be found reliably
ROOT = Path(__file__).resolve().parent

# Load the campus dataset and prepare a two-way graph
def load_graph():
    v, mt, mn, indices, vertex_names = ingest_data(
        ROOT / 'test_data/csun_vertices.csv',
        ROOT / 'test_data/csun_edges.csv')
    # Reverse edges avoid relying on automatic reversal
    for start in list(v):
        for e in list(v[start]):
            reverse_exists = False
            for reverse in v[e.end]:
                if reverse.end == start:
                    reverse_exists = True
                    break
            if not reverse_exists:
                v[e.end].append(Edge(e.end, start, e.weight_no_traffic, e.weight_traffic))
            # Update both distance matrices with reverse connections
            i, j = indices[start], indices[e.end]
            mn[j][i] = e.weight_no_traffic
            mt[j][i] = e.weight_traffic
    return Graph(v, mt, mn, indices, vertex_names)

# Calculate reference distances using repeated edge relaxation
def reference(g, start, traffic):
    # Start with unknown distances except for the source
    distances = {}
    for vertex in g.vertices:
        distances[vertex] = float('inf')
    distances[start] = 0
    # Relax edges up to V - 1 times
    for _ in range(len(distances) - 1):
        for edges in g.vertices.values():
            for e in edges:
                w = e.weight_no_traffic
                if traffic:
                    w = e.weight_traffic
                distances[e.end] = min(distances[e.end], distances[e.start] + w)
    return distances

# Run the benchmark for selected campus routes
def run(traffic_option='all'):
    routes = [('jacaranda', 'library'),('police_services', 'student_union'),
              ('childrens_center', 'soraya'),('nordhoff', 'student_recreation_center')]
    rows = []
    for start, end in routes:
        # Test both normal and crowded traffic conditions
        for traffic in (False, True):
            if traffic_option == 'normal' and traffic:
                continue
            if traffic_option == 'crowded' and not traffic:
                continue
            
            expected = reference(load_graph(), start, traffic)[end]
            for name in ('dijkstra', 'floyd_warshall', 'dijkstra_array'):
                # Skip algorithms that are not available yet
                if not hasattr(Graph, name):
                    rows.append([start, end, traffic, name, expected, '', '', 'missing' ])
                    continue
                times = []
                status = 'pass'
                actual = ''
                # Repeat each test 20 times with a fresh graph
                for _ in range(20):
                    g = load_graph()
                    # Start timing after graph setup
                    t = perf_counter()
                    try:
                        result, path = getattr(g, name)(start, end, undirected=False, traffic=traffic)
                        # Convert elapsed seconds to milliseconds
                        times.append((perf_counter() - t) * 1000)
                        # Floyd-Warshall returns matrix; other methods use distances
                        if name == 'floyd_warshall':
                            actual = result[g.vertex_indices[start]][g.vertex_indices[end]]
                        else:
                            actual = result[end]
                        # Check the returned cost against the reference cost
                        if actual != expected:
                            status = 'fail'
                    # Record errors instead of stopping the entire benchmark.
                    except Exception as error:
                        status = type(error).__name__
                        break
                # Store the result and median execution time
                rows.append([start, end, traffic, name, expected, actual,
                             round(median(times), 6) if times else '', status])
    # Write all experiment results to a CSV file
    with (ROOT / 'benchmark_results.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['start','end','traffic','algorithm','expected','actual','median_ms','status'])
        writer.writerows(rows)
    print('Saved benchmark_results.csv')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--traffic',
                        choices =['all', 'normal', 'crowded'],
                        default='all')
    args = parser.parse_args()
    run(args.traffic)

                        


                


       
                
    
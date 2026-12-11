import argparse
import csv
import random
from pathlib import Path
from statistics import median
from time import perf_counter
from graph import Graph, Edge
from math import inf

ROOT = Path(__file__).resolve().parent

# Generate reproducible connected, two-way graphs
def make_graph(n, dense):
    rng = random.Random(482 + n)
    pairs = {(i, i+1) for i in range(n-1)}
    target = n*(n-1)//4 if dense else min(2*n, n*(n-1)//2)
    while len(pairs) < target:
        a, b = sorted(rng.sample(range(n), 2))
        pairs.add((a,b))
    vertices = {str(i): [] for i in range(n)}
    matrix = [[inf]*n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = 0
    for a,b in sorted(pairs):
        w = rng.randint(1,20)
        for u,v in ((a,b),(b,a)):
            vertices[str(u)].append(Edge(str(u),str(v),w,w))
            matrix[u][v] = w
    return Graph(vertices, [r[:] for r in matrix], matrix,
                 {str(i):i for i in range(n)},
                 [str(i) for i in range(n)]), len(pairs)

# Independent repeated-relaxation reference for all distances
def reference(g):
    d = dict.fromkeys(g.vertices, inf)
    d['0'] = 0
    for _ in range(len(d)-1):
        changed = False
        for u in g.vertices:
            for e in g.vertices[u]:
                cost = d[u] + e.weight_no_traffic
                if cost < d[e.end]:
                    d[e.end] = cost
                    changed = True
        if not changed:
            break
    return d

# Benchmark only existing team methods. never substitute missing methods
def run(density='all'):
    rows = []
    for n in (10,40,100,250):
        for dense in (False,True):
            if density == 'sparse' and dense:
                continue
            if density == 'dense' and not dense:
                continue
            g, edges = make_graph(n,dense)
            expected = reference(g)
            for name in ('dijkstra', 'dijkstra_array'):
                times = []
                status = 'missing'
                if hasattr(Graph,name):
                    status = 'pass'
                    for _ in range(10):
                        g,_ = make_graph(n,dense)
                        try:
                            t = perf_counter()
                            result,_ = getattr(g,name)('0',str(n-1),undirected=False)
                            times.append((perf_counter()-t)*1000)
                            if result != expected:
                                status = 'fail'
                        except Exception as error:
                            status = type(error).__name__
                            break
                rows.append([n,edges,'dense' if dense else 'sparse',name,
                             len(times),round(median(times),6) if times else '',status])
    with (ROOT/'scaling_results.csv').open('w',newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['vertices','edges','density','algorithm','runs','median_ms','status'])
        writer.writerows(rows)
    print('Saved scaling_results.csv')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--density',
                        choices=['all', 'sparse', 'dense'],
                        default='all')
    args = parser.parse_args()
    run(args.density)










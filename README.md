# Campus Navigator

## Running Experiments

Run the following commands from the Campus Navigator project directory.

### Campus Benchmark

- All traffic conditions: `python benchmark_csun.py`
- Normal traffic: `python benchmark_csun.py --traffic normal`
- Crowded traffic: `python benchmark_csun.py --traffic crowded`

### Scaling Experiments
- All graph densities: `python benchmark_scaling.py`
- Sparse graphs: `python benchmark_scaling.py --density sparse`
- Dense graphs: `python benchmark_scaling.py --density dense`

### Correctness Testing

Run all automated tests:

`python -m pytest -v`

### Generating graphs
- Campus benchmark graphs: `python plot_results.py`
- Scaling experiment graphs: `python plot_scaling.py`

### Output Files

- `benchmark_results.csv`
- `scaling_results.csv`
- `runtime_comparison.png`
- `traffic_comparison.png`
- `scaling_sparse.png`
- `scaling_dense.png`

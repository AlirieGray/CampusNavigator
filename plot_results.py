import csv
import matplotlib.pyplot as plt

# Read the benchmark results
with open("benchmark_results.csv", "r") as file:
    results = list(csv.DictReader(file))

routes = []
normal = []
crowded = []

# Collect travel costs from Dijkstra
for row in results:
    if row["algorithm"] == "dijkstra" and row["status"] == "pass":
        if row["traffic"] == "False":
            routes.append(row["start"] + "\n to " + row["end"])
            normal.append(float(row["actual"]))
        else:
            crowded.append(float(row["actual"]))

# Set the position of each bar
x = []
y = []

for i in range(len(routes)):
    x.append(i - 0.2)
    y.append(i + 0.2)

# Create the traffic comparison graph
plt.figure(figsize=(10, 5))
plt.bar(x, normal, width=0.4, label="Normal")
plt.bar(y, crowded, width=0.4, label="Crowded")

plt.xticks(range(len(routes)), routes, fontsize=8)
plt.ylabel("Estimated travel time (minutes)")
plt.title("Campus Traffic Comparison")
plt.legend()
plt.tight_layout()
plt.savefig("traffic_comparison.png", dpi=180)
plt.close()

algorithms = []
average_times = []

# Find the algorithms that passed under normal traffic
for row in results:
    if row["status"] == "pass" and row["traffic"] == "False":
        name = row["algorithm"]

        if name not in algorithms:
            algorithms.append(name)

# Calculate the average runtime for each algorithm
for name in algorithms:
    total = 0
    count = 0

    for row in results:
        if row["algorithm"] == name:
            if row["status"] =="pass" and row["traffic"] == "False":
                total += float(row["median_ms"])
                count += 1

    average_times.append(total / count)

# Create the runtime comparison graph
plt.figure(figsize = (8, 5))
plt.bar(algorithms, average_times)

plt.ylabel("Execution time (ms)")
plt.title("Algorithm Runtime Comparison (Normal Traffic)")
plt.tight_layout()
plt.savefig("runtime_comparison.png", dpi=180)
plt.close()

print("Saved both charts")
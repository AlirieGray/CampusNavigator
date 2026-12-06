import csv
from pathlib import Path
from edge_weights import calculate_edge_weights

# Locate the dataset folder
folder = Path(__file__).resolve().parent / "test_data"

# Read the walking distances
with open(folder / "csun_distances.csv", "r") as file:
    distances = list(csv.DictReader(file))

# Generate a new weighted edge dataset
with open(folder / "csun_edges_calculated.csv", "w",
          newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "start", "end",
        "weight (no traffic)", "weight (traffic)"
    ])

    for row in distances:

        distance = float(row["distance_meters"])
        congestion = float(row["congestion"])

        normal, crowded = calculate_edge_weights(
            distance, congestion
        )

        writer.writerow([
            row["start"], row["end"],
            normal, crowded
        ])

print("Calculated edge weights saved.")
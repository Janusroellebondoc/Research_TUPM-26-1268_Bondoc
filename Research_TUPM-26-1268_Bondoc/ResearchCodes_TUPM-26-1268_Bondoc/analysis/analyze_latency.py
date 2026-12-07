import csv
import statistics
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
dataset_file = project_folder / "dataset" / "inference_latency.csv"

print("Starting latency analysis...")

latencies = []
model_counts = {}

with open(dataset_file, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            latency = float(row["latency_ms"])
            model = row["model_name"]

            if latency > 0:
                latencies.append(latency)
                model_counts[model] = model_counts.get(model, 0) + 1

        except (ValueError, KeyError):
            continue

if not latencies:
    raise ValueError("No valid latency measurements found.")

average_latency = statistics.mean(latencies)
median_latency = statistics.median(latencies)
maximum_latency = max(latencies)

# Define a spike as latency above the 95th percentile.
sorted_latencies = sorted(latencies)
p95_index = int(0.95 * (len(sorted_latencies) - 1))
p95_latency = sorted_latencies[p95_index]
print("Minimum latency (ms):", min(latencies))
print("Number of values below median:", sum(x < median_latency for x in latencies))
print("Number of values above median:", sum(x > median_latency for x in latencies))
print("Number of values equal to median:", sum(x == median_latency for x in latencies))

spikes = [value for value in latencies if value > p95_latency]

print("\nLATENCY ANALYSIS RESULTS")
print("------------------------")
print("Total records:", len(latencies))
print("Average latency (ms):", round(average_latency, 2))
print("Median latency (ms):", round(median_latency, 2))
print("Minimum latency (ms):", min(latencies))
print("Maximum latency (ms):", round(maximum_latency, 2))
print("95th percentile (ms):", round(p95_latency, 2))
print("Latency spikes:", len(spikes))

print("\nRECORDS PER MODEL")
for model, count in sorted(model_counts.items()):
    print(model, ":", count)

print("\nAnalysis complete!")
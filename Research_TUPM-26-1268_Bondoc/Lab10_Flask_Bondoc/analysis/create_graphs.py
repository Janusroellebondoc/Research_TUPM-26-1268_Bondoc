import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
dataset_file = project_folder / "dataset" / "inference_latency.csv"
graphs_folder = project_folder / "static" / "graphs"

graphs_folder.mkdir(parents=True, exist_ok=True)

print("Loading dataset...")

df = pd.read_csv(dataset_file)

# Graph 1: Average latency by model
average_latency = df.groupby("model_name")["latency_ms"].mean()

plt.figure(figsize=(9, 5))
average_latency.plot(kind="bar")

plt.title("Average Response Latency by Model")
plt.xlabel("Model")
plt.ylabel("Average Latency (milliseconds)")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(graphs_folder / "average_latency_by_model.png")
plt.close()

print("Graph 1 created successfully!")
print("Saved in:", graphs_folder)
# Graph 2: Latency Distribution

plt.figure(figsize=(9, 5))

plt.hist(df["latency_ms"], bins=50)

plt.title("Distribution of Response Latency")
plt.xlabel("Latency (milliseconds)")
plt.ylabel("Number of Requests")

plt.tight_layout()
plt.savefig(graphs_folder / "latency_distribution.png")
plt.close()

print("Graph 2 created successfully!")
# Graph 3: Latency Spikes Over Time

df_sorted = df.sort_values("timestamp")

# Select only the records above the 95th percentile
spike_threshold = df["latency_ms"].quantile(0.95)
spikes = df_sorted[df_sorted["latency_ms"] > spike_threshold]

plt.figure(figsize=(10, 5))

plt.scatter(
    spikes["timestamp"],
    spikes["latency_ms"],
    s=5
)

plt.axhline(
    spike_threshold,
    linestyle="--",
    label="95th Percentile Threshold"
)

plt.title("Inference Latency Spikes Over Time")
plt.xlabel("Dataset Timestamp")
plt.ylabel("Latency (milliseconds)")
plt.legend()

plt.tight_layout()
plt.savefig(graphs_folder / "latency_spikes_over_time.png")
plt.close()

print("Graph 3 created successfully!")
print("All three graphs are complete!")
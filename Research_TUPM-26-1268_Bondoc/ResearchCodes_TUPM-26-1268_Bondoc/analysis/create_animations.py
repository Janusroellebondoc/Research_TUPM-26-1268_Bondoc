import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
dataset_file = project_folder / "dataset" / "inference_latency.csv"
animation_folder = project_folder / "static" / "graphs"

animation_folder.mkdir(parents=True, exist_ok=True)

print("Loading dataset...")

df = pd.read_csv(dataset_file)

# Use a sample of 100 records for smooth animation
sample = df.sample(n=100, random_state=42).reset_index(drop=True)

# Animation 1: Latency measurements
fig, ax = plt.subplots(figsize=(9, 5))

def update(frame):
    ax.clear()

    current = sample.iloc[:frame + 1]

    ax.plot(
        range(len(current)),
        current["latency_ms"],
        marker="o"
    )

    ax.set_title("AI Model Inference Latency Animation")
    ax.set_xlabel("Request Number")
    ax.set_ylabel("Latency (milliseconds)")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, max(sample["latency_ms"]) * 1.1)

animation = FuncAnimation(
    fig,
    update,
    frames=len(sample),
    interval=100,
    repeat=True
)

animation.save(
    animation_folder / "latency_animation.gif",
    writer=PillowWriter(fps=10)
)

plt.close(fig)

print("Animation 1 created successfully!")
# Animation 2: Comparing model latency

fig2, ax2 = plt.subplots(figsize=(9, 5))

models = sorted(df["model_name"].dropna().unique())

def update_comparison(frame):
    ax2.clear()

    current = df.iloc[:(frame + 1) * 1000]
    current = current[current["model_name"].isin(models)]

    averages = current.groupby("model_name")["latency_ms"].mean()

    ax2.bar(averages.index, averages.values)

    ax2.set_title("AI Model Latency Comparison Animation")
    ax2.set_xlabel("AI Model")
    ax2.set_ylabel("Average Latency (milliseconds)")

comparison_animation = FuncAnimation(
    fig2,
    update_comparison,
    frames=50,
    interval=200,
    repeat=True
)

comparison_animation.save(
    animation_folder / "model_comparison_animation.gif",
    writer=PillowWriter(fps=5)
)

plt.close(fig2)

print("Animation 2 created successfully!")
print("Both animations are complete!")
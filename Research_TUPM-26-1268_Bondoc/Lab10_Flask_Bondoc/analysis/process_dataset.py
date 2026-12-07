import csv
import math
from pathlib import Path

# Locate project and dataset files
project_folder = Path(__file__).resolve().parent.parent

source_file = (
    project_folder / "dataset" / "BurstGPT_without_fails_3.csv"
)

output_file = (
    project_folder / "dataset" / "inference_latency.csv"
)

print("Starting BurstGPT data processing...")

if not source_file.exists():
    raise FileNotFoundError(
        f"Original dataset not found: {source_file}"
    )

required_columns = [
    "Timestamp",
    "Elapsed time",
    "Model",
    "Request tokens",
    "Log Type"
]

processed = 0
skipped = 0

with open(
    source_file, "r", encoding="utf-8-sig", newline=""
) as source:

    reader = csv.DictReader(source)

    if not reader.fieldnames:
        raise ValueError("The source CSV has no column headers.")

    missing = [
        column for column in required_columns
        if column not in reader.fieldnames
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    with open(
        output_file, "w", encoding="utf-8", newline=""
    ) as output:

        columns = [
            "request_id",
            "timestamp",
            "model_name",
            "workload_group",
            "input_size",
            "latency_ms"
        ]

        writer = csv.DictWriter(
            output, fieldnames=columns
        )

        writer.writeheader()

        for row in reader:
            try:
                timestamp = float(row["Timestamp"])
                elapsed = float(row["Elapsed time"])
                input_size = int(row["Request tokens"])

                if not all(math.isfinite(value) for value in
                           [timestamp, elapsed]):
                    raise ValueError("Invalid numeric value")

                if elapsed <= 0 or input_size < 0:
                    raise ValueError("Invalid measurement")

                if not row["Model"] or not row["Log Type"]:
                    raise ValueError("Missing category")

                processed += 1

                writer.writerow({
                    "request_id": f"BGPT-{processed:08d}",
                    "timestamp": timestamp,
                    "model_name": row["Model"],
                    "workload_group": row["Log Type"],
                    "input_size": input_size,
                    "latency_ms": round(elapsed * 1000, 3)
                })

            except (ValueError, TypeError, KeyError):
                skipped += 1

print("\nProcessing complete!")
print("Valid records:", processed)
print("Skipped records:", skipped)
print("Output file:", output_file)
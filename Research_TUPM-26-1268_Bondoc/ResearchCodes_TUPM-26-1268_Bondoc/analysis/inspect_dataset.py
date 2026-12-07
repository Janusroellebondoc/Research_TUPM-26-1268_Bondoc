import csv
from pathlib import Path

# Locate the original BurstGPT dataset
project_folder = Path(__file__).resolve().parent.parent
dataset_file = project_folder / "dataset" / "BurstGPT_without_fails_3.csv"

print("Checking BurstGPT dataset...")

if not dataset_file.exists():
    print("ERROR: Dataset file not found!")
else:
    with open(dataset_file, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        print("\nCOLUMN NAMES:")
        print(reader.fieldnames)

        print("\nFIRST 3 RECORDS:")
        for i, row in enumerate(reader):
            print(row)
            if i == 2:
                break

    print("\nDataset inspection complete!")
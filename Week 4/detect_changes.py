import hashlib
import csv
from pathlib import Path

folder = Path("test_files")
baseline = {}

with open("file_hashes.csv", "r") as csv_file:

    reader = csv.DictReader(csv_file)

    for row in reader:
        baseline[row["Filename"]] = row["SHA256"]

for filename, original_hash in baseline.items():

    file = folder / filename

    if not file.exists():
        print("ALERT: Deleted file:", filename)
        continue

    current_hash = hashlib.sha256(
        file.read_bytes()
    ).hexdigest()

    if current_hash != original_hash:
        print("ALERT: Modified file:", filename)
    else:
        print("Unchanged:", filename)

for file in folder.iterdir():

    if file.is_file() and file.name not in baseline:
        print("ALERT: New file:", file.name)

print("Integrity check completed.")

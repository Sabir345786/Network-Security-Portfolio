import hashlib
import csv
from pathlib import Path
from datetime import datetime

folder = Path("test_files")
folder.mkdir(exist_ok=True)

for i in range(1, 4):
    file = folder / f"file{i}.txt"

    if not file.exists():
        file.write_text(f"Original content of file {i}")

with open("file_hashes.csv", "w", newline="") as csv_file:

    writer = csv.writer(csv_file)
    writer.writerow(["Filename", "SHA256", "Timestamp"])

    for file in sorted(folder.iterdir()):

        if file.is_file():

            file_hash = hashlib.sha256(
                file.read_bytes()
            ).hexdigest()

            timestamp = datetime.now().isoformat()

            writer.writerow([
                file.name,
                file_hash,
                timestamp
            ])

            print("File:", file.name)
            print("SHA-256:", file_hash)
            print("Timestamp:", timestamp)
            print()

print("File hashes saved to file_hashes.csv")

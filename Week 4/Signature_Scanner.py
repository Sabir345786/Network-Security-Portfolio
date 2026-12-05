import re
from pathlib import Path

SIGNATURES = [
    r"eval\(",
    r"base64\.b64decode",
    r"socket\.connect",
    r"exec\(",
    r"import os"
]

folder = Path("signature_samples")
folder.mkdir(exist_ok=True)

(folder / "normal.txt").write_text(
    "This is a normal text file."
)

(folder / "suspicious.txt").write_text(
    "Example suspicious pattern: eval("
)

for file in sorted(folder.iterdir()):

    if not file.is_file():
        continue

    content = file.read_text(errors="ignore")
    detected = []

    for signature in SIGNATURES:

        if re.search(signature, content):
            detected.append(signature)

    if detected:

        print("WARNING:", file.name)

        for pattern in detected:
            print("Suspicious pattern:", pattern)

    else:
        print("No signatures detected:", file.name)

print("Scan completed.")

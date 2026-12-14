
from pathlib import Path
import regex

FILE = Path(
    "data/processed/modern/tamilwiki_clean.txt"
)

total_lines = 0
total_characters = 0
total_words = 0

tamil_characters = 0
all_letters = 0

with open(FILE, encoding="utf-8") as f:

    for line in f:
        line = line.strip()

        if not line:
            continue

        total_lines += 1
        total_characters += len(line)
        total_words += len(line.split())

        tamil_characters += len(
            regex.findall(r"\p{Script=Tamil}", line)
        )

        all_letters += len(
            regex.findall(r"\p{L}", line)
        )


size_mb = FILE.stat().st_size / (1024 * 1024)

print("CORPUS REPORT")
print("--------------------------")

print("File size MB:", round(size_mb, 2))
print("Total lines:", total_lines)
print("Total characters:", total_characters)
print("Total words:", total_words)

if all_letters:
    ratio = tamil_characters / all_letters
    print("Tamil letter ratio:", round(ratio, 4))

print("\nSAMPLE TEXT")
print("--------------------------")

with open(FILE, encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i >= 10:
            break
        print(line.strip())

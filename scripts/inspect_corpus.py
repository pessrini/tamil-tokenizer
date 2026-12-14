
from pathlib import Path
import regex

FILE = Path(
    "data/raw/modern/indiccorp_v2_tamil_sample.txt"
)

total_lines = 0
total_characters = 0
total_words = 0

tamil_letters = 0
all_letters = 0
tamil_graphemes = 0

with open(FILE, encoding="utf-8") as f:
    for line in f:
        line = line.strip()

        if not line:
            continue

        total_lines += 1
        total_characters += len(line)
        total_words += len(line.split())

        tamil_letters += len(
            regex.findall(
                r"\p{Script=Tamil}\p{L}",
                line
            )
        )

        all_letters += len(
            regex.findall(r"\p{L}", line)
        )

        tamil_graphemes += len(
            regex.findall(
                r"\p{Script=Tamil}\X",
                line
            )
        )

size_mb = FILE.stat().st_size / (1024 * 1024)

print("\nCORPUS REPORT")
print("--------------------------")
print("File size MB:", round(size_mb, 2))
print("Total lines:", total_lines)
print("Total characters:", total_characters)
print("Total words:", total_words)
print("Tamil letters:", tamil_letters)
print("All letters:", all_letters)
print("Tamil graphemes:", tamil_graphemes)

if all_letters:
    ratio = tamil_letters / all_letters
    print("Tamil letter ratio:", round(ratio, 4))

print("\nSAMPLE TEXT")
print("--------------------------")

with open(FILE, encoding="utf-8") as f:
    for i, line in enumerate(f):
        if i >= 10:
            break
        print(line.strip())

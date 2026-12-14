
from collections import Counter, defaultdict
from pathlib import Path
import unicodedata

FILE = Path(
    "data/raw/modern/tamilwiki_extracted.txt"
)

counts = Counter()
examples = defaultdict(list)

with open(FILE, encoding="utf-8") as f:
    for line in f:
        for char in line:
            if char.isspace():
                continue

            category = unicodedata.category(char)
            counts[category] += 1

            if char not in examples[category]:
                if len(examples[category]) < 10:
                    examples[category].append(char)

print("UNICODE CHARACTER PROFILE")
print("------------------------------")

for category, count in counts.most_common():
    sample = " ".join(examples[category])

    print(f"\nCategory: {category}")
    print(f"Count: {count}")
    print(f"Examples: {sample}")

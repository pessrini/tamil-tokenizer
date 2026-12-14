
from pathlib import Path
import regex

FILE = Path(
    "data/processed/modern/combined_tamil_clean.txt"
)

total_digits = 0
english_letters = 0
punctuation = 0
total_characters = 0

with open(FILE, encoding="utf-8") as f:
    for line in f:
        total_characters += len(line)

        total_digits += len(
            regex.findall(r"\p{N}", line)
        )

        english_letters += len(
            regex.findall(r"\p{Script=Latin}\p{L}", line)
        )

        punctuation += len(
            regex.findall(r"\p{P}", line)
        )

print("TEXT QUALITY REPORT")
print("--------------------------")
print("Total characters:", total_characters)
print("Numbers:", total_digits)
print("Latin letters:", english_letters)
print("Punctuation marks:", punctuation)

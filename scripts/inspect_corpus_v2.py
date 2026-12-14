
from pathlib import Path
import unicodedata
import regex


# --------------------------------------------------
# 1. CONFIGURATION
# --------------------------------------------------

FILE = Path(
    "data/processed/modern/combined_tamil_clean.txt"
)

SAMPLE_COUNT = 5


# --------------------------------------------------
# 2. INITIALIZE COUNTERS
# --------------------------------------------------

total_lines = 0
empty_lines = 0
total_characters = 0
total_words = 0

tamil_letters = 0
all_letters = 0
tamil_graphemes = 0

nfc_lines = 0
non_nfc_lines = 0

short_lines = 0
long_lines = 0

samples = []


# --------------------------------------------------
# 3. INSPECT FILE
# --------------------------------------------------

if not FILE.exists():
    raise FileNotFoundError(f"File not found: {FILE}")

with open(FILE, "r", encoding="utf-8") as f:

    for line in f:

        total_lines += 1

        text = line.rstrip("\r\n")

        if not text.strip():
            empty_lines += 1
            continue

        total_characters += len(text)

        words = text.split()
        total_words += len(words)

        # Count Tamil letters
        tamil_letters += len(
            regex.findall(r"\p{Script=Tamil}\p{L}", text)
        )

        # Count all Unicode letters
        all_letters += len(
            regex.findall(r"\p{L}", text)
        )

        # Count Tamil grapheme clusters
        tamil_graphemes += len(
            regex.findall(r"\p{Script=Tamil}\X", text)
        )

        # Check NFC normalization
        if unicodedata.is_normalized("NFC", text):
            nfc_lines += 1
        else:
            non_nfc_lines += 1

        # Line length checks
        if len(text.strip()) < 20:
            short_lines += 1

        if len(text.strip()) > 2000:
            long_lines += 1

        # Save sample passages
        if len(samples) < SAMPLE_COUNT:
            samples.append(text[:500])


# --------------------------------------------------
# 4. CALCULATE RATIOS
# --------------------------------------------------

tamil_ratio = (
    tamil_letters / all_letters
    if all_letters else 0
)

file_size_mb = FILE.stat().st_size / (1024 * 1024)


# --------------------------------------------------
# 5. PRINT REPORT
# --------------------------------------------------

print("\nCORPUS INSPECTION REPORT V2")
print("=" * 40)

print("File:", FILE)
print("File size MB:", round(file_size_mb, 2))

print("\nBASIC STATISTICS")
print("-" * 40)

print("Total lines:", total_lines)
print("Empty lines:", empty_lines)
print("Total characters:", total_characters)
print("Total words:", total_words)

print("\nTAMIL LANGUAGE STATISTICS")
print("-" * 40)

print("Tamil letters:", tamil_letters)
print("All letters:", all_letters)
print("Tamil graphemes:", tamil_graphemes)
print("Tamil letter ratio:", round(tamil_ratio, 4))

print("\nTEXT QUALITY")
print("-" * 40)

print("NFC lines:", nfc_lines)
print("Non-NFC lines:", non_nfc_lines)
print("Lines shorter than 20 characters:", short_lines)
print("Lines longer than 2000 characters:", long_lines)

print("\nSAMPLE TEXT")
print("-" * 40)

for index, sample in enumerate(samples, start=1):
    print(f"\nSample {index}:")
    print(sample)

print("\nINSPECTION COMPLETE")

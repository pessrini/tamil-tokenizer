
from pathlib import Path
import unicodedata

FILE = Path(
    "data/processed/modern/tamilwiki_clean.txt"
)

total_lines = 0
nfc_lines = 0
non_nfc_lines = 0

with open(FILE, encoding="utf-8") as f:
    for line in f:
        total_lines += 1

        if unicodedata.is_normalized("NFC", line):
            nfc_lines += 1
        else:
            non_nfc_lines += 1

print("UNICODE NORMALIZATION REPORT")
print("------------------------------")
print("Total lines:", total_lines)
print("NFC lines:", nfc_lines)
print("Non-NFC lines:", non_nfc_lines)

if non_nfc_lines == 0:
    print("Result: Corpus is NFC normalized.")
else:
    print("Result: Normalization is required.")

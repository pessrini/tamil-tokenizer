
from pathlib import Path
import unicodedata
import regex
import html


# --------------------------------------------------
# 1. FILE PATHS
# --------------------------------------------------

SOURCES = [
    Path("data/raw/modern/tamilwiki_extracted.txt"),
    Path("data/raw/modern/indiccorp_v2_tamil_sample.txt"),
]

OUTPUT_DIR = Path("data/processed/modern")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "combined_tamil_clean.txt"


# --------------------------------------------------
# 2. TEXT CLEANING
# --------------------------------------------------

def clean_text(text):
    """
    Clean one text passage while preserving
    Tamil, English, numbers and punctuation.
    """

    # Decode HTML entities such as &amp;
    text = html.unescape(text)

    # Normalize Unicode into NFC form
    text = unicodedata.normalize("NFC", text)

    # Replace unusual whitespace with normal spaces
    text = regex.sub(r"\s+", " ", text)

    # Remove spaces at the beginning and end
    text = text.strip()

    return text


# --------------------------------------------------
# 3. BASIC TAMIL CONTENT CHECK
# --------------------------------------------------

def is_tamil_text(text):
    """
    Check whether a passage contains enough
    Tamil letters to be useful for this corpus.
    """

    all_letters = regex.findall(r"\p{L}", text)

    tamil_letters = regex.findall(
        r"\p{Script=Tamil}\p{L}",
        text
    )

    if len(all_letters) == 0:
        return False

    tamil_ratio = len(tamil_letters) / len(all_letters)

    return tamil_ratio >= 0.30


# --------------------------------------------------
# 4. PROCESS BOTH SOURCES
# --------------------------------------------------

def prepare_corpus():

    seen = set()

    total_lines = 0
    saved_lines = 0
    duplicate_lines = 0
    filtered_lines = 0

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as output:

        for source in SOURCES:

            print("\nProcessing:", source)

            if not source.exists():
                print("WARNING: File not found:", source)
                continue

            with open(
                source,
                "r",
                encoding="utf-8"
            ) as input_file:

                for line in input_file:

                    total_lines += 1

                    text = clean_text(line)

                    # Skip empty text
                    if not text:
                        filtered_lines += 1
                        continue

                    # Skip text without enough Tamil content
                    if not is_tamil_text(text):
                        filtered_lines += 1
                        continue

                    # Remove exact duplicates
                    if text in seen:
                        duplicate_lines += 1
                        continue

                    seen.add(text)

                    output.write(text + "\n")
                    saved_lines += 1

            print("Lines processed:", total_lines)
            print("Unique lines saved:", saved_lines)

    print("\nCORPUS PREPARATION COMPLETE")
    print("--------------------------------")
    print("Total lines examined:", total_lines)
    print("Lines saved:", saved_lines)
    print("Duplicates removed:", duplicate_lines)
    print("Lines filtered:", filtered_lines)
    print("Output file:", OUTPUT_FILE)


if __name__ == "__main__":
    prepare_corpus()

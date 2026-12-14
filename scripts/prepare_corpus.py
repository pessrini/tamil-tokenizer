
import html
import unicodedata
import regex
from pathlib import Path

RAW_FILE = Path(
    "data/raw/modern/tamilwiki_extracted.txt"
)

OUTPUT_DIR = Path("data/processed/modern")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "tamilwiki_clean.txt"


def clean_text(text):
    # Decode HTML entities
    text = html.unescape(text)

    # Remove HTML tags
    text = regex.sub(r"<[^>]+>", " ", text)

    # Normalize Tamil Unicode
    text = unicodedata.normalize("NFC", text)

    # Normalize whitespace
    text = regex.sub(r"\s+", " ", text).strip()

    return text


def is_tamil_dominant(text):
    tamil_count = len(
        regex.findall(r"\p{Script=Tamil}", text)
    )

    letter_count = len(
        regex.findall(r"\p{L}", text)
    )

    if letter_count == 0:
        return False

    return tamil_count / letter_count >= 0.50


def split_into_chunks(text, max_words=200):
    words = text.split()

    for i in range(0, len(words), max_words):
        chunk = " ".join(words[i:i + max_words])

        if chunk:
            yield chunk


def prepare_corpus():
    seen = set()

    total_rows = 0
    kept_rows = 0
    duplicate_rows = 0

    with open(RAW_FILE, encoding="utf-8") as source, \
         open(OUTPUT_FILE, "w", encoding="utf-8") as output:

        for raw_line in source:
            total_rows += 1

            text = clean_text(raw_line)

            if len(text) < 20:
                continue

            if not is_tamil_dominant(text):
                continue

            # Remove exact duplicates
            if text in seen:
                duplicate_rows += 1
                continue

            seen.add(text)

            # Split long documents into manageable chunks
            for chunk in split_into_chunks(text):
                output.write(chunk + "\n")
                kept_rows += 1

    print("\nCorpus preparation completed!")
    print("Input rows:", total_rows)
    print("Duplicate rows:", duplicate_rows)
    print("Output chunks:", kept_rows)
    print("Output file:", OUTPUT_FILE)


if __name__ == "__main__":
    prepare_corpus()

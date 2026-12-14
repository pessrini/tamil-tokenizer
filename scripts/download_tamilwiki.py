
from datasets import load_dataset
from pathlib import Path
import json

DATASET_ID = "Naveen934/TamilWiki"

OUTPUT_DIR = Path("data/raw/modern")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "tamilwiki_extracted.txt"
INFO_FILE = OUTPUT_DIR / "tamilwiki_info.json"


def download_dataset():
    print("Connecting to Hugging Face...")
    print("Dataset:", DATASET_ID)

    dataset = load_dataset(
        DATASET_ID,
        split="train",
        streaming=True
    )

    count = 0
    skipped = 0

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as output:

        for row in dataset:
            text = row.get("text")

            if not isinstance(text, str) or not text.strip():
                skipped += 1
                continue

            output.write(text.strip() + "\n")
            count += 1

            if count % 10000 == 0:
                print("Downloaded rows:", count)

    info = {
        "dataset": DATASET_ID,
        "split": "train",
        "text_column": "text",
        "license": "CC-BY-SA-3.0",
        "rows_downloaded": count,
        "rows_skipped": skipped
    }

    with open(INFO_FILE, "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=4)

    print("\nDownload complete!")
    print("Rows downloaded:", count)
    print("Rows skipped:", skipped)
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    download_dataset()

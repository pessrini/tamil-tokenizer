
from datasets import load_dataset
from pathlib import Path
import json

DATASET_ID = "ai4bharat/IndicCorpV2"

REMOTE_FILE = (
    "hf://datasets/ai4bharat/IndicCorpV2/data/ta.txt"
)

OUTPUT_DIR = Path("data/raw/modern")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "indiccorp_v2_tamil_sample.txt"
INFO_FILE = OUTPUT_DIR / "indiccorp_v2_info.json"

TARGET_SIZE_MB = 30
TARGET_SIZE_BYTES = TARGET_SIZE_MB * 1024 * 1024


def download_dataset():

    print("Connecting to Hugging Face...")
    print("Dataset:", DATASET_ID)
    print("Language: Tamil")

    dataset = load_dataset(
        "text",
        data_files={"train": REMOTE_FILE},
        split="train",
        streaming=True
    )

    total_bytes = 0
    total_rows = 0
    skipped_rows = 0

    with open(OUTPUT_FILE, "w", encoding="utf-8") as output:

        for row in dataset:

            text = row.get("text", "")

            if not isinstance(text, str) or not text.strip():
                skipped_rows += 1
                continue

            text = text.rstrip("\r\n")
            encoded = (text + "\n").encode("utf-8")

            # Stop before exceeding the target size.
            if total_bytes + len(encoded) > TARGET_SIZE_BYTES:
                break

            output.write(text + "\n")

            total_bytes += len(encoded)
            total_rows += 1

            if total_bytes // (5 * 1024 * 1024) > (
                (total_bytes - len(encoded)) //
                (5 * 1024 * 1024)
            ):
                print(
                    "Downloaded:",
                    round(total_bytes / (1024 * 1024), 2),
                    "MB"
                )

    info = {
        "dataset": DATASET_ID,
        "source_file": "data/ta.txt",
        "language": "Tamil",
        "license_declared": "CC0",
        "rows_downloaded": total_rows,
        "rows_skipped": skipped_rows,
        "size_mb": round(
            total_bytes / (1024 * 1024), 2
        ),
        "target_size_mb": TARGET_SIZE_MB
    }

    with open(INFO_FILE, "w", encoding="utf-8") as f:
        json.dump(info, f, ensure_ascii=False, indent=4)

    print("\nDownload completed!")
    print("Rows downloaded:", total_rows)
    print("Rows skipped:", skipped_rows)
    print("Size MB:", round(total_bytes / (1024 * 1024), 2))
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    download_dataset()

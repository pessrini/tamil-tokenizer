
from pathlib import Path
import random

SOURCE = Path(
    "data/processed/modern/combined_tamil_clean.txt"
)

OUTPUT_DIR = Path("data/processed/modern/split")
TRAIN_FILE = OUTPUT_DIR / "train.txt"
EVAL_FILE = OUTPUT_DIR / "eval.txt"

TRAIN_RATIO = 0.90
RANDOM_SEED = 42


def main():
    if not SOURCE.exists():
        raise FileNotFoundError(SOURCE)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Read non-empty, unique lines.
    lines = []
    seen = set()

    with SOURCE.open("r", encoding="utf-8") as file:
        for line in file:
            text = line.strip()

            if text and text not in seen:
                seen.add(text)
                lines.append(text)

    # Reproducible random shuffle.
    random.Random(RANDOM_SEED).shuffle(lines)

    split_index = int(len(lines) * TRAIN_RATIO)

    train_lines = lines[:split_index]
    eval_lines = lines[split_index:]

    # Save both datasets.
    TRAIN_FILE.write_text(
        "\n".join(train_lines) + "\n",
        encoding="utf-8"
    )

    EVAL_FILE.write_text(
        "\n".join(eval_lines) + "\n",
        encoding="utf-8"
    )

    # Verify there is no exact line overlap.
    overlap = set(train_lines) & set(eval_lines)

    print("\nCORPUS SPLIT REPORT")
    print("=" * 45)
    print("Unique source lines:", len(lines))
    print("Training lines:", len(train_lines))
    print("Evaluation lines:", len(eval_lines))
    print("Training percentage:",
          round(len(train_lines) / len(lines) * 100, 2))
    print("Evaluation percentage:",
          round(len(eval_lines) / len(lines) * 100, 2))
    print("Exact overlap:", len(overlap))
    print("Training file:", TRAIN_FILE)
    print("Evaluation file:", EVAL_FILE)


if __name__ == "__main__":
    main()


from pathlib import Path
from collections import defaultdict
import csv
import regex
import sentencepiece as spm

MODEL_FILE = Path(
    "tokenizer/models/tamil_bpe_4000_split.model"
)

EVAL_FILE = Path(
    "data/processed/modern/split/eval.txt"
)

OUTPUT_DIR = Path("data/processed/modern/evaluation")
RESULTS_FILE = OUTPUT_DIR / "heldout_results.csv"

TAMIL_PATTERN = regex.compile(r"\p{Script=Tamil}")
LATIN_PATTERN = regex.compile(r"\p{Script=Latin}")


def classify_text(text):
    has_tamil = bool(TAMIL_PATTERN.search(text))
    has_latin = bool(LATIN_PATTERN.search(text))

    if has_tamil and has_latin:
        return "mixed"
    elif has_tamil:
        return "tamil"
    elif has_latin:
        return "latin"
    else:
        return "other"


def main():
    if not MODEL_FILE.exists():
        raise FileNotFoundError(MODEL_FILE)

    if not EVAL_FILE.exists():
        raise FileNotFoundError(EVAL_FILE)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    sp = spm.SentencePieceProcessor(
        model_file=str(MODEL_FILE)
    )

    unk_id = sp.unk_id()

    # Store aggregate statistics by text category.
    stats = defaultdict(lambda: {
        "sentences": 0,
        "words": 0,
        "tokens": 0,
        "unknown_tokens": 0,
        "exact_matches": 0,
    })

    total_sentences = 0
    total_words = 0
    total_tokens = 0
    total_unknown = 0
    total_exact = 0

    failure_examples = []

    with EVAL_FILE.open("r", encoding="utf-8") as file, \
         RESULTS_FILE.open(
             "w", encoding="utf-8", newline=""
         ) as output:

        reader = csv.writer(output)

        reader.writerow([
            "category",
            "words",
            "tokens",
            "unknown_tokens",
            "exact_match",
        ])

        for line_number, line in enumerate(file, start=1):
            text = line.rstrip("\r\n")

            if not text.strip():
                continue

            category = classify_text(text)

            # Encode into token IDs.
            ids = sp.encode(text, out_type=int)

            # Decode to check reconstruction.
            reconstructed = sp.decode(ids)

            word_count = len(text.split())
            token_count = len(ids)
            unknown_count = ids.count(unk_id)
            exact_match = reconstructed == text

            # Update category statistics.
            s = stats[category]
            s["sentences"] += 1
            s["words"] += word_count
            s["tokens"] += token_count
            s["unknown_tokens"] += unknown_count
            s["exact_matches"] += int(exact_match)

            # Update overall statistics.
            total_sentences += 1
            total_words += word_count
            total_tokens += token_count
            total_unknown += unknown_count
            total_exact += int(exact_match)

            reader.writerow([
                category,
                word_count,
                token_count,
                unknown_count,
                exact_match,
            ])

            if not exact_match and len(failure_examples) < 20:
                failure_examples.append({
                    "line": line_number,
                    "original": text[:200],
                    "decoded": reconstructed[:200],
                })

    print("\nHELD-OUT EVALUATION REPORT")
    print("=" * 55)

    print("Model:", MODEL_FILE)
    print("Evaluation file:", EVAL_FILE)
    print("Total sentences:", total_sentences)
    print("Total words:", total_words)
    print("Total tokens:", total_tokens)

    print(
        "Tokens per word:",
        round(total_tokens / total_words, 4)
        if total_words else 0
    )

    print("Unknown tokens:", total_unknown)

    print(
        "Exact reconstruction:",
        f"{total_exact}/{total_sentences}",
        f"({100 * total_exact / total_sentences:.2f}%)"
        if total_sentences else ""
    )

    print("\nCATEGORY BREAKDOWN")
    print("-" * 55)

    for category, s in sorted(stats.items()):
        ratio = (
            s["tokens"] / s["words"]
            if s["words"] else 0
        )

        exact_rate = (
            100 * s["exact_matches"] / s["sentences"]
            if s["sentences"] else 0
        )

        print(f"\nCategory: {category}")
        print("Sentences:", s["sentences"])
        print("Words:", s["words"])
        print("Tokens:", s["tokens"])
        print("Tokens per word:", round(ratio, 4))
        print("Unknown tokens:", s["unknown_tokens"])
        print("Exact reconstruction:", f"{exact_rate:.2f}%")

    print("\nRECONSTRUCTION FAILURE EXAMPLES")
    print("-" * 55)

    if not failure_examples:
        print("No reconstruction failures!")
    else:
        for example in failure_examples:
            print("\nLine:", example["line"])
            print("Original:", repr(example["original"]))
            print("Decoded:", repr(example["decoded"]))

    print("\nDetailed results saved to:", RESULTS_FILE)


if __name__ == "__main__":
    main()

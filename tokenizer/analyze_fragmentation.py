
from pathlib import Path
from collections import defaultdict
import csv
import regex
import sentencepiece as spm




# 1. File paths
MODEL_FILE = Path(
    "tokenizer/models/tamil_bpe_4000_split.model"
)

EVAL_FILE = Path(
    "data/processed/modern/split/eval.txt"
)

OUTPUT_DIR = Path(
    "data/processed/modern/evaluation"
)

OUTPUT_FILE = OUTPUT_DIR / "tamil_word_fragmentation.csv"


# 2. Tamil Unicode pattern


TAMIL_WORD_PATTERN = regex.compile(
    r"^\p{Script=Tamil}+$"
)

SOFT_HYPHEN_PATTERN = regex.compile(
    r"\u00AD"
)

TAMIL_PATTERN = regex.compile(r"\p{Script=Tamil}")

# Remove URLs before word analysis
URL_PATTERN = regex.compile(r"https?://\S+", regex.IGNORECASE)

# Remove punctuation and symbols at word boundaries
EDGE_PATTERN = regex.compile(r"^[\p{P}\p{S}]+|[\p{P}\p{S}]+$")


def clean_word(word):
    return EDGE_PATTERN.sub("", word)


def main():

    if not MODEL_FILE.exists():
        raise FileNotFoundError(MODEL_FILE)

    if not EVAL_FILE.exists():
        raise FileNotFoundError(EVAL_FILE)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # 3. Load tokenizer
    sp = spm.SentencePieceProcessor(
        model_file=str(MODEL_FILE)
    )

    # 4. Store statistics for each unique Tamil word
    word_stats = defaultdict(
        lambda: {
            "occurrences": 0,
            "token_count": 0
        }
    )

    total_tamil_occurrences = 0
    skipped_non_tamil = 0
    skipped_urls = 0

    with EVAL_FILE.open(
        "r", encoding="utf-8"
    ) as file:

        for line in file:

            # Remove URLs
            cleaned_line, url_count = URL_PATTERN.subn(
                " ", line
            )

            skipped_urls += url_count

            for raw_word in cleaned_line.split():

                word = clean_word(raw_word)

                if not word:
                    continue

                # Keep only words containing Tamil script
                if not TAMIL_WORD_PATTERN.fullmatch(word):
                    skipped_non_tamil += 1
                    continue

                if SOFT_HYPHEN_PATTERN.search(word):
                    skipped_non_tamil += 1
                    continue

                pieces = sp.encode(
                    word,
                    out_type=str
                )

                word_stats[word]["occurrences"] += 1
                word_stats[word]["token_count"] = len(pieces)

                total_tamil_occurrences += 1

    # 5. Calculate statistics
    unique_words = len(word_stats)

    single_token_types = sum(
        1 for stats in word_stats.values()
        if stats["token_count"] == 1
    )

    fragmented_types = sum(
        1 for stats in word_stats.values()
        if stats["token_count"] > 1
    )

    single_token_occurrences = sum(
        stats["occurrences"]
        for stats in word_stats.values()
        if stats["token_count"] == 1
    )

    fragmented_occurrences = sum(
        stats["occurrences"]
        for stats in word_stats.values()
        if stats["token_count"] > 1
    )

    total_subword_tokens = sum(
        stats["occurrences"] * stats["token_count"]
        for stats in word_stats.values()
    )

    print("\nTAMIL WORD FRAGMENTATION REPORT")
    print("=" * 55)

    print("Unique Tamil word types:", unique_words)
    print("Total Tamil word occurrences:", total_tamil_occurrences)
    print("Skipped non-Tamil tokens:", skipped_non_tamil)
    print("URLs removed:", skipped_urls)

    print("\nUNIQUE WORD TYPE BREAKDOWN")
    print("-" * 55)

    print("Single-token words:", single_token_types)
    print("Fragmented words:", fragmented_types)

    if unique_words:
        print(
            "Single-token type percentage:",
            round(100 * single_token_types / unique_words, 2),
            "%"
        )

        print(
            "Fragmented type percentage:",
            round(100 * fragmented_types / unique_words, 2),
            "%"
        )

    print("\nWORD OCCURRENCE BREAKDOWN")
    print("-" * 55)

    print("Single-token occurrences:", single_token_occurrences)
    print("Fragmented occurrences:", fragmented_occurrences)

    if total_tamil_occurrences:
        print(
            "Single-token occurrence percentage:",
            round(
                100 * single_token_occurrences /
                total_tamil_occurrences, 2
            ),
            "%"
        )

        print(
            "Fragmented occurrence percentage:",
            round(
                100 * fragmented_occurrences /
                total_tamil_occurrences, 2
            ),
            "%"
        )

        print(
            "Subword tokens per Tamil word:",
            round(
                total_subword_tokens /
                total_tamil_occurrences, 4
            )
        )

    # 6. Most fragmented Tamil words
    print("\nTOP 30 MOST FRAGMENTED TAMIL WORDS")
    print("-" * 55)

    sorted_words = sorted(
        word_stats.items(),
        key=lambda item: (
            item[1]["token_count"],
            item[1]["occurrences"]
        ),
        reverse=True
    )

    for word, stats in sorted_words[:30]:

        pieces = sp.encode(
            word,
            out_type=str
        )

        print(
            f"{word} -> {stats['token_count']} pieces "
            f"| occurrences: {stats['occurrences']}"
        )

        print("   Tokens:", pieces)



    # 7. Frequently occurring fragmented words
    print("\nTOP 20 FREQUENTLY OCCURRING FRAGMENTED WORDS")
    print("-" * 55)

    frequent_fragmented = sorted(
        [
            (word, stats)
            for word, stats in word_stats.items()
            if stats["token_count"] > 1
        ],
        key=lambda item: (
            item[1]["occurrences"],
            -item[1]["token_count"]
        ),
        reverse=True
    )

    for word, stats in frequent_fragmented[:20]:

        pieces = sp.encode(word, out_type=str)

        print(
            f"{word} -> {stats['token_count']} pieces "
            f"| occurrences: {stats['occurrences']}"
        )
        print("   Tokens:", pieces)

    # 8. Frequently occurring single-token words
    print("\nTOP 20 FREQUENTLY OCCURRING SINGLE-TOKEN WORDS")
    print("-" * 55)

    frequent_single = sorted(
        [
            (word, stats)
            for word, stats in word_stats.items()
            if stats["token_count"] == 1
        ],
        key=lambda item: item[1]["occurrences"],
        reverse=True
    )

    for word, stats in frequent_single[:20]:

        print(
            f"{word} -> 1 piece "
            f"| occurrences: {stats['occurrences']}"
        )


    # 9. Save results
    with OUTPUT_FILE.open(
        "w", encoding="utf-8", newline=""
    ) as output:

        writer = csv.writer(output)

        writer.writerow([
            "word",
            "occurrences",
            "token_count"
        ])

        for word, stats in sorted_words:

            writer.writerow([
                word,
                stats["occurrences"],
                stats["token_count"]
            ])

    print("\nResults saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()


from pathlib import Path
import regex
import sentencepiece as spm

CORPUS_FILE = Path(
    "data/processed/modern/split/eval.txt"
)

MODEL_FILE = Path(
    "tokenizer/models/tamil_bpe_4000_split.model"
)

sp = spm.SentencePieceProcessor(
    model_file=str(MODEL_FILE)
)


def get_graphemes(text):
    return regex.findall(r"\X", text)


def count_invalid_boundaries(word):
    pieces = sp.encode(word, out_type=str)

    pieces = [
        piece[1:] if piece.startswith("▁") else piece
        for piece in pieces
    ]

    graphemes = get_graphemes(word)

    valid_boundaries = set()
    position = 0

    for grapheme in graphemes:
        position += len(grapheme)
        valid_boundaries.add(position)

    position = 0
    invalid = 0

    for piece in pieces[:-1]:
        position += len(piece)

        if position not in valid_boundaries:
            invalid += 1

    return invalid


def main():
    total_words = 0
    unsafe_words = 0
    total_invalid_boundaries = 0
    examples = []
    word_type_stats = {}

    with CORPUS_FILE.open(
        "r", encoding="utf-8"
    ) as file:

        for line in file:
            words = regex.findall(r"\S+", line)

            for word in words:

                # Evaluate pure Tamil-script words only.
                if not regex.fullmatch(
                    r"\p{Script=Tamil}+", word
                ):
                    continue

                total_words += 1

                invalid = count_invalid_boundaries(word)

                # Track unique word types and their occurrences
                if word not in word_type_stats:
                    word_type_stats[word] = {
                        "occurrences": 0,
                        "invalid_boundaries": invalid
                    }

                word_type_stats[word]["occurrences"] += 1

                if invalid > 0:
                    unsafe_words += 1
                    total_invalid_boundaries += invalid

                    if len(examples) < 20:
                        examples.append((word, invalid))

    safe_words = total_words - unsafe_words

    print("\nGRAPHEME SAFETY EVALUATION")
    print("=" * 50)

    print("Total Tamil word occurrences:", total_words)
    print("Grapheme-safe words:", safe_words)
    print("Words with boundary violations:", unsafe_words)

    if total_words:
        print(
            "Grapheme-safe percentage:",
            round(safe_words / total_words * 100, 2),
            "%"
        )

        print(
            "Violation percentage:",
            round(unsafe_words / total_words * 100, 2),
            "%"
        )

    print(
        "Total invalid boundaries:",
        total_invalid_boundaries
    )

    print("\nFIRST 20 UNSAFE WORDS")
    print("-" * 50)

    for word, invalid in examples:
        print(f"{word} -> {invalid} invalid boundaries")

    # Word type grapheme safety
    total_types = len(word_type_stats)

    unsafe_types = sum(
        1
        for stats in word_type_stats.values()
        if stats["invalid_boundaries"] > 0
    )

    safe_types = total_types - unsafe_types

    print("\nWORD TYPE GRAPHEME SAFETY")
    print("-" * 50)

    print("Unique Tamil word types:", total_types)
    print("Safe word types:", safe_types)
    print("Unsafe word types:", unsafe_types)

    if total_types:
        print(
            "Safe type percentage:",
            round(safe_types / total_types * 100, 2),
            "%"
        )

        print(
            "Unsafe type percentage:",
            round(unsafe_types / total_types * 100, 2),
            "%"
        )

    

if __name__ == "__main__":
    main()

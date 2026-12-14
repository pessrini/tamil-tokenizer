
from pathlib import Path
import regex

FILES = {
    "RAW": Path(
        "data/raw/modern/tamilwiki_extracted.txt"
    ),
    "PROCESSED": Path(
        "data/processed/modern/tamilwiki_clean.txt"
    )
}


def inspect_file(label, path):
    if not path.exists():
        print(f"\n{label}: FILE NOT FOUND - {path}")
        return

    counts = {
        "characters": 0,
        "letters": 0,
        "tamil_letters": 0,
        "numbers": 0,
        "punctuation": 0,
        "symbols": 0,
        "latin_letters": 0,
        "whitespace": 0,
    }

    with open(path, encoding="utf-8") as f:
        for line in f:
            counts["characters"] += len(line)

            counts["letters"] += len(
                regex.findall(r"\p{L}", line)
            )

            counts["tamil_letters"] += len(
                regex.findall(
                    r"\p{Script=Tamil}\p{L}", line
                )
            )

            counts["numbers"] += len(
                regex.findall(r"\p{N}", line)
            )

            counts["punctuation"] += len(
                regex.findall(r"\p{P}", line)
            )

            counts["symbols"] += len(
                regex.findall(r"\p{S}", line)
            )

            counts["latin_letters"] += len(
                regex.findall(
                    r"\p{Script=Latin}\p{L}", line
                )
            )

            counts["whitespace"] += len(
                regex.findall(r"\s", line)
            )

    print(f"\n{label} REPORT")
    print("-" * 30)

    for key, value in counts.items():
        print(f"{key}: {value}")


for label, path in FILES.items():
    inspect_file(label, path)

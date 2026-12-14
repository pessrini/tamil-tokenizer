
from pathlib import Path
import regex
import sentencepiece as spm

MODEL_FILE = Path("tokenizer/models/tamil_bpe_4000_split.model")

sp = spm.SentencePieceProcessor(
    model_file=str(MODEL_FILE)
)

# Identify Tamil grapheme clusters
def get_graphemes(text):
    return regex.findall(r"\X", text)



def inspect_word(word):
    pieces = sp.encode(word, out_type=str)

    # Remove SentencePiece's word-start marker
    pieces = [
        piece[1:] if piece.startswith("▁") else piece
        for piece in pieces
    ]

    graphemes = get_graphemes(word)

    # Build the valid grapheme boundary positions.
    valid_boundaries = set()
    position = 0

    for grapheme in graphemes:
        position += len(grapheme)
        valid_boundaries.add(position)

    # Check cumulative piece boundaries.
    position = 0
    split_positions = []

    for piece in pieces[:-1]:
        position += len(piece)
        split_positions.append(position)

    invalid_boundaries = [
        boundary
        for boundary in split_positions
        if boundary not in valid_boundaries
    ]

    print("\nWord:", word)
    print("Pieces:", pieces)
    print("Graphemes:", graphemes)
    print("Invalid boundaries:", invalid_boundaries)
    print(
        "Grapheme-safe:",
        len(invalid_boundaries) == 0
    )


test_words = [
    "பட்டி",
    "தேர்ந்தெடுக்கின்றனர்",
    "போர்க்குற்றச்சாட்டுக்குள்ளாகியுள்ள",
    "பல்கலைக்கழகத்தில்",
    "மற்றும்",
    "சரிபார்ப்புப்",
]

for word in test_words:
    inspect_word(word)


from pathlib import Path
import sentencepiece as spm


# -----------------------------------------
# 1. LOAD TRAINED TOKENIZER
# -----------------------------------------

MODEL_FILE = Path(
    "tokenizer/models/tamil_bpe_4000.model"
)

if not MODEL_FILE.exists():
    raise FileNotFoundError(MODEL_FILE)

sp = spm.SentencePieceProcessor(
    model_file=str(MODEL_FILE)
)


# -----------------------------------------
# 2. TEST SENTENCES
# -----------------------------------------

test_sentences = [
    "தமிழ் மிகவும் அழகான மொழி.",
    "நான் செயற்கை நுண்ணறிவு கற்கிறேன்.",
    "தமிழ்நாட்டின் தலைநகரம் சென்னை.",
    "இந்தியாவின் மக்கள் தொகை 140 கோடி.",
    "Tamil is a beautiful language.",
    "தமிழ் மற்றும் English கலந்து பேசுவது Tanglish அல்ல.",
]


# -----------------------------------------
# 3. TOKENIZATION
# -----------------------------------------

print("TAMIL BPE TOKENIZER TEST")
print("=" * 50)

for sentence in test_sentences:

    tokens = sp.encode(
        sentence,
        out_type=str
    )

    ids = sp.encode(
        sentence,
        out_type=int
    )

    reconstructed = sp.decode(ids)

    print("\nOriginal:")
    print(sentence)

    print("\nTokens:")
    print(tokens)

    print("\nToken IDs:")
    print(ids)

    print("\nToken count:")
    print(len(tokens))

    print("\nReconstructed:")
    print(reconstructed)

    print("-" * 50)


# -----------------------------------------
# 4. VOCABULARY INFORMATION
# -----------------------------------------

print("\nVOCABULARY INFORMATION")
print("=" * 50)

print("Vocabulary size:", sp.get_piece_size())
print("Unknown token ID:", sp.unk_id())
print("Beginning token ID:", sp.bos_id())
print("Ending token ID:", sp.eos_id())
print("Padding token ID:", sp.pad_id())

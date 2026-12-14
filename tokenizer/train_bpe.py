
from pathlib import Path
import sentencepiece as spm


# -----------------------------------------
# 1. CONFIGURATION
# -----------------------------------------

CORPUS_FILE = Path(
    "data/processed/modern/split/train.txt"
)

MODEL_DIR = Path("tokenizer/models")
MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PREFIX = MODEL_DIR / "tamil_bpe_4000_split"

VOCAB_SIZE = 4000


# -----------------------------------------
# 2. VALIDATE INPUT
# -----------------------------------------

if not CORPUS_FILE.exists():
    raise FileNotFoundError(
        f"Training corpus not found: {CORPUS_FILE}"
    )

if CORPUS_FILE.stat().st_size == 0:
    raise ValueError("Training corpus is empty.")


# -----------------------------------------
# 3. TRAIN BPE TOKENIZER
# -----------------------------------------

print("Starting SentencePiece BPE training...")
print("Corpus:", CORPUS_FILE)
print("Vocabulary size:", VOCAB_SIZE)


spm.SentencePieceTrainer.train(
    input=str(CORPUS_FILE),
    model_prefix=str(MODEL_PREFIX),
    model_type="bpe",
    vocab_size=VOCAB_SIZE,
    character_coverage=0.9999,
    byte_fallback=True,  # Add this
    num_threads=4,
    input_sentence_size=0,
    shuffle_input_sentence=False,
    normalization_rule_name="identity",
    pad_id=0,
    unk_id=1,
    bos_id=2,
    eos_id=3,
)


print("\nTraining completed!")
print("Model:", str(MODEL_PREFIX) + ".model")
print("Vocabulary:", str(MODEL_PREFIX) + ".vocab")

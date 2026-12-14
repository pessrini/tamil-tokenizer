
from pathlib import Path
import sentencepiece as spm


# -----------------------------------------
# 1. LOAD MODEL
# -----------------------------------------

MODEL_FILE = Path(
    "tokenizer/models/tamil_bpe_4000.model"
)

sp = spm.SentencePieceProcessor(
    model_file=str(MODEL_FILE)
)


# -----------------------------------------
# 2. EVALUATION SENTENCES
# -----------------------------------------

test_cases = {
    "simple_tamil": [
        "தமிழ் ஒரு செம்மொழி.",
        "நான் இன்று புத்தகம் படித்தேன்.",
        "மழை பெய்ததால் சாலைகள் ஈரமாக உள்ளன.",
    ],

    "long_tamil_words": [
        "செயற்கை நுண்ணறிவு தொழில்நுட்பம் வளர்ச்சியடைந்து வருகிறது.",
        "தமிழ்நாட்டின் கலாச்சார பாரம்பரியம் மிகவும் சிறப்பானது.",
        "கணினி மொழியியல் ஆராய்ச்சியில் புதிய முன்னேற்றங்கள் நிகழ்கின்றன.",
    ],

    "numbers_and_punctuation": [
        "இந்தியாவின் மக்கள் தொகை 140 கோடி.",
        "விலை ₹1,250.50 ஆகும்!",
        "அவர் 2025 ஆம் ஆண்டு சென்னைக்கு வந்தார்.",
    ],

    "english_mixed": [
        "தமிழ் மற்றும் English கலந்து பேசுகிறேன்.",
        "Python மூலம் NLP கற்றுக்கொள்கிறேன்.",
        "இந்த project மிகவும் பயனுள்ளதாக இருக்கிறது.",
    ],
}


# -----------------------------------------
# 3. EVALUATION
# -----------------------------------------

print("TOKENIZER EVALUATION")
print("=" * 60)

total_sentences = 0
total_tokens = 0
total_words = 0
unknown_count = 0
roundtrip_failures = 0

for category, sentences in test_cases.items():

    print(f"\nCATEGORY: {category}")
    print("-" * 60)

    category_tokens = 0
    category_words = 0

    for sentence in sentences:

        tokens = sp.encode(
            sentence,
            out_type=str
        )

        ids = sp.encode(
            sentence,
            out_type=int
        )

        reconstructed = sp.decode(ids)


        # Diagnostic information for failed reconstruction
        if reconstructed != sentence:

            print("\n!!! ROUND-TRIP MISMATCH !!!")

            print("Original:", repr(sentence))
            print("Decoded: ", repr(reconstructed))

            print("Unknown token count:", ids.count(sp.unk_id()))

            print(
                "Unknown pieces:",
                [token for token in tokens if token == "<unk>"]
            )

            unknown_chars = [
                ch for ch in sentence
                if not ch.isspace()
                and sp.piece_to_id(ch) == sp.unk_id()
            ]

            print("Potential unknown characters:", unknown_chars)

            print(
                "Original character codes:",
                [f"{ch}: U+{ord(ch):04X}" for ch in sentence]
            )

        word_count = len(sentence.split())

        category_tokens += len(tokens)
        category_words += word_count

        total_sentences += 1
        total_tokens += len(tokens)
        total_words += word_count

        unknown_count += ids.count(sp.unk_id())

        if reconstructed != sentence:
            roundtrip_failures += 1

        print("\nText:", sentence)
        print("Tokens:", tokens)
        print("Token count:", len(tokens))
        print("Words:", word_count)
        print("Exact reconstruction:", reconstructed == sentence)

    avg = category_tokens / len(sentences)

    print("\nAverage tokens per sentence:", round(avg, 2))
    print(
        "Average tokens per word:",
        round(category_tokens / category_words, 2)
    )


# -----------------------------------------
# 4. FINAL SUMMARY
# -----------------------------------------

print("\nFINAL EVALUATION SUMMARY")
print("=" * 60)

print("Total sentences:", total_sentences)
print("Total tokens:", total_tokens)
print("Total words:", total_words)

print(
    "Overall tokens per word:",
    round(total_tokens / total_words, 3)
)

print("Unknown tokens:", unknown_count)
print("Round-trip failures:", roundtrip_failures)

print("Vocabulary size:", sp.get_piece_size())

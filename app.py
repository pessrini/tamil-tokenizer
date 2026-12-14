
from pathlib import Path

import gradio as gr
import regex
import sentencepiece as spm


# --------------------------------------------------
# Load the trained SentencePiece model
# --------------------------------------------------

MODEL_PATH = (
    Path(__file__).parent
    / "tokenizer"
    / "models"
    / "tamil_bpe_4000_split.model"
)

tokenizer = spm.SentencePieceProcessor(
    model_file=str(MODEL_PATH)
)


# --------------------------------------------------
# Grapheme-boundary analysis
# --------------------------------------------------


def analyze_grapheme_safety(text):
    """
    Check whether token boundaries inside Tamil words
    split Unicode grapheme clusters.
    """

    tamil_words = regex.findall(
        r"\p{Script=Tamil}+",
        text
    )

    safe_count = 0
    unsafe_count = 0
    unassessable_count = 0
    warnings = []

    for word in tamil_words:
        token_ids = tokenizer.encode(word, out_type=int)

        pieces = [
            tokenizer.id_to_piece(token_id)
            for token_id in token_ids
        ]

        graphemes = regex.findall(r"\X", word)

        valid_boundaries = set()
        position = 0

        for grapheme in graphemes[:-1]:
            position += len(grapheme)
            valid_boundaries.add(position)

        word_has_violation = False
        can_assess = True
        violations = []

        for i in range(1, len(token_ids)):
            decoded_prefix = tokenizer.decode(token_ids[:i])

            if not word.startswith(decoded_prefix):
                can_assess = False
                break

            boundary = len(decoded_prefix)

            if boundary <= 0 or boundary >= len(word):
                continue

            if boundary not in valid_boundaries:
                word_has_violation = True
                violations.append(boundary)

        if not can_assess:
            unassessable_count += 1
            continue

        if word_has_violation:
            unsafe_count += 1

            if len(warnings) < 10:
                warnings.append(
                    f"**Word:** `{word}`\n\n"
                    f"**Tokens:** {' | '.join(f'`{p}`' for p in pieces)}\n\n"
                    f"**Invalid boundary position(s):** {violations}"
                )
        else:
            safe_count += 1

    assessed_count = safe_count + unsafe_count

    safe_percentage = (
        safe_count / assessed_count * 100
        if assessed_count else 0
    )

    if assessed_count == 0:
        status = "⚪ No assessable Tamil words found"
    elif unsafe_count == 0:
        status = "🟢 All assessed words are grapheme-safe"
    else:
        status = "🟠 Grapheme-boundary violations detected"

    report = f"""
## {status}

### Grapheme safety: {safe_percentage:.2f}%

| Measurement | Result |
|---|---:|
| Tamil word occurrences | {len(tamil_words)} |
| Assessed words | {assessed_count} |
| Grapheme-safe words | {safe_count} |
| Words with boundary violations | {unsafe_count} |
| Unable to assess | {unassessable_count} |

"""

    if warnings:
        report += """
### Words needing attention

""" + "\n\n---\n\n".join(warnings)

    elif assessed_count > 0:
        report += "\nNo grapheme-boundary violations found."

    report += """

---
**How to interpret this result**

- A safe boundary falls between Unicode grapheme clusters.
- An unsafe boundary splits a grapheme cluster across tokens.
- This percentage applies only to the Tamil words in the submitted input.
- Grapheme safety does not guarantee correct Tamil morphology or meaning.
"""

    return report


# --------------------------------------------------
# Main tokenization function
# --------------------------------------------------

def tokenize_text(text):

    if not text or not text.strip():
        return (
            "", "", "0", "", "",
            "Please enter some Tamil text."
        )

    # Encode text into subword tokens and IDs.
    tokens = tokenizer.encode(
        text,
        out_type=str
    )

    token_ids = tokenizer.encode(
        text,
        out_type=int
    )

    # Display tokens.
    token_output = "\n".join(
        f"{i + 1}. {token}"
        for i, token in enumerate(tokens)
    )

    # Display token IDs.
    id_output = ", ".join(
        map(str, token_ids)
    )

    # Calculate basic statistics.
    token_count = len(tokens)
    word_count = len(text.split())

    tokens_per_word = (
        token_count / word_count
        if word_count else 0
    )

    metrics = (
        f"Token count: {token_count}\n"
        f"Word count: {word_count}\n"
        f"Tokens per word: {tokens_per_word:.4f}"
    )

    # Reconstruct original text.
    reconstructed = tokenizer.decode(token_ids)

    if reconstructed == text:
        reconstruction_status = "PASS - Exact reconstruction"
    else:
        reconstruction_status = "WARNING - Text mismatch"

    # Analyze Tamil grapheme boundaries.
    grapheme_report = analyze_grapheme_safety(text)

    return (
        token_output,
        id_output,
        metrics,
        reconstructed,
        reconstruction_status,
        grapheme_report
    )


# --------------------------------------------------
# Gradio interface
# --------------------------------------------------

with  gr.Blocks(
    title="Tamil BPE Tokenizer",
    css="""
    body, input, textarea, button {
        font-family: "Noto Sans Tamil", "Latha",
                     "Nirmala UI", sans-serif;
    }
    """
) as demo:

    gr.Markdown(
        """
        # Tamil BPE Tokenizer

        Explore how Tamil text is divided into subword
        tokens using a SentencePiece BPE tokenizer.

        **Model:** Tamil BPE
        **Vocabulary size:** 4,000
        **Byte fallback:** Enabled
        """
    )

    input_text = gr.Textbox(
        label="Enter Tamil text",
        placeholder="தமிழ் மொழி மிகவும் அழகானது.",
        lines=4
    )

    tokenize_button = gr.Button(
        "Tokenize",
        variant="primary"
    )

    gr.Markdown("## Tokenization results")

    with gr.Row():
        tokens_output = gr.Textbox(
            label="Subword tokens",
            lines=8
        )

        ids_output = gr.Textbox(
            label="Token IDs",
            lines=8
        )

    metrics_output = gr.Textbox(
        label="Tokenization statistics",
        lines=3
    )

    reconstructed_output = gr.Textbox(
        label="Reconstructed text",
        lines=3
    )

    status_output = gr.Textbox(
        label="Exact reconstruction check"
    )

    gr.Markdown("## Grapheme-boundary analysis")

    gr.Markdown(
        """
        This check looks for token boundaries that split
        a Tamil Unicode grapheme cluster.

        A grapheme-safe result does not necessarily mean
        that the tokenizer understands Tamil morphology.
        """
    )

    grapheme_output = gr.Markdown(
    """
    # Tamil BPE Tokenizer

    Explore Tamil subword tokenization, token IDs,
    reconstruction, and Unicode grapheme-boundary safety.

    **Model:** Tamil BPE | **Vocabulary:** 4,000
    """
)

    tokenize_button.click(
        fn=tokenize_text,
        inputs=input_text,
        outputs=[
            tokens_output,
            ids_output,
            metrics_output,
            reconstructed_output,
            status_output,
            grapheme_output
        ]
    )

    gr.Examples(
        examples=[
            ["தமிழ் மொழி மிகவும் அழகானது."],
            ["இந்தியாவின் தலைநகரம் புதுதில்லி."],
            ["பட்டி தேர்ந்தெடுக்கின்றனர் பல்கலைக்கழகத்தில்"],
        ],
        inputs=input_text
    )


if __name__ == "__main__":
    demo.launch()

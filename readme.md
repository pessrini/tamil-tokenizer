# Tamil Tokenizer

An open-source Tamil NLP project exploring Unicode-aware text
processing, grapheme tokenization, word tokenization and subword
tokenization using Byte Pair Encoding (BPE).

## Project Goals

-   Build a Tamil Unicode-aware tokenizer.
-   Implement word-level tokenization.
-   Implement grapheme-level tokenization.
-   Train a Tamil BPE tokenizer using SentencePiece.
-   Support modern and classical Tamil.
-   Add Tanglish support in a later phase.
-   Evaluate vocabulary coverage and tokenization efficiency.

## Project Structure

``` text
tamil-tokenizer/
├── data/
│   ├── raw/
│   │   ├── modern/
│   │   └── classical/
│   ├── processed/
│   │   ├── modern/
│   │   └── classical/
│   └── manifest.csv
├── scripts/
├── tokenizer/
├── app/
├── tests/
├── requirements.txt
└── README.md
```

## Dataset Sources

### Modern Tamil

**TamilWiki**

-   Dataset: https://huggingface.co/datasets/Naveen934/TamilWiki
-   Language: Tamil
-   License declared on dataset card: CC BY-SA 3.0
-   Usage: Modern Tamil corpus preparation and tokenizer experiments.

### Classical Tamil

Selected texts from Project Madurai.

-   Website: https://projectmadurai.org/
-   Individual work licenses and reuse conditions will be documented in
    `data/manifest.csv`.

## Installation

Python 3.11 recommended.

``` bash
python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

## Download Dataset

``` bash
python scripts/download_tamilwiki.py
```

## Prepare Corpus

``` bash
python scripts/prepare_corpus.py
```

## Inspect Corpus

``` bash
python scripts/inspect_corpus.py
```

## Current Development Status

-   [x] Modern Tamil corpus collection and preparation
-   [x] SentencePiece BPE baseline training (vocabulary size: 4,000)
-   [x] Held-out tokenizer evaluation
-   [x] Tamil word fragmentation analysis
-   [x] Grapheme-boundary safety evaluation
-   [ ] Grapheme-aware tokenizer experiment
-   [ ] Vocabulary size comparison
-   [ ] Baseline-versus-experimental tokenizer comparison
-   [ ] Gradio application
-   [ ] Tanglish support
-   [ ] Classical Tamil support

## Initial Tokenizer Evaluation

The first Tamil BPE tokenizer was trained using SentencePiece with a
vocabulary size of 4,000 and byte fallback enabled.

### Evaluation Setup

-   Model: Tamil BPE (SentencePiece)
-   Vocabulary size: 4,000
-   Training/evaluation split: 90% / 10%
-   Training data: 99,759 lines
-   Evaluation data: 11,085 lines
-   Evaluation method: Held-out corpus evaluation

### Evaluation Results

  Metric                      Result
  ---------------------- -----------
  Evaluation sentences        11,085
  Total words                639,890
  Total tokens             1,347,427
  Tokens per word             2.1057
  Unknown tokens                   0
  Exact reconstruction          100%

### Category Breakdown

  Category                Sentences   Tokens per word
  --------------------- ----------- -----------------
  Tamil                      10,817            2.0774
  Mixed Tamil-English           268            2.6393

All 11,085 evaluation sentences were reconstructed exactly after
encoding and decoding.

### Evaluation Notes

-   Byte fallback enables representation of characters outside the
    learned vocabulary.
-   Zero unknown tokens were observed in the evaluation corpus.
-   Tokens per word is used as an initial measure of tokenization
    efficiency, not as a measure of linguistic understanding.
-   SentencePiece skipped 5,057 long training lines because of its
    maximum sentence length setting.

This is an initial baseline. Further experiments will compare vocabulary
sizes and investigate Tamil word fragmentation.

### Word Fragmentation Analysis

Word fragmentation was measured on the held-out evaluation corpus using
the trained SentencePiece BPE tokenizer. The analysis counted subword
pieces for Tamil-script word occurrences and distinct word types.

**Results**

  Metric                                      Result
  ------------------------------- ------------------
  Unique Tamil word types                    130,847
  Total Tamil word occurrences               632,636
  Single-token word types              1,690 (1.29%)
  Fragmented word types             129,157 (98.71%)
  Single-token occurrences          275,751 (43.59%)
  Fragmented occurrences            356,885 (56.41%)
  Subword tokens per Tamil word               2.0355

Frequent words such as `மற்றும்`, `ஒரு`, and `இந்த` were often represented
as single tokens. Several frequent longer words were split into two or
more subword pieces. These observations describe segmentation behaviour;
they do not establish that the tokenizer understands Tamil morphology.

The most fragmented words were often rare terms, names, or long
compounds. Such examples require qualitative inspection and should not
automatically be treated as tokenizer errors.

### Grapheme Boundary Evaluation

The SentencePiece BPE tokenizer was evaluated for Tamil
grapheme-boundary preservation using the held-out evaluation corpus.

The evaluation used Unicode grapheme clusters (`\X`) to identify valid
boundaries and checked whether subword token boundaries aligned with
those positions. Results are reported at both word-occurrence and
unique-word-type levels. A word is counted as unsafe if at least one
subword boundary falls inside a grapheme cluster.

**Results**

  Metric                                  Result
  --------------------------- ------------------
  Tamil word occurrences                 610,604
  Grapheme-safe occurrences     477,691 (78.23%)
  Unsafe occurrences            132,913 (21.77%)
  Total invalid boundaries               162,024
  Unique Tamil word types                125,668
  Grapheme-safe word types       66,274 (52.74%)
  Unsafe word types              59,394 (47.26%)

**Observation**

The tokenizer achieved 78.23% grapheme-safe word occurrences, while
52.74% of unique Tamil word types had fully grapheme-aligned subword
boundaries.

This indicates that grapheme-boundary violations are more prevalent
among unique word types than among frequent word occurrences. Although
the tokenizer supports exact text reconstruction, it does not
consistently preserve Tamil grapheme clusters during subword
segmentation.

This evaluation establishes grapheme-boundary preservation as an area
for future improvement.

The evaluation measures boundary alignment, not linguistic correctness.
Exact encode/decode reconstruction and grapheme-boundary preservation
are separate properties: a tokenizer can reconstruct text exactly while
splitting a grapheme cluster across subword pieces.

## Dataset Attribution

TamilWiki is distributed under the CC BY-SA 3.0 license according to its
Hugging Face dataset card.

Original dataset: https://huggingface.co/datasets/Naveen934/TamilWiki

License: https://creativecommons.org/licenses/by-sa/3.0/

Third-party dataset and literary text licenses remain applicable to
their respective source material. This project's code license does not
replace those source licenses.

**IndicCorpV2**

-   Dataset: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
-   Language: Tamil
-   Usage: Additional modern Tamil corpus for tokenizer training.
-   Note: A 30 MB Tamil sample was used for the initial experiment.

## License

The repository's code license applies only to original project code.
Refer to individual dataset source information before using or
redistributing corpus data.

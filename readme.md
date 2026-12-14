# Tamil Tokenizer

An open-source Tamil NLP project exploring Unicode-aware text processing, grapheme tokenization, word tokenization and subword tokenization using Byte Pair Encoding (BPE).

## Project Goals

- Build a Tamil Unicode-aware tokenizer.
- Implement word-level tokenization.
- Implement grapheme-level tokenization.
- Train a Tamil BPE tokenizer using SentencePiece.
- Support modern and classical Tamil.
- Add Tanglish support in a later phase.
- Evaluate vocabulary coverage and tokenization efficiency.

## Project Structure

```text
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

- Dataset: https://huggingface.co/datasets/Naveen934/TamilWiki
- Language: Tamil
- License declared on dataset card: CC BY-SA 3.0
- Usage: Modern Tamil corpus preparation and tokenizer experiments.

### Classical Tamil

Selected texts from Project Madurai.

- Website: https://projectmadurai.org/
- Individual work licenses and reuse conditions will be documented in `data/manifest.csv`.

## Installation

Python 3.11 recommended.

```bash
python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

## Download Dataset

```bash
python scripts/download_tamilwiki.py
```

## Prepare Corpus

```bash
python scripts/prepare_corpus.py
```

## Inspect Corpus

```bash
python scripts/inspect_corpus.py
```

## Current Development Status

- [x] SentencePiece BPE training
- [x] Initial held-out tokenizer evaluation
- [ ] Vocabulary size comparison
- [ ] Tamil word fragmentation analysis
- [ ] Gradio application
- [ ] Tanglish support


## Initial Tokenizer Evaluation

The first Tamil BPE tokenizer was trained using SentencePiece with a
vocabulary size of 4,000 and byte fallback enabled.

### Evaluation Setup

- Model: Tamil BPE (SentencePiece)
- Vocabulary size: 4,000
- Training/evaluation split: 90% / 10%
- Training data: 99,759 lines
- Evaluation data: 11,085 lines
- Evaluation method: Held-out corpus evaluation

### Evaluation Results

| Metric | Result |
|---|---:|
| Evaluation sentences | 11,085 |
| Total words | 639,890 |
| Total tokens | 1,347,427 |
| Tokens per word | 2.1057 |
| Unknown tokens | 0 |
| Exact reconstruction | 100% |

### Category Breakdown

| Category | Sentences | Tokens per word |
|---|---:|---:|
| Tamil | 10,817 | 2.0774 |
| Mixed Tamil-English | 268 | 2.6393 |

All 11,085 evaluation sentences were reconstructed exactly
after encoding and decoding.

### Evaluation Notes

- Byte fallback enables representation of characters outside
  the learned vocabulary.
- Zero unknown tokens were observed in the evaluation corpus.
- Tokens per word is used as an initial measure of tokenization
  efficiency, not as a measure of linguistic understanding.
- SentencePiece skipped 5,057 long training lines because of
  its maximum sentence length setting.

This is an initial baseline. Further experiments will compare
vocabulary sizes and investigate Tamil word fragmentation.


## Dataset Attribution

TamilWiki is distributed under the CC BY-SA 3.0 license according to its Hugging Face dataset card.

Original dataset: https://huggingface.co/datasets/Naveen934/TamilWiki

License: https://creativecommons.org/licenses/by-sa/3.0/

Third-party dataset and literary text licenses remain applicable to their respective source material. This project's code license does not replace those source licenses.

**IndicCorpV2**

- Dataset: https://huggingface.co/datasets/ai4bharat/IndicCorpV2
- Language: Tamil
- Usage: Additional modern Tamil corpus for tokenizer training.
- Note: A 30 MB Tamil sample was used for the initial experiment.

## License

The repository's code license applies only to original project code. Refer to individual dataset source information before using or redistributing corpus data.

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

- [x] Initial project structure
- [ ] TamilWiki dataset download
- [ ] Modern Tamil preprocessing
- [ ] Classical Tamil collection
- [ ] Combined corpus preparation
- [ ] SentencePiece BPE training
- [ ] Tokenizer evaluation
- [ ] Gradio application
- [ ] Tanglish support

## Dataset Attribution

TamilWiki is distributed under the CC BY-SA 3.0 license according to its Hugging Face dataset card.

Original dataset: https://huggingface.co/datasets/Naveen934/TamilWiki

License: https://creativecommons.org/licenses/by-sa/3.0/

Third-party dataset and literary text licenses remain applicable to their respective source material. This project's code license does not replace those source licenses.

## License

The repository's code license applies only to original project code. Refer to individual dataset source information before using or redistributing corpus data.

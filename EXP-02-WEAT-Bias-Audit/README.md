# EXP 2: Bias Audit with WEAT

## Aim
Detect association bias in word embeddings using the Word Embedding Association Test (WEAT).

## Dataset
The notebook uses `gensim.downloader` to load pre-trained embeddings. It defaults to `glove-wiki-gigaword-100` for fast Colab execution. For a Google News run, set:

```python
EMBEDDING_NAME = "word2vec-google-news-300"
```

## Professional Improvements
- Implements WEAT effect size and permutation p-value.
- Filters missing vocabulary terms with transparent reporting.
- Supports multiple bias tests instead of one hard-coded example.
- Exports CSV and visualization artifacts.

## Files
- `code.ipynb`: Complete WEAT audit notebook.
- `output.txt`: Expected console-style output.
- `results/weat_summary.txt`: Example report.
- `results/weat_effect_sizes.png`: Effect-size chart.

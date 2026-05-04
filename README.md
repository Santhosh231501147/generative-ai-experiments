# Generative AI Experiments

Professional lab repository for Generative AI experiments. Each experiment is organized as a reproducible mini-project with a notebook, result artifacts, and an experiment-specific README.

## Repository Structure

```text
generative-ai-experiments/
|-- EXP-01-NGram-HMM-Predictive-Text/
|   |-- code.ipynb
|   |-- output.txt
|   |-- results/
|   `-- README.md
|-- EXP-02-WEAT-Bias-Audit/
|-- EXP-03-MNIST-GAN-Synthetic-Images/
|-- EXP-04-LLM-Generation-Comparison/
|-- EXP-05-Prompting-Reasoning-Evaluation/
|-- EXP-06-FAISS-Similarity-Retrieval/
|-- EXP-07-PDF-RAG-Vector-LLM/
|-- EXP-08-Customer-Support-FineTuning-Deployment/
|-- LICENSE
`-- README.md
```

## Experiments

| No. | Experiment | Main Technique | Status |
| --- | --- | --- | --- |
| 1 | Predictive text with N-Gram and HMM | Probabilistic language modeling | Added |
| 2 | Bias audit with WEAT | Word embedding association testing | Added |
| 3 | Synthetic image generation with GAN | PyTorch GAN on MNIST | Added |
| 4 | LLM text generation comparison | Hugging Face and optional OpenAI API | Added |
| 5 | Prompting strategy evaluation | Zero-shot, few-shot, chain-of-thought | Added |
| 6 | Similarity retrieval with FAISS | Vector embeddings and nearest neighbors | Added |
| 7 | PDF RAG system | FAISS retrieval with LLM answer generation | Added |
| 8 | Customer support fine-tuning and deployment | Seq2Seq fine-tuning, ROUGE, BLEU, Streamlit | Added |
| 9 | Pending | To be added | Waiting for question |
| 10 | Pending | To be added | Waiting for question |

## Standard Folder Layout

Each completed experiment follows this pattern:

```text
EXP-XX-Experiment-Name/
|-- code.ipynb
|-- output.txt
|-- results/
|   |-- generated artifacts
`-- README.md
```

## How to Use

1. Open the experiment folder.
2. Launch `code.ipynb` in Google Colab or Jupyter.
3. Run all cells from top to bottom.
4. Review regenerated outputs under `results/`.

## Notes

- Large models and datasets may require Colab GPU runtime.
- Some notebooks support file upload for custom datasets.
- EXP 4 uses OpenAI only when `OPENAI_API_KEY` is configured; otherwise it runs the Hugging Face comparisons.
- Result images included in the repository are lightweight examples. Running notebooks will regenerate them with live metrics.

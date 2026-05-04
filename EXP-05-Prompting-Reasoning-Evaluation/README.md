# EXP 5: Prompting Strategy Evaluation on GSM8K

## Aim
Analyze how zero-shot, few-shot, and chain-of-thought prompting affect LLM reasoning on GSM8K math word problems.

## Dataset
GSM8K from Hugging Face Datasets. The notebook also supports uploaded parquet/CSV files with `question` and `answer` columns.

## Professional Improvements
- Uses a shared evaluation function for every prompting mode.
- Extracts numeric answers consistently.
- Measures accuracy and hallucination/format-failure rate.
- Saves row-level predictions for inspection.
- Produces a metrics chart for comparison.

## Files
- `code.ipynb`: Complete prompting evaluation notebook.
- `output.txt`: Expected output.
- `results/prompting_metrics.png`: Accuracy and hallucination chart.
- `results/failure_analysis.txt`: Pattern summary.

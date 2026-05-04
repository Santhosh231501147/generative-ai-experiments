# EXP 4: LLM Text Generation Comparison

## Aim
Compare text generation capabilities across different model architectures and access methods.

## Methods Covered
- Hugging Face high-level pipeline using an encoder-decoder model.
- Hugging Face local inference using a decoder-only causal language model.
- Optional OpenAI API call through the Responses API when `OPENAI_API_KEY` is available.

## Professional Improvements
- Uses the same prompt set for all models.
- Tracks latency, output length, lexical diversity, and generation text.
- Keeps OpenAI access optional so the notebook remains runnable without paid credentials.
- Saves a comparison table and markdown report.

## Files
- `code.ipynb`: Complete comparison notebook.
- `output.txt`: Expected output.
- `results/comparison_report.md`: Generated report.
- `results/latency_comparison.png`: Latency chart.

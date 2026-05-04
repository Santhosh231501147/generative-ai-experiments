# EXP 8: Customer Support Fine-Tuning and Deployment

## Aim
Fine-tune a customer support language model and prepare it for deployment through Streamlit or Hugging Face Spaces.

## Dataset
Upload a CSV with these columns:

- `question`
- `answer`

If no file is uploaded, the notebook uses a small sample bank FAQ dataset so the workflow can be demonstrated.

## Professional Improvements
- Uses train/test split with reproducible random state.
- Fine-tunes a sequence-to-sequence model.
- Evaluates generated responses with ROUGE-L and BLEU.
- Saves model artifacts, metrics, and prediction samples.
- Includes a deployable `streamlit_app.py`.

## Files
- `code.ipynb`: Complete training and evaluation notebook.
- `streamlit_app.py`: Streamlit deployment app.
- `requirements.txt`: Deployment dependencies.
- `output.txt`: Expected output.
- `results/eval_metrics.json`: Saved metrics after execution.
- `results/predictions.csv`: Sample predictions after execution.

## Hugging Face Spaces Deployment
Create a Streamlit Space, upload `streamlit_app.py` and `requirements.txt`, then set `MODEL_ID` to your fine-tuned model path or Hugging Face model ID.

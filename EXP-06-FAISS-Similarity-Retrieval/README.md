# EXP 6: Vector Similarity Retrieval with FAISS

## Aim
Build a vector search system that retrieves similar movies or products from high-dimensional embeddings.

## Dataset
Upload a MovieLens or Amazon product CSV in Colab. If no file is uploaded, the notebook uses a small sample catalog so the pipeline still runs.

## Professional Improvements
- Uses transformer embeddings with attention-mask mean pooling.
- Normalizes vectors and uses inner product as cosine similarity.
- Supports search by row ID and by free-text query.
- Saves recommendation outputs and score charts.

## Files
- `code.ipynb`: Complete FAISS retrieval notebook.
- `output.txt`: Expected output.
- `results/recommendations.csv`: Similar item output.
- `results/similarity_scores.png`: Score chart.

# EXP 7: PDF Retrieval-Augmented Generation

## Aim
Integrate a vector database with an LLM to answer questions using evidence retrieved from external PDF documents.

## Dataset
Upload a LinkedIn profile, resume, or research paper PDF in Colab.

## Professional Improvements
- Extracts page-level PDF text.
- Chunks text with overlap and keeps source metadata.
- Builds a FAISS vector index over document chunks.
- Generates answers from retrieved context only.
- Saves retrieved evidence and final answers.

## Files
- `code.ipynb`: Complete PDF RAG notebook.
- `output.txt`: Expected output.
- `results/retrieved_contexts.txt`: Evidence chunks.
- `results/rag_answer.txt`: Generated answer.

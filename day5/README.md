# AI Career Guidance Agent – Day 5: RAG Career Resource Assistant

**Notebook:** `agenticAI_DAY5.ipynb`
**Project:** AI Career Guidance Agent

## What this notebook does
Build a retrieval assistant that answers questions from user-provided career resource PDFs.

## Concepts covered
- PDF text extraction
- chunking
- embeddings
- FAISS similarity search
- grounded answers
- citation snippets.

## Notebook flow
Install pymupdf, sentence-transformers and faiss-cpu; upload a career resource PDF; extract and chunk text; embed chunks; retrieve top matches; answer only from retrieved context.

## Requirements
- Google Colab
- Free [Groq API key](https://console.groq.com) saved as Colab Secret `GROQ_API_KEY`
- Packages: `pymupdf sentence-transformers faiss-cpu openai`

## How to run in Google Colab
1. Upload the notebook to Google Colab.
2. Add `GROQ_API_KEY` in Secrets and enable Notebook access.
3. Run cells from top to bottom.

## Expected output
Ask questions about eligibility, syllabus or application steps contained in the uploaded PDF. It should say when the document does not contain the answer.

## Notes
The quality of answers depends on the uploaded document. Do not upload private personal records.

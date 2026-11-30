# AI Career Guidance Agent – Day 3: Prompt Templates, Chains and Evaluation

**Notebook:** `agenticAI_DAY_3.ipynb`
**Project:** AI Career Guidance Agent

## What this notebook does
Create reusable prompt templates and evaluate career answers with a small test set.

## Concepts covered
- Prompt templates
- structured outputs
- conversation history
- evaluation criteria
- CSV test cases.

## Notebook flow
Install langchain and langchain-groq; load Groq key; create ChatGroq; define career prompt; build a chain; run simple answer checks.

## Requirements
- Google Colab
- Free [Groq API key](https://console.groq.com) saved as Colab Secret `GROQ_API_KEY`
- Packages: `langchain langchain-groq`

## How to run in Google Colab
1. Upload the notebook to Google Colab.
2. Add `GROQ_API_KEY` in Secrets and enable Notebook access.
3. Run cells from top to bottom.

## Expected output
The test runner reports PASS/REVIEW for sample questions about skills, courses and interview preparation.

## Notes
Keyword checks are basic and do not prove that advice is objectively correct.

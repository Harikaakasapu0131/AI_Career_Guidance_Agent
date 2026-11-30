# AI Career Guidance Agent – Day 2: Python Foundations and Chat Memory

**Notebook:** `agenticAI_DAY_2.ipynb`
**Project:** AI Career Guidance Agent

## What this notebook does
Build Python foundations and a multi-turn career chat that remembers recent answers.

## Concepts covered
- Dictionaries
- lists
- JSON
- functions
- type hints
- decorators
- error handling
- conversation history.

## Notebook flow
Install openai; create a career-interest profile dictionary; practise helper functions; add a chat loop with short-term history; test recall.

## Requirements
- Google Colab
- Free [Groq API key](https://console.groq.com) saved as Colab Secret `GROQ_API_KEY`
- Packages: `openai`

## How to run in Google Colab
1. Upload the notebook to Google Colab.
2. Add `GROQ_API_KEY` in Secrets and enable Notebook access.
3. Run cells from top to bottom.

## Expected output
Tell the agent your interests and then ask “What skills did I say I enjoy?” It should use recent chat history.

## Notes
Memory exists only while the notebook runtime is active.

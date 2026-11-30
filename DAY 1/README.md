# AI Career Guidance Agent – Day 1: First LLM Call with Groq

**Notebook:** `agenticAI_Day1.ipynb`
**Project:** AI Career Guidance Agent

## What this notebook does
Connect to Groq and build a career guidance assistant with a clear system prompt.

## Concepts covered
- OpenAI-compatible Groq API
- Colab Secrets
- system prompts
- reusable ask() function
- career guidance boundaries.

## Notebook flow
Install openai; load GROQ_API_KEY from Colab Secrets; create client; define career assistant prompt; ask about interests and skills; test career suggestions.

## Requirements
- Google Colab
- Free [Groq API key](https://console.groq.com) saved as Colab Secret `GROQ_API_KEY`
- Packages: `openai`

## How to run in Google Colab
1. Upload the notebook to Google Colab.
2. Add `GROQ_API_KEY` in Secrets and enable Notebook access.
3. Run cells from top to bottom.

## Expected output
The assistant asks about interests, skills, education level and goals before suggesting possible career paths.

## Notes
Do not treat suggestions as guaranteed outcomes. Verify course eligibility, fees and job-market details independently.

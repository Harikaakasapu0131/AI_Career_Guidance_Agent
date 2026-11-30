# AI Career Guidance Agent – Day 4: Tool-Calling Career Agent

**Notebook:** `agenticAI_DAY4.ipynb`
**Project:** AI Career Guidance Agent

## What this notebook does
Build an agent that selects tools to explore career paths, skills and learning plans.

## Concepts covered
- Tool definitions
- argument schemas
- validation
- tool calling
- agent trace
- human confirmation.

## Notebook flow
Install openai and pydantic; define tools for career pathway lookup from a curated local catalogue, skill-gap analysis and learning-plan creation; allow the model to request tools; display tool results.

## Requirements
- Google Colab
- Free [Groq API key](https://console.groq.com) saved as Colab Secret `GROQ_API_KEY`
- Packages: `openai pydantic`

## How to run in Google Colab
1. Upload the notebook to Google Colab.
2. Add `GROQ_API_KEY` in Secrets and enable Notebook access.
3. Run cells from top to bottom.

## Expected output
Ask “I enjoy problem solving and Python; suggest paths and a 4-week starter plan.” The agent should call relevant tools and explain its suggestions.

## Notes
Use a curated sample catalogue; verify real course and job information from official sources.

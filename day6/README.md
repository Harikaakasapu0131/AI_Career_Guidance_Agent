# AI Career Guidance Agent – Day 6: LangGraph Workflow and Career Chatbot

**Notebook:** `agenticAI_DAY6.ipynb`
**Project:** AI Career Guidance Agent

## What this notebook does
Create a graph-based workflow that routes questions to career guidance tools or direct responses.

## Concepts covered
- LangGraph state
- nodes
- conditional edges
- tool nodes
- message history
- graph visualisation.

## Notebook flow
Install langgraph, langchain-groq and langchain; create a ChatGroq model; define safe career tools; build and compile a graph; test direct and tool-assisted queries.

## Requirements
- Google Colab
- Free [Groq API key](https://console.groq.com) saved as Colab Secret `GROQ_API_KEY`
- Packages: `langgraph langchain langchain-groq`

## How to run in Google Colab
1. Upload the notebook to Google Colab.
2. Add `GROQ_API_KEY` in Secrets and enable Notebook access.
3. Run cells from top to bottom.

## Expected output
A greeting receives a direct response; a request for a skill-gap plan triggers the relevant tool and returns a structured plan.

## Notes
This is an educational prototype, not a professional counselling or recruitment service.

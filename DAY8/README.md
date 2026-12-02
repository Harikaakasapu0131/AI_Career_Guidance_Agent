# AI Career Guidance Agent – Day 8

## Project Overview
The AI Career Guidance Agent helps students explore career opportunities, identify skill gaps, and prepare learning roadmaps using AI agents.

## Features
- Career Research
- Skills Gap Analysis
- Personalized Learning Roadmap
- Specialist AI Agents
- Supervisor-based task routing

## Technologies Used
- Python
- LangChain
- LangChain-Groq
- LangGraph
- ChromaDB
- Groq LLM
- Python-dotenv

## Project Files
- app.py – Main application
- agents.py – Creates specialist AI agents
- team.py – Routes requests to the appropriate agent
- tools.py – Career guidance tools
- requirements.txt – Required Python packages

## How to Run
1. Install packages: `pip install -r requirements.txt`
2. Create a `.env` file and add `GROQ_API_KEY=your_api_key`
3. Run: `python app.py`

## Expected Output
The application provides career research, skill gap analysis, and learning roadmaps based on the student's selected career role.


import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent

from tools import (
    career_research_tool,
    skill_gap_tool,
    learning_roadmap_tool
)

load_dotenv()


def create_specialist_agents():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. Add it to your .env file."
        )

    model = ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0,
        api_key=api_key
    )

    # Career Research Agent
    career_agent = create_agent(
        model=model,
        tools=[career_research_tool],
        system_prompt=(
            "You are a Career Research Agent. "
            "Provide information about career roles, "
            "job responsibilities, and required skills. "
            "Use your career research tool when appropriate."
        )
    )

    # Skills Analysis Agent
    skills_agent = create_agent(
        model=model,
        tools=[skill_gap_tool],
        system_prompt=(
            "You are a Skills Analysis Agent. "
            "Compare the student's current skills with "
            "the skills required for their target career. "
            "Clearly explain strengths and missing skills."
        )
    )

    # Learning Roadmap Agent
    roadmap_agent = create_agent(
        model=model,
        tools=[learning_roadmap_tool],
        system_prompt=(
            "You are a Learning Roadmap Agent. "
            "Create a simple step-by-step learning plan "
            "for the student's selected career."
        )
    )

    return {
        "career": career_agent,
        "skills": skills_agent,
        "roadmap": roadmap_agent
    }

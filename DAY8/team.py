
from agents import create_specialist_agents


def run_career_team(user_request: str, target_role: str, current_skills: str = ""):

    agents = create_specialist_agents()

    request = user_request.lower()

    # Supervisor decides which specialist should handle the request
    if any(word in request for word in ["skill", "gap", "missing", "analyze"]):

        specialist = agents["skills"]

        message = (
            f"Analyze the student's skills for the target role: {target_role}. "
            f"Current skills: {current_skills}. "
            "Identify matching and missing skills."
        )

    elif any(word in request for word in ["roadmap", "learning", "study", "plan"]):

        specialist = agents["roadmap"]

        message = (
            f"Create a learning roadmap for the target role: {target_role}."
        )

    else:

        specialist = agents["career"]

        message = (
            f"Provide career information about {target_role}."
        )

    # Send the request to the selected specialist
    response = specialist.invoke({
        "messages": [
            {"role": "user", "content": message}
        ]
    })

    return response["messages"][-1].content

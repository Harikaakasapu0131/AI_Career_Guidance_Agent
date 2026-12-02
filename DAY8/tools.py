
from langchain.tools import tool


CAREER_SKILLS = {
    "data analyst": [
        "SQL",
        "Spreadsheets",
        "Statistics",
        "Data Visualization"
    ],
    "software developer": [
        "Programming",
        "Data Structures",
        "Git",
        "Testing"
    ],
    "cloud engineer": [
        "Linux",
        "Networking",
        "Cloud Fundamentals",
        "Scripting"
    ],
    "ai/ml engineer": [
        "Python",
        "Mathematics",
        "Machine Learning",
        "Deep Learning"
    ]
}


@tool
def career_research_tool(target_role: str) -> str:
    """Provides basic career information and required skills for a target job role."""
    role = target_role.lower().strip()

    if role not in CAREER_SKILLS:
        return (
            f"Information for {target_role} is not available. "
            f"Available roles: {', '.join(CAREER_SKILLS.keys())}"
        )

    skills = ", ".join(CAREER_SKILLS[role])

    return (
        f"Career Role: {role.title()}\n"
        f"Important Skills: {skills}\n"
        "This role requires continuous learning and practical experience."
    )


@tool
def skill_gap_tool(current_skills: str, target_role: str) -> str:
    """Compares a student's current skills with the skills required for a target career."""
    role = target_role.lower().strip()

    if role not in CAREER_SKILLS:
        return f"Career role '{target_role}' is not available."

    student_skills = {
        skill.strip().lower()
        for skill in current_skills.split(",")
        if skill.strip()
    }

    required_skills = CAREER_SKILLS[role]

    matched = [
        skill for skill in required_skills
        if skill.lower() in student_skills
    ]

    missing = [
        skill for skill in required_skills
        if skill.lower() not in student_skills
    ]

    return (
        f"Target Role: {role.title()}\n"
        f"Skills You Have: {', '.join(matched) if matched else 'None matched'}\n"
        f"Skills to Improve: {', '.join(missing) if missing else 'No major gaps found'}"
    )


@tool
def learning_roadmap_tool(target_role: str) -> str:
    """Creates a simple learning roadmap for a selected career role."""
    role = target_role.lower().strip()

    if role not in CAREER_SKILLS:
        return f"No learning roadmap is available for '{target_role}'."

    skills = CAREER_SKILLS[role]

    roadmap = "\n".join(
        f"Step {index}: Learn and practise {skill}"
        for index, skill in enumerate(skills, start=1)
    )

    return (
        f"Learning Roadmap for {role.title()}:\n"
        f"{roadmap}\n"
        "Final Step: Complete a practical project and build a portfolio."
    )

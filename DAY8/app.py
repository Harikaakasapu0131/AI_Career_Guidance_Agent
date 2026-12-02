
from team import run_career_team


def main():

    print("\n====================================")
    print("       AI CAREER GUIDANCE AGENT")
    print("====================================")

    student_name = input("\nEnter your name: ")

    target_role = input(
        "Enter your target career role "
        "(Data Analyst / Software Developer / Cloud Engineer / AI/ML Engineer): "
    )

    current_skills = input(
        "Enter your current skills (comma separated): "
    )

    print("\nWhat would you like help with?")
    print("1. Career Research")
    print("2. Skills Gap Analysis")
    print("3. Learning Roadmap")

    choice = input("\nEnter your choice (1/2/3): ")

    if choice == "1":
        request = "Give me career research and information."

    elif choice == "2":
        request = "Analyze my skills and identify my skill gaps."

    elif choice == "3":
        request = "Create a learning roadmap for my career."

    else:
        print("Invalid choice. Please run the application again.")
        return

    print("\nSupervisor is assigning your request to a specialist agent...")

    try:
        result = run_career_team(
            user_request=request,
            target_role=target_role,
            current_skills=current_skills
        )

        print(f"\nCareer Guidance Report for {student_name}")
        print("------------------------------------")
        print(result)

    except Exception as error:
        print(f"\nAn error occurred: {error}")


if __name__ == "__main__":
    main()

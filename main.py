from agent import run_agent
from planner import generate_plan


def main():

    print("=" * 50)
    print("FlightOps - AI Operations Officer")
    print("=" * 50)

    while True:
        

        question = input(
            "\nEnter your question (or 'exit'): "
        )

        if question.strip().lower() == "exit":
            print("Exiting FlightOps.")
            break

        if not question.strip():
            continue

        try:
            #Step 1 : Generate the plan
            plan = generate_plan(question)

            # Step 2: Display the goal and plan
            print("\n--- Goal and Plan --- \n")
            print(plan)

            #Step 3: Run the agent
            print("\n --- Agent Execution ---\n")
            answer = run_agent(question)

            print("\nFlightOps Answer:")
            print(answer)

        except Exception as e:
            print(f"\nAgent error: {e}")


if __name__ == "__main__":
    main()
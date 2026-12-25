from agent import run_agent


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
            answer = run_agent(question)

            print("\nFlightOps:")
            print(answer)

        except Exception as e:
            print(f"\nAgent error: {e}")


if __name__ == "__main__":
    main()
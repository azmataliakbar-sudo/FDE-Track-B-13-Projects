def agent_loop():
    goal = input("What should the agent do? ")

    while True:
        print(f"\nAgent is working on: {goal}")

        result = input("Is the task complete? (yes/no): ").lower()

        if result == "yes":
            print("Agent: Task completed.")
            break

        print("Agent: I will continue working...")


if __name__ == "__main__":
    agent_loop()
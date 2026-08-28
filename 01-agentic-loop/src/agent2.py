def think(goal):
    print(f"Agent is thinking about: {goal}")
    return "continue"


def act(goal):
    print(f"Agent is acting on: {goal}")


def agent_loop():
    goal = input("What should the agent do? ")

    while True:
        decision = think(goal)

        if decision == "continue":
            act(goal)

        result = input("Is the task complete? (yes/no): ").lower()

        if result == "yes":
            print("Agent: Task completed.")
            break

        print("Agent: Continuing loop...")


if __name__ == "__main__":
    agent_loop()
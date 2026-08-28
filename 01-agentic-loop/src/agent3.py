def think(goal, state):
    print(f"Agent is thinking about: {goal}")
    print(f"Current state: {state}")
    return "continue"


def act(goal, state):
    state["attempts"] += 1
    print(f"Agent is acting on: {goal}")
    print(f"Attempt number: {state['attempts']}")


def agent_loop():
    goal = input("What should the agent do? ")

    state = {
        "attempts": 0,
        "completed": False
    }

    while not state["completed"]:
        decision = think(goal, state)

        if decision == "continue":
            act(goal, state)

        result = input("Is the task complete? (yes/no): ").lower()

        if result == "yes":
            state["completed"] = True
            print("Agent: Task completed.")
        else:
            print("Agent: Continuing loop...")


if __name__ == "__main__":
    agent_loop()
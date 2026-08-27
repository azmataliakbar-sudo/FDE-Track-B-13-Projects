from datetime import datetime


def get_current_time():
    """Tool: returns the current time."""
    return datetime.now().strftime("%H:%M:%S")


def think(goal, state):
    print(f"\nAgent is thinking about: {goal}")
    print(f"Current state: {state}")

    if "time" in goal.lower():
        return "use_time_tool"

    return "continue"


def act(decision, state):
    state["attempts"] += 1

    if decision == "use_time_tool":
        current_time = get_current_time()
        state["last_result"] = current_time
        print(f"Tool result: Current time is {current_time}")
    else:
        print("Agent: No tool needed.")


def agent_loop():
    goal = input("What should the agent do? ")

    state = {
        "attempts": 0,
        "last_result": None,
        "completed": False
    }

    while not state["completed"]:
        decision = think(goal, state)
        act(decision, state)

        result = input("Is the task complete? (yes/no): ").lower()

        if result == "yes":
            state["completed"] = True
            print(f"\nAgent: Task completed.")
            print(f"Final state: {state}")
        else:
            print("Agent: Continuing loop...")


if __name__ == "__main__":
    agent_loop()
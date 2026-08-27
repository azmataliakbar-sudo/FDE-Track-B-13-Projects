from datetime import datetime


def get_current_time():
    """Tool: returns the current time."""
    return datetime.now().strftime("%H:%M:%S")


def think(goal):
    print(f"Agent is thinking about: {goal}")
    return "use_tool"


def act(decision):
    if decision == "use_tool":
        current_time = get_current_time()
        print(f"Tool result: Current time is {current_time}")


def agent_loop():
    goal = input("What should the agent do? ")

    decision = think(goal)
    act(decision)

    print("Agent: Task completed.")


if __name__ == "__main__":
    agent_loop()
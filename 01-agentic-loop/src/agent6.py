from datetime import datetime
from state import AgentState


def get_current_time():
    """Tool: returns the current time."""
    return datetime.now().strftime("%H:%M:%S")


def think(goal, state):
    print(f"\nAgent is thinking about: {goal}")
    print(f"Current state: {state.show()}")

    if "time" in goal.lower():
        return "use_time_tool"

    return "continue"


def act(decision, state):
    state.record_attempt()

    if decision == "use_time_tool":
        current_time = get_current_time()
        state.record_result(current_time)
        print(f"Tool result: Current time is {current_time}")
    else:
        print("Agent: No tool needed.")


def agent_loop():
    goal = input("What should the agent do? ")

    state = AgentState()

    while not state.completed:
        decision = think(goal, state)
        act(decision, state)

        result = input("Is the task complete? (yes/no): ").lower()

        if result == "yes":
            state.complete()
            print("\nAgent: Task completed.")
            print(f"Final state: {state.show()}")
        else:
            print("Agent: Continuing loop...")


if __name__ == "__main__":
    agent_loop()
content = """# 01-Agentic-Loop

## Project Purpose

This project is a step-by-step learning project for understanding the fundamental structure of an **Agentic Loop**.

The project starts with a very simple loop and gradually adds:

1. Basic looping
2. Think → Act → Check
3. State management
4. Tool usage
5. State + Tool + Loop
6. Separation of agent logic and state
7. Automated testing with pytest

The main idea is to understand how an agent can:

```text
Receive a goal
    ↓
Think
    ↓
Decide what to do
    ↓
Act / use a tool
    ↓
Update state
    ↓
Check the result
    ↓
Continue the loop OR stop
    ↓
Evaluate with tests

This project is intentionally simple. It is a foundation for later FDE concepts such as harnesses, evaluation, golden sets, baselines, drift detection, and reliable agent deployment.

Project File Structure
01-agentic-loop/
│
├── docs/
│   └── Documentation folder for future project documentation
│
├── src/
│   ├── __init__.py
│   ├── agent.py
│   ├── agent2.py
│   ├── agent3.py
│   ├── agent4.py
│   ├── agent5.py
│   ├── agent6.py
│   └── state.py
│
├── tests/
│   ├── test_agent.py
│   └── test_state.py
│
├── README.md
├── requirements.txt
└── pytest.ini
Purpose of Each File
src/agent.py

Purpose: First and simplest version of the agent.

It demonstrates the basic idea of:

Goal
 ↓
Work
 ↓
Check
 ↓
Loop or Stop

The user provides a goal and the program repeatedly asks whether the task is complete.

Run
python src\\agent.py
src/agent2.py

Purpose: Introduces explicit agent phases.

It separates the loop into:

THINK
  ↓
ACT
  ↓
CHECK
  ↓
LOOP / STOP

The functions are:

think()
act()
agent_loop()
Run
python src\\agent2.py
Test performed

Goal:

Learn Python

The agent was tested with:

no
yes

Result:

Agent is thinking about: Learn Python
Agent is acting on: Learn Python
Agent: Continuing loop...
Agent: Task completed.
src/agent3.py

Purpose: Introduces state.

The agent now remembers information during the loop.

State contains:

attempts
completed

The loop becomes:

THINK
  ↓
ACT
  ↓
UPDATE STATE
  ↓
CHECK
  ↓
LOOP / STOP
Run
python src\\agent3.py
Test performed

The agent was run with:

Learn Python

The agent completed two attempts.

Observed result:

Attempt number: 1
Attempt number: 2
Agent: Task completed.

This demonstrated that state survives between loop iterations.

src/agent4.py

Purpose: Introduces a tool.

The agent can call a separate function:

get_current_time()

The architecture becomes:

Goal
 ↓
THINK
 ↓
DECISION
 ↓
TOOL
 ↓
TOOL RESULT
 ↓
COMPLETE
Run
python src\\agent4.py
Test performed

Input:

Tell me the current time

Observed result:

Agent is thinking about: Tell me the current time
Tool result: Current time is 00:02:35
Agent: Task completed.

The exact time changes whenever the program is run.

src/agent5.py

Purpose: Combines the major concepts learned so far.

It contains:

Goal
Thinking
Decision
Tool
State
Loop
Completion check

The complete flow is:

THINK
  ↓
DECIDE
  ↓
TOOL
  ↓
UPDATE STATE
  ↓
CHECK
  ↓
LOOP
Run
python src\\agent5.py
Test performed

Input:

Tell me the current time

The agent was allowed to continue once and then complete.

Observed behavior:

Attempt 1 → Tool result
     ↓
no
     ↓
Attempt 2 → Tool result
     ↓
yes
     ↓
completed = True

Final state from the successful test:

{
    'attempts': 2,
    'last_result': '00:06:58',
    'completed': True
}

The exact time values naturally change on every run.

src/state.py

Purpose: Separates state management from the agent logic.

It defines the AgentState class.

The state contains:

attempts
last_result
completed

It provides methods for:

Recording an attempt
Recording a result
Marking the task complete
Displaying the current state

This separation makes the project easier to extend and test.

src/agent6.py

Purpose: Uses the separate AgentState class from state.py.

Architecture:

agent6.py
    │
    └── AgentState
            │
            └── state.py

The agent no longer manages its state as a raw dictionary.

Instead:

Agent
 ↓
AgentState
 ↓
State methods
 ↓
Updated state
Run
python src\\agent6.py
Test performed

Input:

Tell me the current time

Then:

no
yes

Observed result:

Attempt 1
Tool result: Current time is 00:21:48

Attempt 2
Tool result: Current time is 00:21:56

Agent: Task completed.

Final state:

{
    'attempts': 2,
    'last_result': '00:21:56',
    'completed': True
}
src/__init__.py

Purpose: Marks src as a Python package and provides a clean package structure.

It is currently intentionally empty.

Testing Files
tests/test_agent.py

Purpose: Tests the expected state behavior used by the initial agent examples.

It contains 3 tests.

Tests
test_initial_state
test_state_after_tool
test_completed_state
tests/test_state.py

Purpose: Tests the actual AgentState class from src/state.py.

It contains 5 tests.

The tests verify:

Initial state
Record attempts
Record result
Complete state
Show final state
Pytest Configuration
pytest.ini

The project uses pytest configuration so that the project can organize Python code under src.

Current configuration:

[pytest]
pythonpath = src

This allows pytest to find modules located inside the src directory.

requirements.txt

Purpose: Stores Python package dependencies for the project.

At this stage the file started empty.

pytest was installed separately for automated testing.

Check installed pytest:

python -m pytest --version
Python Environment

The project was developed and tested using:

Python 3.14.4
pip 26.2.1
pytest 9.1.1

Verify Python:

python --version

Verify pip:

python -m pip --version

Verify pytest:

python -m pytest --version
Installation Commands

From the project root:

cd C:\\Projects\\FDE-Track-B\\01-agentic-loop

Install requirements:

python -m pip install -r requirements.txt

Install pytest:

python -m pip install pytest
Running Each Agent Version
Version 1
python src\\agent.py
Version 2
python src\\agent2.py
Version 3
python src\\agent3.py
Version 4
python src\\agent4.py
Version 5
python src\\agent5.py
Version 6
python src\\agent6.py
Running the Tests

Run all tests:

python -m pytest

The final successful test run produced:

================================================= test session starts =================================================
platform win32 -- Python 3.14.4, pytest-9.1.1, pluggy-1.6.0
rootdir: C:\\Projects\\FDE-Track-B\\01-agentic-loop
plugins: anyio-4.13.0
collected 8 items

tests\\test_agent.py ...                                      [ 37%]
tests\\test_state.py .....                                    [100%]

================================================== 8 passed in 0.05s ==================================================
Final Test Result
8 tests collected
8 tests passed
0 tests failed

Therefore:

TEST STATUS: PASS
Agentic Loop Concepts Learned
1. Goal

The agent first receives a goal.

Example:

Tell me the current time
2. Think

The agent decides what should happen next.

Goal
 ↓
Think
3. Decide

The agent chooses an action.

Example:

use_time_tool
4. Tool

The agent can call an external function/tool.

Example:

get_current_time()
5. Tool Result

The tool returns information to the agent.

Example:

00:21:48
6. State

The agent records what happened.

Example:

attempts = 1
last_result = "00:21:48"
completed = False
7. Check

The agent determines whether the task is complete.

Complete?
 ├── No → Continue
 └── Yes → Stop
8. Loop

If the task is not complete, the agent repeats the process.

THINK
 ↓
ACT
 ↓
STATE
 ↓
CHECK
 ↓
LOOP
9. Evaluation

Tests verify that the software behaves as expected.

Agent
 ↓
Run
 ↓
Evaluate
 ↓
PASS / FAIL
Complete Learning Progression

The six agent versions show the evolution of the system:

agent.py
    ↓
Basic Loop

agent2.py
    ↓
Think → Act → Check

agent3.py
    ↓
+ State

agent4.py
    ↓
+ Tool

agent5.py
    ↓
State + Tool + Decision + Loop

agent6.py
    ↓
Separate State Module

tests/
    ↓
Automated Evaluation
Final Architecture

At the end of Project 1, the conceptual architecture is:

                    ┌──────────────┐
                    │     GOAL     │
                    └──────┬───────┘
                           ↓
                    ┌──────────────┐
                    │     THINK    │
                    └──────┬───────┘
                           ↓
                    ┌──────────────┐
                    │    DECIDE    │
                    └──────┬───────┘
                           ↓
                    ┌──────────────┐
                    │     TOOL     │
                    └──────┬───────┘
                           ↓
                    ┌──────────────┐
                    │ TOOL RESULT  │
                    └──────┬───────┘
                           ↓
                    ┌──────────────┐
                    │    STATE     │
                    └──────┬───────┘
                           ↓
                    ┌──────────────┐
                    │    CHECK     │
                    └──────┬───────┘
                           ↓
                    ┌──────────────┐
                    │   COMPLETE?  │
                    └──────┬───────┘
                       NO  │  YES
                           │
                    ┌──────┘
                    ↓
                 LOOP AGAIN

                           YES
                            ↓
                          STOP
Project Completion Status
Project 1 — Agentic Loop
Code                    ✅
Agent loop              ✅
Think / Act             ✅
State                   ✅
Tool                    ✅
Separate state module   ✅
Automated tests         ✅
8/8 tests passing       ✅
Documentation           ✅

Status: COMPLETE

What This Project Prepares For

This project provides the foundation for the next stage of FDE engineering.

The next concepts can build on this foundation:

Agentic Loop
     ↓
Harness
     ↓
Golden Set
     ↓
Baseline
     ↓
Evaluation
     ↓
Failure Detection
     ↓
Drift
     ↓
Reliable Deployment

The key lesson is:

An agent is not just an AI model. A useful agentic system needs a loop, state, tools, evaluation, and controls around the agent.
"""

path.write_text(content, encoding="utf-8")
print(f"README created successfully: {path}")
print(f"Size: {path.stat().st_size} bytes")
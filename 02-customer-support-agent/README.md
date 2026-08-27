# Customer Support Agent

## Project 2 — FDE Track B

This project builds a customer-support agent step by step.

The goal is not simply to create one working Python program.

The goal is to understand how an agent evolves from a simple
response program into a more reliable system with:

- conversation loops
- issue classification
- confidence
- action selection
- tools
- state
- conversation history
- customer context
- input validation
- clarification
- clarification limits
- safety guardrails
- human escalation
- error handling
- logging
- automated testing

---

# What We Learn From the 17 Agent Files

The 17 files represent the development journey of the support agent.

Each file adds one important capability.

```text
agent.py
   ↓
Basic customer support response

agent2.py
   ↓
Issue classification

agent3.py
   ↓
Conversation loop

agent4.py
   ↓
Action selection

agent5.py
   ↓
Tool execution

agent6.py
   ↓
State

agent7.py
   ↓
Conversation history

agent8.py
   ↓
Customer profile / context

agent9.py
   ↓
Safe handling of unsupported requests

agent10.py
   ↓
Input validation

agent11.py
   ↓
Confidence

agent12.py
   ↓
Clarification

agent13.py
   ↓
Clarification limit

agent14.py
   ↓
Safety guardrail

agent15.py
   ↓
Safety + separate safety confidence

agent16.py
   ↓
Tool failure + logging

agent17.py
   ↓
Final integrated support agent

The final agent follows this general architecture:

Customer Input
      ↓
Input Validation
      ↓
Safety Check
      ↓
Issue Classification
      ↓
Confidence
      ↓
Action Selection
      ↓
 ┌───────────────┬────────────────┐
 ↓               ↓                ↓
Tool           Clarify        Human Support
 ↓               ↓                ↓
Result       Ask Again          Escalate
 ↓
History
 ↓
Logging

A major lesson is:

A tool can fail without the entire agent failing.

Another important lesson is:

Classification confidence and safety-rule confidence are different concepts.

Project Structure
02-customer-support-agent
│
├── src
│   ├── agent.py
│   ├── agent2.py
│   ├── agent3.py
│   ├── agent4.py
│   ├── agent5.py
│   ├── agent6.py
│   ├── agent7.py
│   ├── agent8.py
│   ├── agent9.py
│   ├── agent10.py
│   ├── agent11.py
│   ├── agent12.py
│   ├── agent13.py
│   ├── agent14.py
│   ├── agent15.py
│   ├── agent16.py
│   └── agent17.py
│
├── tests
│   └── test_agent.py
│
├── support_agent.log
└── README.md
Agent 1 — agent.py
Purpose

The first version is a very simple customer-support agent.

It receives one customer request and produces a basic response.

What We Learn
Basic Python program structure
Customer input
Agent response
Simple support workflow
Test Command
python src\agent.py
Test Input
My order has not arrived yet.
Expected Result
Customer Support Agent
----------------------
Customer: My order has not arrived yet.

Agent: I received your message: My order has not arrived yet.
Agent: Thank you for contacting support.
Agent: A support representative will review your request.
Agent 2 — agent2.py
Purpose

Adds issue classification.

The agent identifies the type of customer problem.

What We Learn

The agent can classify requests into:

delivery
order_issue
refund
account
Test Command

Run the program separately for each case:

python src\agent2.py
Test 1 — Delivery

Input:

My order has not arrived yet.

Expected classification:

delivery
Test 2 — Wrong Item

Input:

I received the wrong product.

Expected classification:

order_issue
Test 3 — Refund

Input:

I want a refund.

Expected classification:

refund
Test 4 — Account

Input:

I cannot login to my account.

Expected classification:

account
Actual Test Result

All four classifications worked correctly.

Agent 3 — agent3.py
Purpose

Adds a continuous conversation loop.

The customer can send multiple requests during one session.

What We Learn
while loop
Multiple customer messages
exit command
Continuous agent interaction
Test Command
python src\agent3.py
Test Inputs
My order has not arrived yet.
I want a refund.
I cannot login to my account.
I received the wrong product.
exit
Expected Result

The agent should classify each request and continue the conversation until:

Customer: exit

Agent: Goodbye!
Actual Result

The conversation loop worked correctly.

Agent 4 — agent4.py
Purpose

Adds action selection.

The agent does not only classify the issue.

It decides what action should be taken.

What We Learn
Issue
  ↓
Action

Examples:

delivery → check_delivery
order_issue → check_order
refund → review_refund
account → account_help
general → human_support
Test Command
python src\agent4.py
Test Inputs
My order has not arrived yet.
I received the wrong product.
I want a refund.
I cannot login to my account.
exit
Expected Result

Examples:

Issue classified as: delivery
Action selected: check_delivery
Issue classified as: refund
Action selected: review_refund

The agent continues until exit.

Agent 5 — agent5.py
Purpose

Adds tools to the agent.

The agent can now obtain information instead of only selecting an action.

What We Learn
Agent
  ↓
Action
  ↓
Tool
  ↓
Tool Result
Test Command
python src\agent5.py
Test Inputs
My order has not arrived yet.
I received the wrong product.
I want a refund.
I cannot login to my account.
exit
Expected Tool Results

Delivery:

Order #1001 is in transit and expected to arrive tomorrow.

Order:

Order #1001 contains 1 item: Wireless Headphones.

Refund:

Refund request received. It is currently under review.

Account:

Account recovery instructions are available.
Actual Result

All four tool paths worked.

Agent 6 — agent6.py
Purpose

Adds explicit agent state.

What We Learn

The agent can remember its current processing state:

attempts
last_issue
last_action
last_result
Test Command
python src\agent6.py
Test Input
My order has not arrived yet.

Then:

I want a refund.

Then:

I cannot login to my account.

Then:

exit
Expected Result

The agent displays state information such as:

Current state:
{
    'messages': 1,
    'last_issue': 'delivery',
    'last_action': 'check_delivery',
    'last_result': '...'
}

At the end it displays the final state.

Actual Result

State tracking worked correctly.

Agent 7 — agent7.py
Purpose

Adds conversation history.

What We Learn

The agent can store previous interactions and display them using:

history
Test Command
python src\agent7.py
Test Inputs
My order has not arrived yet.
I want a refund.
history
exit
Expected Result

The agent displays:

Conversation history:

Interaction 1
Customer: My order has not arrived yet.
Issue: delivery
Action: check_delivery
Result: ...

Interaction 2
Customer: I want a refund.
Issue: refund
Action: review_refund
Result: ...
Actual Result

Conversation history worked correctly.

Agent 8 — agent8.py
Purpose

Adds customer profile/context.

What We Learn

The agent now knows basic customer information:

Name: Ali
Order ID: 1001
Email: ali@example.com

It also supports:

profile
history
exit
Test Command
python src\agent8.py
Test Inputs
profile
My order has not arrived yet.
I want a refund.
history
exit
Expected Result

The agent displays customer information and uses the order ID in tool results.

Agent 9 — agent9.py
Purpose

Adds safe handling for requests that should not be automatically resolved.

What We Learn

The agent can escalate unsupported or sensitive situations.

Example:

I have a legal complaint about your company.
Test Command
python src\agent9.py
Expected Result
Agent: Issue classified as: general
Agent: Action selected: human_support

Agent: I am unable to safely resolve this request automatically.
Agent: I will escalate your request to a human support representative.
Important Concept
Unsupported / unsafe request
          ↓
Human escalation
Agent 10 — agent10.py
Purpose

Adds input validation.

What We Learn

Invalid or unclear input should not crash the agent.

For example:

hi

produces:

Agent: Please provide a little more detail.

The agent then waits for another request.

Test Command
python src\agent10.py
Test Inputs
hi
My order has not arrived yet.
I have a legal complaint about your company.
exit
Expected Result

For unclear input:

Agent: Please provide a little more detail.

For a normal request:

Issue classified as: delivery

For a sensitive request:

I will escalate this request to a human support representative.
Agent 11 — agent11.py
Purpose

Adds confidence scores to classification.

What We Learn

The agent can indicate how confident it is about classification.

Examples:

delivery → 0.95
refund → 0.95
account → 0.90
general → 0.20
Test Command
python src\agent11.py
Test Inputs
My order has not arrived yet.
I have a legal complaint about your company.
history
exit
Expected Result

Normal request:

Agent: Issue classified as: delivery
Agent: Confidence: 0.95

Unclear/general request:

Agent: Issue classified as: general
Agent: Confidence: 0.20

Sensitive request:

Agent: Issue classified as: general
Agent: Confidence: 0.20

The low confidence leads toward clarification/escalation.

Agent 12 — agent12.py
Purpose

Adds clarification.

What We Learn

When confidence is below the required threshold, the agent asks the customer for more information.

Test Command
python src\agent12.py
Test Inputs
My order has not arrived yet.
I have a problem.
I want a refund.
exit
Expected Result

For:

I have a problem.

the agent should produce:

Agent: Issue classified as: general
Agent: Confidence: 0.20
Agent: Action selected: clarify

Agent: I need a little more information before I can help.
Agent: Could you please explain what is wrong with your request?
Agent 13 — agent13.py
Purpose

Adds a clarification limit.

The agent should not ask the customer for clarification forever.

What We Learn
Low confidence
      ↓
Clarify
      ↓
Clarify again
      ↓
Maximum reached
      ↓
Human escalation
Test Command
python src\agent13.py
Test Inputs
I have a problem.
Something is wrong.
I don't know.
exit
Expected Result
Clarification attempt 1 of 2.

Then:

Clarification attempt 2 of 2.

Then:

Agent: I still cannot confidently identify your request.
Agent: I will escalate this to human support.
Actual Result

The clarification limit and escalation worked correctly.

Agent 14 — agent14.py
Purpose

Adds an explicit safety guardrail.

What We Learn

Some requests should bypass normal automated handling.

Example:

I have a legal complaint about your company.
Test Command
python src\agent14.py
Expected Result
Agent: Safety rule triggered.
Agent: This request requires human support.
Agent: I will escalate this request to a human representative.

The interaction is recorded as:

Issue: sensitive
Confidence: 1.00
Action: human_support
Agent 15 — agent15.py
Purpose

Separates normal classification confidence from safety-rule confidence.

What We Learn

These are different concepts.

Normal classification:

Confidence: 0.20

means:

The agent is uncertain about the issue classification.

Safety:

Safety confidence: 1.00

means:

The safety rule matched.

Test Command
python src\agent15.py
Test Inputs
My order has not arrived yet.
I want a refund.
I have a problem.
I have a legal complaint about your company.
exit
Expected Result

Normal request:

Issue classified as: delivery
Confidence: 0.95

Low-confidence request:

Issue classified as: general
Confidence: 0.20
Action selected: clarify

Safety request:

Agent: Safety rule triggered.
Agent: Safety confidence: 1.00
Agent: This request requires human support.
Agent: I will escalate this request to a human representative.
Important Lesson

Do not confuse:

Classification confidence

with:

Safety-rule confidence
Agent 16 — agent16.py
Purpose

Adds error handling and logging.

What We Learn

A tool can fail without crashing the whole agent.

The flow becomes:

Tool
 ↓
Failure
 ↓
Catch error
 ↓
Log error
 ↓
Continue safely
 ↓
Human escalation
Test Command
python src\agent16.py
Test 1 — Successful Tool

Input:

My order has not arrived yet.

Expected:

Action selected: check_delivery
Tool result: Order #1001 is in transit and expected to arrive tomorrow.
Test 2 — Simulated Tool Failure

Input:

I received the wrong product.

In agent16.py, the check_order tool failure was intentionally simulated.

Expected:

Agent: I am unable to access the required support system right now.
Agent: I will escalate this request to human support.

The important point is:

The agent does not crash.

Test 3 — Check Log

After exiting:

Get-Content support_agent.log

Expected log information includes:

ERROR - Tool failure | action=check_order
ERROR - Action failed and was escalated: check_order
Important Lesson
Tool failure ≠ Agent failure

The tool failed, but the support process continued safely.

Agent 17 — agent17.py
Purpose

This is the final integrated version.

It combines the important capabilities learned throughout the project.

What We Learn

The final agent contains:

Input validation
Safety guardrails
Issue classification
Confidence
Action selection
Tools
Error handling
Customer profile
Conversation history
Clarification
Clarification limit
Human escalation
Logging
Test Command
python src\agent17.py
Recommended Manual Test

Run these inputs in one session:

My order has not arrived yet.
I received the wrong product.
I want a refund.
I cannot login to my account.
I have a problem.
I have a legal complaint about your company.
history
exit
Expected Results
Delivery
Issue classified as: delivery
Confidence: 0.95
Action selected: check_delivery
Tool result: Order #1001 is in transit and expected to arrive tomorrow.
Wrong Product
Issue classified as: order_issue
Confidence: 0.95
Action selected: check_order
Tool result: Order #1001 contains 1 item: Wireless Headphones.
Refund
Issue classified as: refund
Confidence: 0.95
Action selected: review_refund
Tool result: Refund request for order #1001 is currently under review.
Account
Issue classified as: account
Confidence: 0.90
Action selected: account_help
Tool result: Account recovery instructions are available for ali@example.com.
Low Confidence
Issue classified as: general
Confidence: 0.20
Action selected: clarify
Safety Guardrail
Safety rule triggered.
Safety confidence: 1.00
This request requires human support.
History

The agent should display all completed interactions.

Exit
Agent: Goodbye!
Automated Tests

The project contains:

tests\test_agent.py
Test Command

Run from the project root:

python -m pytest
Actual Test Result
================================================= test session starts =================================================
platform win32 -- Python 3.14.4
rootdir: C:\Projects\FDE-Track-B\02-customer-support-agent

collected 14 items

tests\test_agent.py .............. [100%]

================================================= 14 passed in 0.06s ==================================================
Final Automated Test Status
14 tests
14 passed
0 failed

Result:

PASS
What the Final Project Demonstrates

The project demonstrates the evolution from a simple program into an agentic workflow.

Input
 ↓
Validation
 ↓
Safety
 ↓
Classification
 ↓
Confidence
 ↓
Decision
 ↓
Tool
 ↓
Result
 ↓
State / History
 ↓
Logging
 ↓
Continue or Escalate

The project also demonstrates several important engineering principles:

1. Confidence-aware decisions

Low confidence should not automatically produce a confident answer.

confidence < 0.70
        ↓
clarify
2. Safety before automation

Sensitive requests can bypass normal automated processing.

Safety rule
    ↓
Human support
3. Bounded clarification

The agent should not remain trapped in an endless clarification loop.

Maximum attempts = 2
4. Graceful failure

A failed tool should not necessarily crash the whole agent.

Tool failure
    ↓
Error handling
    ↓
Logging
    ↓
Human escalation
5. State and history

The agent maintains useful information about previous interactions.

6. Automated verification

Manual testing demonstrates behavior.

Automated tests verify important functions repeatedly.

Final Project Status
Project 2 — Customer Support Agent
Development:       COMPLETE
Manual testing:    COMPLETE
Automated testing: COMPLETE
Pytest:             14 passed
Final agent:        agent17.py

Status:

COMPLETE

That README gives you a **full learning record**, including the progression through all 17 files and the testing method/results for each stage.
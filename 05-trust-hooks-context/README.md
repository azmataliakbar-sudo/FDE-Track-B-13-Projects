# Project 5 — Trust, Hooks, Sessions & Context

## Overview

This project demonstrates the Week 5 architect concepts from the Forward Deployed Engineer Training — Track B syllabus.

The demo focuses on building a governed customer-support agent where required business behavior is enforced by code and hooks rather than prompt instructions alone.

## Concepts Demonstrated

* PreToolUse enforcement
* PostToolUse validation
* Permission and business-rule protection
* Human escalation
* Persistent case facts
* Session resume
* Session fork
* Structured errors
* Partial and governed behavior

## Core Governance Rule

Required business behavior must be enforced programmatically.

The agent must not rely on prompt wording alone for important business invariants such as refund limits or mandatory human escalation.

## Demo Scenarios

### 1. Valid Refund

A refund within the automatic refund limit is allowed.

The demo shows:

* PreToolUse validation
* Tool execution
* PostToolUse validation
* Successful refund result

### 2. Refund Above Limit

A refund exceeding the automatic refund limit is blocked by the governance layer before the tool can complete the operation.

### 3. Human Escalation

The demo escalates a customer case when the customer explicitly requests a human.

### 4. Persistent Case Context

Important case facts are preserved, including:

* Customer information
* Customer ID
* Order ID
* Issue
* Refund requested
* Refund approved
* Escalation status
* Case notes

### 5. Session Resume and Fork

The demo shows:

* Resuming an existing session with its case facts
* Forking a session into a separate session

## Run

From the project directory:

```powershell
python .\trust_hooks_demo.py
```

## Expected Result

The program should demonstrate:

```text
✅ PreToolUse enforcement demonstrated
✅ PostToolUse validation demonstrated
✅ Permission/business-rule protection demonstrated
✅ Human escalation demonstrated
✅ Persistent case facts demonstrated
✅ Session resume demonstrated
✅ Session fork demonstrated
✅ Structured errors demonstrated
```

It should also demonstrate that a refund above the configured automatic limit is blocked and that the customer case can be escalated to human support.

## Project Structure

```text
05-trust-hooks-context/
├── .gitignore
├── README.md
└── trust_hooks_demo.py
```

## Training Alignment

This project corresponds to:

**Week 5 — Claude Agent SDK III: Trust, Hooks, Sessions, and Context**

Key architectural principles demonstrated:

* Required behavior → deterministic enforcement
* Expensive or sensitive actions → explicit governance
* Human requests → explicit escalation
* Important case information → persistent context
* Session continuation → resume/fork rather than losing context
* Tool failures → structured error handling

## Verification

The implementation is intentionally a practical local demonstration. It models the architectural behavior without requiring a live Claude API or external service.

The goal is to demonstrate the reasoning and enforcement patterns required for a governed customer-support agent.


## RUN COMMAND
python .\trust_hooks_demo.py
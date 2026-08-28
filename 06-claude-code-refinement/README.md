# Project 6 — Claude Code Refinement

**Track:** FDE Training — Track B
**Project:** 06-claude-code-refinement
**Purpose:** Demonstrate Claude Code refinement concepts manually without using Claude Code, OpenCode, or another coding-agent CLI.

---

## 1. Project Purpose

This project studies how an AI coding agent can produce better and more reliable results through structured refinement.

The assignment's Week 6 focus is:

* Direct execution versus Plan Mode
* 2–4 targeted examples
* Test-driven iteration using concrete failures
* Interview pattern before building in an unfamiliar domain
* Interacting issues handled together
* Independent issues handled separately
* Large-codebase exploration
* Explore subagent concept
* Scratchpad/context management
* Before/after comparison

### Important Implementation Decision

We are **not using Claude Code or OpenCode for this project**.

Instead, ChatGPT will manually perform the equivalent architectural reasoning, planning, exploration, refinement, implementation, and testing.

We will clearly distinguish:

**What Claude Code would normally do**

from

**What we manually perform in this project.**

We will not claim that Claude Code executed our work.

---

# 2. Assignment Principle

The main lesson is not memorizing a particular CLI command.

The architectural principle is:

> Choose the appropriate level of planning, context, examples, testing, and refinement according to the complexity and uncertainty of the task.

### Direct execution

Use direct execution when the task is:

* small
* well understood
* isolated
* low risk

### Planning first

Use planning when the task is:

* architectural
* multi-file
* uncertain
* involving multiple possible approaches
* higher risk

### Refinement

When the first result is unreliable:

1. Observe the concrete failure.
2. Identify the root cause.
3. Improve the instructions, examples, tests, or context.
4. Run the task again.
5. Compare the result.

---

# 3. Project Experiments

We will demonstrate the required refinement techniques through controlled experiments.

## Experiment 1 — Vague Instructions vs Better Instructions

### Baseline

Start with vague instructions and observe the resulting implementation.

### Refined

Improve the instructions by adding:

* explicit requirements
* constraints
* expected behaviour
* examples where useful
* testing criteria

### Goal

Compare the baseline and refined results and identify why the refined approach is more reliable.

---

## Experiment 2 — Direct Execution vs Planning

Compare:

**Small, clear task**
→ direct execution

with:

**Complex or uncertain task**
→ planning first

### Goal

Demonstrate when planning adds value and when it adds unnecessary overhead.

---

## Experiment 3 — Targeted Examples

Use 2–4 targeted examples to clarify:

* decision boundaries
* expected format
* ambiguous cases
* different input structures

### Goal

Compare the result before and after adding targeted examples.

---

## Experiment 4 — Test-Driven Iteration

Use concrete failing tests to drive refinement.

Process:

```text
Implementation
     ↓
Run tests
     ↓
Failure
     ↓
Diagnose root cause
     ↓
Refine
     ↓
Run tests again
     ↓
Pass
```

### Goal

Demonstrate why concrete test failures are better refinement signals than vague feedback.

---

## Experiment 5 — Interview Pattern

Before implementing an unfamiliar domain requirement:

1. Identify missing information.
2. Ask/record important questions.
3. Clarify requirements.
4. Then implement.

### Goal

Demonstrate how clarification before implementation can prevent incorrect assumptions.

---

## Experiment 6 — Large-Codebase Exploration

Demonstrate the Explore-subagent concept manually.

Process:

```text
Explore
   ↓
Identify relevant files
   ↓
Trace the relevant behaviour
   ↓
Record findings in scratchpad
   ↓
Use focused findings for implementation
```

### Goal

Keep verbose discovery separate from the main implementation context.

---

# 4. Evidence Structure

```text
baseline/
    Initial implementation/results

refined/
    Improved implementation/results

tests/
    Test files and verification

examples/
    Targeted examples used for refinement

scratchpad/
    Focused exploration findings

results/
    Before/after observations and experiment results
```

---

# 5. Important Architectural Rules

### Rule 1 — Root Cause Over Symptom

When something fails:

> Fix the root cause, not merely the visible symptom.

### Rule 2 — Concrete Evidence

Prefer:

* failing tests
* actual output
* reproducible behaviour
* before/after comparisons

over vague statements such as:

> "The agent seems better."

### Rule 3 — Match Planning to Complexity

Do not plan everything.

Do not execute everything blindly.

Choose based on:

* complexity
* uncertainty
* number of affected files
* risk
* architectural impact

### Rule 4 — Context Control

Large discovery work should not unnecessarily consume the main working context.

Use focused exploration and a scratchpad.

### Rule 5 — Refinement Must Be Measurable

Every refinement should answer:

* What was wrong?
* What changed?
* Why should the change help?
* What evidence shows improvement?

---

# 6. Trade-off Notebook

Every major experiment will record:

### 1. What trade-off did I face?

### 2. What did I choose?

### 3. Why were the plausible alternatives worse here?

This supports the architectural reasoning required by the FDE/CCAR-F preparation.

---

# 7. Testing Convention

For each experiment we will document:

### Test Command

The exact PowerShell command used.

### Expected Result

What should happen if the implementation is correct.

### Actual Result

What actually happened.

### Diagnosis

If the test fails, identify the root cause.

### Refinement

Record what was changed.

### Retest

Run the test again and record the final result.

---

# 8. Final Verification

At the end of the project we will verify every required Week 6 concept:

* [ ] Direct execution
* [ ] Plan-first workflow
* [ ] 2–4 targeted examples
* [ ] Test-driven iteration
* [ ] Interview pattern
* [ ] Interacting issues handled together
* [ ] Independent issues handled separately
* [ ] Large-codebase exploration
* [ ] Explore-subagent concept
* [ ] Scratchpad/context management
* [ ] Before/after comparison
* [ ] Trade-off notebook
* [ ] Final tests

The final verification will confirm both:

1. The implementation works.
2. The architectural lesson behind each technique is understood.

---

# 9. Important Note About Claude Code

This project demonstrates Claude Code **architecture and refinement concepts**, but the implementation is performed manually.

Therefore:

> "Claude Code would do X"

means the expected Claude Code workflow described by the assignment.

> "We manually did X"

means the equivalent workflow performed in this project.

These statements must not be confused.

---

# 10. Test Commands

Testing commands will be added here as the project is built.

## Initial Project Structure

```powershell
Get-ChildItem -Force
```

### Expected Result

The project should contain:

```text
baseline
examples
refined
results
scratchpad
tests
README.md
.gitignore
```

Additional files will be added as the experiments are implemented.

---

# 11. Project Completion Standard

Project 6 is complete when:

1. All required refinement concepts have been demonstrated.
2. Baseline and refined approaches can be compared.
3. Tests have been executed.
4. Failures have been diagnosed from concrete evidence.
5. Refinements have been documented.
6. Trade-offs have been recorded.
7. Final verification passes.

## Experiment 1 — Vague Instructions vs Better Instructions

### Baseline

The baseline instruction was:

> Build an order processing application.

The implementation produced a working program, but important behaviour was undefined.

The implementer had to invent assumptions about validation, empty orders, currency, errors, and testing.

### Refinement

The refined instruction explicitly defines:

* input structure
* validation rules
* empty-order behaviour
* calculation rules
* currency
* output
* project scope
* automated tests
* acceptance criteria

### Key Lesson

Refinement is not simply making a prompt longer.

The goal is to remove important ambiguity and provide the coding agent with the constraints and observable criteria needed to produce a reliable result.

### Architectural Principle

> When important behaviour is ambiguous, make the requirements explicit before implementation.

### Important Distinction

Prompt guidance is useful for preferred behaviour, but requirements that must not be violated should ultimately be enforced through code, validation, permissions, hooks, or tests as appropriate.

The refined task therefore does not rely on instructions alone; it also requires automated tests and programmatic validation.

## Experiment 2 — Direct Execution vs Plan

### Decision

The refined order-processing task uses a **plan-first workflow**.

### Reason

The task contains multiple related behaviours:

* validation
* calculation
* error handling
* command-line output
* automated tests

Therefore it is more complex than a small isolated change.

### Claude Code Equivalent

A Claude Code workflow would use planning for an architectural or multi-file task before making changes.

### Manual Implementation

Because this project does not use Claude Code, ChatGPT performs the planning manually and records the plan in:

`refined/PLAN.md`

### Decision Rule

> Use direct execution for small, clear, isolated changes. Use planning when the task is architectural, multi-file, uncertain, or involves multiple possible approaches.

### Trade-off

**Choice:** Plan first.

**Benefit:** Better visibility of dependencies and testing boundaries before implementation.

**Cost:** Planning adds time and context overhead.

**Why direct execution was weaker here:** The task contains enough interacting requirements that immediate implementation could create inconsistent validation, calculation, and testing behaviour.

## Test Results — Refinement Cycle 01

### Full Test Command

Run:

```powershell
python -m unittest discover -s tests -v
```

### Test Output Explained

```text
test_empty_order (test_order_processor.TestOrderProcessor.test_empty_order) ... ok
```

**Meaning:** Empty order checked → correctly rejected → **OK**

```text
test_infinite_price (test_order_processor.TestOrderProcessor.test_infinite_price) ... ok
```

**Meaning:** Infinite price checked → correctly rejected → **OK**

```text
test_missing_required_field (test_order_processor.TestOrderProcessor.test_missing_required_field) ... ok
```

**Meaning:** Missing required field checked → correctly rejected → **OK**

```text
test_multiple_items (test_order_processor.TestOrderProcessor.test_multiple_items) ... ok
```

**Meaning:** Multiple items checked → correct total calculated → **OK**

```text
test_multiple_quantities (test_order_processor.TestOrderProcessor.test_multiple_quantities) ... ok
```

**Meaning:** Multiple quantities checked → correct total calculated → **OK**

```text
test_negative_price (test_order_processor.TestOrderProcessor.test_negative_price) ... ok
```

**Meaning:** Negative price checked → correctly rejected → **OK**

```text
test_negative_quantity (test_order_processor.TestOrderProcessor.test_negative_quantity) ... ok
```

**Meaning:** Negative quantity checked → correctly rejected → **OK**

```text
test_normal_order (test_order_processor.TestOrderProcessor.test_normal_order) ... ok
```

**Meaning:** Normal valid order checked → correctly processed → **OK**

```text
test_zero_quantity (test_order_processor.TestOrderProcessor.test_zero_quantity) ... ok
```

**Meaning:** Zero quantity checked → correctly rejected → **OK**

### Overall Result

```text
Ran 9 tests in 0.002s

OK
```

**Meaning:** All 9 expected behaviours were tested successfully.

For validation tests:

```text
Invalid input → correctly rejected → OK
```

For valid/calculation tests:

```text
Valid input → correctly processed/calculated → OK
```

Therefore, `OK` means the program's actual behaviour matched the behaviour expected by the test.

---

# Refinement Cycle 02 — Concrete Failure and Root-Cause Fix

## What We Practiced

This cycle demonstrates **test-driven iterative refinement**.

Instead of changing working code without evidence, we:

1. identified a possible edge case;
2. wrote a test for the expected behaviour;
3. ran the test and observed a failure;
4. diagnosed the root cause;
5. evaluated an AI-generated code suggestion;
6. rejected the incorrect suggestion;
7. implemented the correct fix;
8. ran the complete regression suite.

---

## Edge Case

The order processor must reject Boolean values as quantities.

For example:

```python
{"name": "Keyboard", "price": 50, "quantity": True}
```

`True` must not be treated as quantity `1`.

---

## Test Added

File:

```text
tests/test_order_processor.py
```

Test:

```python
def test_boolean_quantity(self):
    order = [
        {"name": "Keyboard", "price": 50, "quantity": True},
    ]

    with self.assertRaises(ValueError):
        OrderProcessor.process_order(order)
```

---

## Test-Driven Failure

The test was intentionally run before fixing the implementation.

Command:

```powershell
python -m unittest discover -s tests -v
```

Initial result:

```text
test_boolean_quantity ... FAIL
```

Failure:

```text
AssertionError: ValueError not raised
```

This confirmed that the test detected a real implementation problem.

---

## Root Cause

The original validation used:

```python
if not isinstance(item["quantity"], int):
```

Python treats Boolean values as a subclass of `int`.

Therefore:

```python
isinstance(True, int)
```

returns:

```text
True
```

The processor could therefore incorrectly accept `True` as a quantity.

---

## AI Suggestion Evaluation

VS Code IntelliSense suggested logic that allowed Boolean values.

That suggestion was rejected because it did not match the required behaviour.

Important lesson:

> AI-generated code can be syntactically valid but logically incorrect. The engineer must verify the behaviour against requirements and tests.

---

## Correct Fix

The quantity validation was changed to explicitly reject Boolean values:

```python
if isinstance(item["quantity"], bool) or not isinstance(item["quantity"], int):
    raise ValueError(
        f"Item {index}: quantity must be an integer."
    )
```

Expected behaviour:

| Quantity | Result   |
| -------- | -------- |
| `1`      | Accepted |
| `2`      | Accepted |
| `0`      | Rejected |
| `-1`     | Rejected |
| `1.5`    | Rejected |
| `True`   | Rejected |
| `False`  | Rejected |

---

## Final Regression Test

Command:

```powershell
python -m unittest discover -s tests -v
```

Final result:

```text
Ran 10 tests in 0.002s
OK
```

All 10 tests passed.

---

## Refinement Pattern

```text
Concrete requirement
        ↓
Write test
        ↓
Run test
        ↓
Failure
        ↓
Find root cause
        ↓
Evaluate AI suggestion
        ↓
Apply correct fix
        ↓
Run regression suite
        ↓
10/10 tests passed
```

## Evidence

Detailed cycle record:

```text
results/refinement-cycle-02.md
```

Exploration record:

```text
scratchpad/exploration.md
```

This cycle demonstrates that refinement is an engineering feedback loop, not simply asking an AI coding tool to modify code.

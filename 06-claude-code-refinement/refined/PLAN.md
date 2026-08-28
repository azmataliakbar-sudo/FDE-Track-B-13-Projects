# Refined Implementation Plan

## Decision

Use a plan-first workflow rather than immediate direct execution.

## Why

The task is more than a small isolated change. It contains validation, business logic, error handling, command-line output, and automated testing.

Planning first reduces the risk of implementing inconsistent behaviour across these components.

---

## Step 1 — Define the processing boundary

Create a small Python module containing the order-processing logic.

The core function will accept an order and return the calculated numeric total.

The core logic will not depend on command-line input.

---

## Step 2 — Validate the order

Validate every item before calculating the total.

Required checks:

* item name exists and is non-empty;
* price exists and is not negative;
* quantity exists and is a positive integer;
* required fields are present.

An empty order must raise `ValueError`.

---

## Step 3 — Calculate the total

For each valid item:

`price × quantity`

Sum all item totals.

Return the numeric result.

---

## Step 4 — Add a command-line demonstration

Provide a simple executable demonstration using a known sample order.

Display the total using USD formatting with two decimal places.

---

## Step 5 — Create automated tests

Test:

* normal order;
* multiple quantities;
* multiple items;
* empty order;
* negative price;
* zero quantity;
* negative quantity;
* missing required field.

---

## Step 6 — Run the test suite

Run all automated tests.

If a test fails:

1. inspect the concrete failure;
2. identify the root cause;
3. modify the implementation;
4. rerun the affected test;
5. rerun the complete suite.

---

## Step 7 — Verify acceptance criteria

Confirm that every requirement in `TASK.md` has observable evidence.

Do not declare success merely because the program executes.

---

## Expected Structure

```text
refined/
├── TASK.md
├── PLAN.md
├── order_processor.py
└── test_order_processor.py
```

The implementation files will be created only after this plan is established.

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

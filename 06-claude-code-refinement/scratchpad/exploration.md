# Codebase Exploration — Manual Explore Workflow

## Purpose

Week 6 requires exploration of a large or unfamiliar codebase before making a change.

Normally, Claude Code could use an Explore subagent to investigate the repository and keep verbose discovery out of the main context.

For this project, we perform the same engineering workflow manually under expert supervision.

The goal is to understand the repository before making another refinement.

---

## 1. Repository Structure

```text
06-claude-code-refinement/
│
├── baseline/
├── refined/
├── tests/
├── examples/
├── scratchpad/
├── results/
├── .gitignore
└── README.md
```

---

## 2. Directory Responsibilities

### `baseline/`

Contains the original implementation and its initial observation.

Purpose:

* preserve the starting point;
* provide a reference for comparison;
* avoid losing the original behaviour.

### `refined/`

Contains the improved implementation.

Purpose:

* apply controlled refinements;
* preserve the refined version separately from the baseline.

### `tests/`

Contains automated unit tests.

Purpose:

* verify expected behaviour;
* detect regressions after refinements.

Current test file:

```text
tests/test_order_processor.py
```

### `examples/`

Contains concrete targeted examples.

Purpose:

* demonstrate expected behaviour;
* expose ambiguous decision boundaries;
* provide focused refinement evidence.

Current files:

```text
examples/targeted_examples.md
examples/run_examples.py
```

### `scratchpad/`

Contains working notes and exploration records.

Purpose:

* keep discovery separate from implementation;
* record reasoning before making changes.

Current files:

```text
scratchpad/domain-interview.md
scratchpad/exploration.md
```

### `results/`

Contains evidence from completed refinement cycles.

Current evidence:

```text
results/refinement-cycle-02.md
```

### `README.md`

Contains the main project documentation, commands, explanations, and test evidence.

---

## 3. Relevant Implementation Files

The main implementation under refinement is:

```text
refined/order_processor.py
```

The baseline implementation is:

```text
baseline/order_processor.py
```

The automated tests target the refined implementation:

```text
tests/test_order_processor.py
```

The targeted example runner also targets the refined implementation:

```text
examples/run_examples.py
```

---

## 4. Data Flow

The current flow is:

```text
Input order
    ↓
refined/order_processor.py
    ↓
Validate order/items
    ↓
Calculate item totals
    ↓
Return order total
```

Testing flow:

```text
tests/test_order_processor.py
        ↓
refined/order_processor.py
        ↓
Expected behaviour
```

Targeted-example flow:

```text
examples/run_examples.py
        ↓
refined/order_processor.py
        ↓
Compare actual result with expected behaviour
```

---

## 5. Validation Behaviour Discovered

The refined implementation currently validates important conditions including:

```text
Empty order          → Reject
Missing field        → Reject
Negative price       → Reject
Zero price           → Reject
Infinite price       → Reject
Negative quantity    → Reject
Zero quantity        → Reject
Valid order          → Process
Multiple items       → Process
Multiple quantities   → Process
```

The zero-price rule was refined during Cycle 02.

---

## 6. Test Coverage

The current automated suite contains nine tests:

```text
test_empty_order
test_infinite_price
test_missing_required_field
test_multiple_items
test_multiple_quantities
test_negative_price
test_negative_quantity
test_normal_order
test_zero_quantity
```

The targeted examples additionally verify:

```text
Valid order
Zero price
Zero quantity
Infinite price
```

---

## 7. Files That Should Not Be Modified for the Next Refinement

Unless a specific requirement requires it, do not modify:

```text
baseline/order_processor.py
```

The baseline is historical reference material.

Do not modify existing tests merely to make a failing implementation pass.

Tests should represent expected behaviour.

Do not change unrelated files.

---

## 8. Planned Exploration Boundary

The next refinement should focus on one clearly identified behaviour.

Before changing code:

1. inspect the current implementation;
2. identify the exact validation path;
3. identify the corresponding test;
4. identify whether a targeted example is needed;
5. make the smallest appropriate change;
6. run focused verification;
7. run the complete regression suite.

---

## 9. Manual Explore-Subagent Equivalent

A typical Explore subagent workflow would be:

```text
Explore repository
      ↓
Identify relevant files
      ↓
Trace data flow
      ↓
Inspect implementation
      ↓
Inspect tests
      ↓
Return concise findings
```

This project performs those activities manually.

The important architectural lesson is not the tool itself. The lesson is:

> Understand the relevant parts of the codebase before making a change.

---

## 10. Exploration Conclusion

The relevant refinement path is:

```text
examples/run_examples.py
        ↓
refined/order_processor.py
        ↓
tests/test_order_processor.py
        ↓
README.md
        ↓
results/
```

The baseline remains unchanged as the original reference.

The repository is sufficiently understood to make a controlled next refinement.

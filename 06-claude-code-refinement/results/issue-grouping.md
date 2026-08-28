# Issue Grouping — Interacting vs Independent Issues

## Purpose

This exercise demonstrates the Week 6 refinement principle:

> Interacting issues should be handled together; independent issues should be handled separately.

---

## Issue A — Quantity Validation

The quantity field has its own validation rules.

Examples:

```text
1       → valid
2       → valid
0       → reject
-1      → reject
1.5     → reject
True    → reject
False   → reject
```

The Boolean quantity defect was caused by Python's type relationship between `bool` and `int`.

This issue was solved by changing quantity validation.

---

## Issue B — Price Validation

The price field has separate validation rules.

Examples:

```text
50          → valid
25.50       → valid
0           → reject
-10         → reject
inf         → reject
```

Price validation concerns the price value and its numeric properties.

It does not depend on the quantity Boolean problem.

---

## Why These Issues Are Independent

The quantity and price fields have different:

* validation rules;
* input values;
* failure conditions;
* root causes;
* tests;
* implementation logic.

Therefore they should be refined separately.

Changing quantity validation should not require changing price validation.

Changing price validation should not require changing quantity validation.

---

## Example of an Interacting Issue

Suppose both quantity and price were incorrectly accepted because the same shared validation function allowed invalid numeric types.

In that situation, the issues would have a common root cause.

The correct approach would be:

```text
Shared validation problem
        ↓
Identify root cause
        ↓
Fix shared validation
        ↓
Test both affected behaviours
```

That would be an interacting issue and should be addressed as one related refinement.

---

## Engineering Decision

For the current project:

```text
Quantity validation
        │
        └── Independent issue

Price validation
        │
        └── Independent issue
```

Therefore we do not combine unrelated modifications into one change.

---

## Why This Matters

Grouping issues correctly prevents:

* unnecessarily large changes;
* difficult debugging;
* unclear test failures;
* accidental regressions;
* mixing unrelated requirements.

The goal is not to minimize the number of changes.

The goal is to make each change have a clear reason, clear scope, and clear verification.

---

## Week 6 Lesson

> When issues share a root cause, investigate and fix them together. When issues have independent causes and boundaries, handle them separately.

This keeps refinement controlled and makes failures easier to diagnose.

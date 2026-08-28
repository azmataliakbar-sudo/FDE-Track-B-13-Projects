# Domain Interview — Order Processing

## Purpose

Before making further implementation changes, we clarify the unfamiliar business domain through a short requirements interview.

The goal is to understand the business rules before changing code.

---

## Question 1 — What is an order?

### Answer

An order is a collection of one or more items that a customer wants to purchase.

Each item contains:

* `name`
* `price`
* `quantity`

---

## Question 2 — What makes an order valid?

### Answer

For this exercise:

* the order must contain at least one item;
* every item must contain the required fields;
* price must be numeric;
* price must be finite;
* price must be greater than zero;
* quantity must be an integer;
* quantity must be greater than zero.

---

## Question 3 — What should happen when invalid data is received?

### Answer

The processor should reject the invalid order by raising `ValueError`.

The processor should not silently accept invalid business data.

---

## Question 4 — What should happen with missing information?

### Answer

Missing required fields should cause the order to be rejected.

The processor should not invent missing values.

---

## Question 5 — What should happen with multiple items?

### Answer

Each item should be validated and included in the total.

For example:

```text
Keyboard: $50 × 2 = $100
Mouse:    $25 × 2 = $50

Order total = $150
```

---

## Question 6 — What should happen with zero or negative values?

### Answer

They are invalid for this exercise.

```text
price = 0       → Reject
price < 0       → Reject
quantity = 0    → Reject
quantity < 0    → Reject
```

---

## Question 7 — What should happen with infinite price?

### Answer

An infinite price is invalid and must be rejected.

```text
price = infinity → Reject
```

---

## Question 8 — What is outside the current scope?

### Answer

The current exercise does not implement:

* tax calculation;
* discounts;
* shipping;
* currency conversion;
* payment processing;
* inventory management;
* customer accounts.

These are deliberately outside the current problem.

---

## Domain Decision Summary

Before implementation, the business behaviour is now explicit:

```text
Valid order
    ↓
Validate all required fields
    ↓
Validate price
    ↓
Validate quantity
    ↓
Calculate item totals
    ↓
Calculate order total
```

Invalid data follows:

```text
Invalid input
    ↓
Validation failure
    ↓
Raise ValueError
    ↓
Do not silently process the invalid order
```

## Why This Matters for Week 6

The interview pattern prevents premature implementation.

Instead of asking an AI coding agent to immediately modify an unfamiliar codebase, an engineer first clarifies:

1. What the system does.
2. What valid behaviour means.
3. What invalid behaviour means.
4. What must be rejected.
5. What is outside scope.
6. What examples define important decision boundaries.

Only after these questions are clear should implementation begin.

## Architecture Principle

```text
Understand the domain
        ↓
Clarify requirements
        ↓
Define constraints
        ↓
Implement
        ↓
Test
        ↓
Refine
```

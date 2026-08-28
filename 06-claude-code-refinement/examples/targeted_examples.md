# Targeted Examples — Refinement Cycle 02

## Purpose

These examples clarify the expected behaviour of the order processor at important decision boundaries.

The examples are intentionally concrete so that the implementation and tests have clear expected outcomes.

---

## Example 1 — Valid Order

### Input

```python
{
    "name": "Keyboard",
    "price": 50,
    "quantity": 2
}
```

### Expected Behaviour

Process the order successfully.

### Expected Result

```text
100
```

### Decision

Valid price × valid quantity → **Process**

---

## Example 2 — Zero Price

### Input

```python
{
    "name": "Keyboard",
    "price": 0,
    "quantity": 2
}
```

### Expected Behaviour

Reject the order because the current business rule requires a valid positive price.

### Decision

Zero price → **Reject**

---

## Example 3 — Zero Quantity

### Input

```python
{
    "name": "Keyboard",
    "price": 50,
    "quantity": 0
}
```

### Expected Behaviour

Reject the order.

### Decision

Zero quantity → **Reject**

---

## Example 4 — Infinite Price

### Input

```python
{
    "name": "Keyboard",
    "price": float("inf"),
    "quantity": 1
}
```

### Expected Behaviour

Reject the order because the price must be finite.

### Decision

Infinite price → **Reject**

---

## Decision Boundary Summary

```text
Valid price + positive quantity
        → Process

Zero price
        → Reject

Zero quantity
        → Reject

Infinite price
        → Reject
```

## Refinement Principle

Targeted examples make ambiguous or easily misunderstood requirements concrete.

Instead of relying only on prose, the implementation can be compared against explicit input → expected behaviour pairs.

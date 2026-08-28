# Before and After Comparison — Week 6 Refinement

## Purpose

This document compares the behaviour before and after applying refinement techniques.

The project demonstrates that better instructions, targeted examples, concrete tests, exploration, and iterative feedback produce more reliable results than vague instructions alone.

---

# 1. Vague Instruction

Initial instruction:

> Make the order processor better and validate the order data.

This instruction is ambiguous.

It does not clearly define:

* which fields require validation;
* acceptable values;
* invalid values;
* error behaviour;
* edge cases;
* expected output.

A coding agent could make different reasonable interpretations.

---

# 2. Better Instruction

The refinement process introduced explicit requirements.

Examples:

```text
Order must contain at least one item.

name:
- required
- must be a non-empty string

price:
- required
- must be numeric
- must be finite
- must be greater than zero

quantity:
- required
- must be an integer
- must be greater than zero
- Boolean values are rejected
```

This reduces ambiguity.

---

# 3. Targeted Examples

The project uses concrete examples to clarify expected behaviour.

Examples:

```text
Valid order       → process
Zero price        → reject
Zero quantity     → reject
Infinite price    → reject
```

These examples make decision boundaries explicit.

---

# 4. Concrete Failure

A Boolean quantity case was deliberately tested:

```python
{"name": "Keyboard", "price": 50, "quantity": True}
```

Expected:

```text
Reject
```

Initial test result:

```text
test_boolean_quantity ... FAIL
```

Failure:

```text
AssertionError: ValueError not raised
```

The failure provided concrete evidence that the implementation did not satisfy the intended rule.

---

# 5. Root-Cause Analysis

The implementation used:

```python
isinstance(item["quantity"], int)
```

Python considers Boolean values to be integers for this type relationship.

Therefore:

```python
isinstance(True, int)
```

returns:

```text
True
```

The processor therefore accepted `True` as a quantity.

---

# 6. Refinement

The validation was changed to explicitly reject Boolean values:

```python
if isinstance(item["quantity"], bool) or not isinstance(item["quantity"], int):
    raise ValueError(
        f"Item {index}: quantity must be an integer."
    )
```

---

# 7. AI Suggestion Evaluation

An IntelliSense suggestion was tested but rejected because its logic allowed Boolean values instead of rejecting them.

This demonstrates:

> A suggested implementation must be evaluated against requirements and tests rather than accepted automatically.

---

# 8. Before vs After

| Area                    | Before               | After        |
| ----------------------- | -------------------- | ------------ |
| Requirement clarity     | Vague                | Explicit     |
| Examples                | Limited              | Targeted     |
| Boolean quantity        | Incorrectly accepted | Rejected     |
| Test coverage           | 9 tests              | 10 tests     |
| Root-cause evidence     | Not available        | Documented   |
| Regression verification | Limited              | Complete     |
| Final test result       | —                    | 10/10 passed |

---

# 9. Final Verification

Command:

```powershell
python -m unittest discover -s tests -v
```

Final result:

```text
Ran 10 tests in 0.002s
OK
```

All tests passed after the refinement.

---

# 10. Engineering Lesson

The improvement did not come from simply asking an AI coding assistant to "make the code better."

It came from a controlled loop:

```text
Clear requirement
      ↓
Concrete example
      ↓
Test
      ↓
Failure
      ↓
Root-cause analysis
      ↓
Implementation change
      ↓
Regression test
      ↓
Evidence
```

This is the central Week 6 refinement lesson.

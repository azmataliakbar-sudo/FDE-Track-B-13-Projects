# Refinement Cycle 02 — Test-Driven Edge-Case Refinement

## Objective

Refine the order processor using a concrete test failure rather than changing code based only on intuition.

The specific edge case investigated was a Boolean value used as an order quantity.

---

## 1. Initial Observation

The refined implementation validated quantity using:

```python
isinstance(item["quantity"], int)
```

Python considers `bool` to be a subclass of `int`.

Therefore:

```python
isinstance(True, int)
```

returns `True`.

This created a potential validation defect because `True` should not be accepted as an order quantity.

---

## 2. Test Added

A new test was added to:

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

Expected behaviour:

```text
Boolean quantity → reject with ValueError
```

---

## 3. First Test Result

The complete test suite was executed:

```powershell
python -m unittest discover -s tests -v
```

Result:

```text
test_boolean_quantity ... FAIL
```

The important failure was:

```text
AssertionError: ValueError not raised
```

This proved that the new test had identified a real implementation problem.

At this point:

```text
10 tests
9 passed
1 failed
```

---

## 4. Root Cause

The original validation used:

```python
if not isinstance(item["quantity"], int):
```

Because Python treats Boolean values as integers for type checking:

```text
True  → bool and int
False → bool and int
```

the validation did not reject Boolean quantities.

The problem was therefore in the implementation's type validation, not in the test.

---

## 5. Incorrect AI Suggestion

VS Code IntelliSense suggested:

```python
if not isinstance(item["quantity"], bool) and not isinstance(item["quantity"], int):
```

with an error message indicating that quantity could be an integer or Boolean.

This did not satisfy the requirement.

For `True`, both `not` expressions evaluate to `False`, so the condition does not raise an error.

This demonstrates an important engineering lesson:

> A coding assistant can produce syntactically valid code that is logically incorrect for the required behaviour.

The engineer must verify suggestions against the requirement and tests.

---

## 6. Correct Root-Cause Fix

The validation was changed to:

```python
if isinstance(item["quantity"], bool) or not isinstance(item["quantity"], int):
    raise ValueError(
        f"Item {index}: quantity must be an integer."
    )
```

This explicitly rejects Boolean values before accepting integer quantities.

Expected behaviour is now:

```text
1       → accepted
2       → accepted
0       → rejected
-1      → rejected
1.5     → rejected
True    → rejected
False   → rejected
```

---

## 7. Final Regression Test

The complete suite was run again:

```powershell
python -m unittest discover -s tests -v
```

Final result:

```text
Ran 10 tests in 0.002s

OK
```

All ten tests passed.

---

## 8. Refinement Cycle

The complete engineering cycle was:

```text
Identify edge case
        ↓
Write concrete test
        ↓
Run test
        ↓
Observe failure
        ↓
Find root cause
        ↓
Evaluate proposed fix
        ↓
Reject incorrect suggestion
        ↓
Apply correct fix
        ↓
Run complete regression suite
        ↓
10/10 tests passed
```

---

## 9. Architectural Lesson

The important lesson is not simply that Boolean quantities are rejected.

The important lesson is the refinement method:

> Use concrete failures as feedback, diagnose the root cause, and verify the repair with the complete regression suite.

This is a practical example of test-driven iterative refinement.

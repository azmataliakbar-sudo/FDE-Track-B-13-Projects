# Project 09 — Structured Output

## Overview

This project demonstrates how to build a structured document-extraction workflow using the **Anthropic API**, Claude, Python, structured schemas, validation, retries, human review, batch processing, and error handling.

The main goal is to learn how an LLM can be placed inside a reliable application workflow instead of simply asking it a question and trusting the answer.

---

# Project Goals

* Extract information from documents using Claude.
* Return structured data instead of uncontrolled text.
* Process multiple documents.
* Use few-shot examples to guide Claude.
* Handle missing and ambiguous information safely.
* Validate extracted results.
* Decide when to retry an LLM request.
* Avoid unnecessary retries and API costs.
* Route uncertain cases to human review.
* Limit repeated retries.
* Demonstrate a fallback model.
* Handle Anthropic API errors safely.
* Understand where instructions, examples, document data, tasks, and output requirements belong in an LLM prompt.

---

# Environment

* Python
* Virtual environment: `.venv`
* Anthropic Python SDK
* Anthropic API
* Claude Haiku / Claude Sonnet
* Pydantic structured output

The API key is provided through:

```text
ANTHROPIC_API_KEY
```

The key was verified before making the API tests.

---

# Project Structure

```text
09-structured-output/
│
├── src/
│   ├── __init__.py
│   ├── schema.py
│   ├── structured_extract.py
│   ├── structured_extract2.py
│   ├── batch_handling.py
│   ├── targeted_retry.py
│   ├── confidence_review.py
│   ├── stratified_review.py
│   ├── selective_retry.py
│   ├── cost_control.py
│   ├── structured_validation.py
│   ├── retry_limit.py
│   ├── fallback_model.py
│   └── error_handling.py
│
└── README.md
```

---

# 1. `schema.py`

## Purpose

Defines the structured output schema used for extracted documents.

The main model is:

```text
ExtractedDocument
```

It contains fields such as:

* `document_type`
* `document_type_detail`
* `document_number`
* `date`
* `total_amount`
* `currency`
* `summary`

A collection of documents is represented by:

```text
ExtractedDocuments
```

which contains a list of `ExtractedDocument` objects.

## Test

We tested Pydantic structured initialization:

```powershell
python -c "from src.schema import ExtractedDocument; x=ExtractedDocument(document_type='invoice'); print(x)"
```

## Result

```text
document_type='invoice' document_type_detail=None document_number=None date=None total_amount=None currency=None summary=None
```

## Meaning

The schema accepts the provided field and automatically keeps unspecified fields as `None`.

This demonstrated that the structured schema can represent both available and missing information.

---

# 2. `structured_extract.py`

## Purpose

Demonstrates **structured extraction using Claude**.

Claude receives invoice information and returns an `ExtractedDocuments` structured result.

## Important prompt structure

The prompt contains different kinds of information:

```text
Instructions
Examples
Document/data
Task
Output requirements
```

This helped demonstrate an important LLM concept:

> Python code controls the application, while the text inside the prompt gives Claude instructions, examples, source information, and requirements.

## Test 1 — Single structured extraction

Claude extracted:

```text
document_type='invoice'
document_number='INV-1001'
date='2026-08-31'
total_amount=1250.5
currency='USD'
```

## Test 2 — Multiple invoices

We changed the document input to include multiple invoices.

Claude returned multiple structured records:

```text
INV-1001
INV-2002
INV-3003
```

A fourth document was later added:

```text
PO-4004
```

Claude returned all four records.

## Important lesson

The model should be explicitly told to process all documents when multiple documents are supplied.

For example:

```text
Extract the information from all documents.
Return one structured result for each document.
Do not omit any document.
```

## API key

**Anthropic API key used:** YES ✅

The request uses:

```python
os.environ["ANTHROPIC_API_KEY"]
```

---

# 3. `structured_extract2.py`

## Purpose

Demonstrates **few-shot prompting** and handling ambiguous information.

## Few-shot examples

We provided Claude with examples showing:

* A normal invoice.
* A purchase order.
* An invoice containing an ambiguous date.

The important example showed:

```text
Date: 08/09/26
```

The prompt explained that the date format was unknown.

Therefore Claude should not guess the date.

## Important discovery

We initially used:

```text
FEW-SHOT EXAMPLE 1
FEW-SHOT EXAMPLE 2
FEW-SHOT EXAMPLE 3

NOW EXTRACT THIS DOCUMENT
```

The examples were demonstrations for Claude.

The phrase:

```text
NOW EXTRACT THIS DOCUMENT
```

identified the actual document Claude was supposed to process.

Therefore Claude repeatedly returned:

```text
INV-5005
```

because `INV-5005` was the actual target document.

The other invoices and purchase order were examples, not additional target documents.

## Important lesson

Few-shot examples teach Claude **how to behave**.

They are not automatically additional documents to process.

### Simple distinction

```text
FEW-SHOT EXAMPLES
        ↓
Teach Claude the expected behavior

NOW EXTRACT THIS DOCUMENT
        ↓
Identify the actual task/document
```

## API key

**Anthropic API key used:** YES ✅

---

# 4. `batch_handling.py`

## Purpose

Demonstrates the basic idea of **batch processing**.

A batch means:

> A group of documents/jobs handled together.

Our test contained three invoice records.

Conceptually:

```text
Invoice 8008
Invoice 9009
Invoice 10010
       ↓
     Batch
       ↓
Process documents
       ↓
Individual results
```

The invoices were represented as structured data.

Claude produced simplified invoice information such as:

```text
invoice-8008:
invoice_number: INV-8008
date: 2026-08-31
total: $450.00
currency: USD
```

and similar results for the other invoices.

## Important clarification

This test demonstrates the **concept of batch processing**.

It is not the same thing as using Anthropic's production Message Batches API.

## Meaning of "process"

Process means:

> Handle each document and perform the requested extraction task.

## API key

**Anthropic API key used:** YES ✅

---

# 5. `targeted_retry.py`

## Purpose

Demonstrates a **targeted retry/correction**.

The test contained invoice calculations where the calculated total did not initially match the correct total.

Claude was asked to analyze the source information and correct the calculation.

Example:

```text
Item 1 = $500
Item 2 = $400
Item 3 = $100

Correct total = $1,000
```

Claude returned:

```text
corrected_calculated_total: 1000.0
stated_total: 1000.0
conflict_detected: False
```

## Important lesson

A retry can be useful when:

* The source contains enough information.
* The result can be corrected from that information.

Simple rule:

> Information is available but the result needs correction → RETRY.

## API key

**Anthropic API key used:** YES ✅

---

# 6. `confidence_review.py`

## Purpose

Demonstrates **human review routing**.

The invoice contained:

```text
Customer: Unknown
```

Claude determined:

```text
decision: HUMAN_REVIEW
```

## Reason

The customer name could not be reliably identified.

Customer identification is important for invoice processing, payment routing, and accounting records.

Therefore the system should not guess.

## Lesson

```text
Important information uncertain
        ↓
Do not invent
        ↓
HUMAN_REVIEW
```

## API key

**Anthropic API key used:** YES ✅

---

# 7. `stratified_review.py`

## Purpose

Demonstrates **segment-level accuracy analysis**.

Three groups were tested.

| Segment                | Correct | Total | Accuracy |
| ---------------------- | ------: | ----: | -------: |
| Standard invoices      |      19 |    20 |      95% |
| International invoices |      12 |    20 |      60% |
| Purchase orders        |      19 |    20 |      95% |

Claude identified:

```text
Segment B — International invoices
```

as needing more review.

## Why?

Segment B had:

* 60% accuracy.
* 8 errors out of 20.
* 35 percentage points lower accuracy than the 95% segments.

Calculation:

```text
95% - 60% = 35 percentage points
```

## Important lesson

Do not look only at overall system performance.

A specific document type or segment may perform much worse.

## API key

**Anthropic API key used:** YES ✅

---

# 8. `selective_retry.py`

## Purpose

Demonstrates deciding **which failed cases should be retried**.

## Case 1

The extracted total was:

```text
$1,200
```

The source items were:

```text
$500 + $400 + $100 = $1,000
```

Decision:

```text
RETRY
```

### Why?

The required information is available in the source.

The first extracted/calculated result was incorrect and Claude can analyze the source again to correct it.

## Case 2

Customer information was missing from the source.

Decision:

```text
DO_NOT_RETRY
```

### Why?

The information does not exist in the source.

Retrying cannot create information that is not present.

## Simple rule

```text
Information available but result needs correction
→ RETRY

Information does not exist in source
→ DO_NOT_RETRY
```

## API key

**Anthropic API key used:** YES ✅

---

# 9. `cost_control.py`

## Purpose

Demonstrates avoiding unnecessary LLM calls.

Three cases were tested.

### Case 1

The extraction was already correct.

Result:

```text
NO_API_CALL
```

No additional LLM call is necessary.

### Case 2

The result could be corrected using information available in the source.

Result:

```text
RETRY_WITH_LLM
```

### Case 3

The customer field did not exist in the source.

Result:

```text
DO_NOT_RETRY
```

## Lesson

Every additional LLM call can consume tokens and cost money.

Therefore:

> Do not call an LLM again when the existing result is already correct or when the missing information cannot be recovered.

## API key

**Anthropic API key used:** YES ✅

Claude performed the classification.

---

# 10. `structured_validation.py`

## Purpose

Demonstrates:

```text
LLM extraction
      ↓
Structured result
      ↓
Python validation
      ↓
ACCEPT / HUMAN_REVIEW
```

Claude extracted:

```text
Invoice Number: INV-16016
Date: 2026-09-06
Total: $1500.00
Currency: USD
```

Python then checked:

```text
document_number == INV-16016
total_amount == 1500.00
```

The result was:

```text
validation=ACCEPT
```

## Important lesson

The final validation decision in this test was made by **Python**, not Claude.

If validation fails:

```text
Validation fails
      ↓
Investigate reason
      ↓
Correctable from source?
      ↓
YES → retry
NO  → human review
```

## API key

**Anthropic API key used:** YES ✅ for extraction.

The validation decision itself was performed by Python.

---

# 11. `retry_limit.py`

## Purpose

Demonstrates a **maximum retry limit**.

The code used:

```python
max_retries = 2
```

The actual execution showed:

```text
Attempt 1: INCORRECT
Attempt 2: INCORRECT
Attempt 3: INCORRECT
Retry limit reached → HUMAN_REVIEW
```

## Why were there three attempts?

The loop allows the initial attempt plus two retries.

```text
Attempt 1 → initial request
Attempt 2 → retry 1
Attempt 3 → retry 2
```

After the retry limit is reached:

```text
HUMAN_REVIEW
```

## Lesson

Retries must have a stopping point.

Otherwise an application could repeatedly call an LLM and waste tokens and money.

## API key

**Anthropic API key used:** YES ✅

Claude was called on each attempt.

---

# 12. `fallback_model.py`

## Purpose

Demonstrates the **primary model / fallback model** pattern.

The flow is:

```text
Primary model
     ↓
Validation
     ↓
Failure
     ↓
Fallback model
```

The primary model was:

```text
claude-haiku-4-5
```

The fallback model was:

```text
claude-sonnet-4-5
```

## Important test clarification

This test deliberately contained:

```python
validation_passed = False
```

and the comment:

```text
# Simulate validation failure.
```

Therefore the validation failure was **artificially forced by our test code**.

The primary Claude result was actually:

```text
$2,500.00
```

Then our Python code deliberately forced the fallback path.

The terminal showed:

```text
Primary model result: $2,500.00
Primary result failed validation.
Using fallback model...
Fallback model result: $2,500.00
```

## What happened?

### First Anthropic call

Claude Haiku acted as the **primary model**.

```text
Invoice
   ↓
Claude Haiku
   ↓
$2,500.00
```

### Forced failure

Python contained:

```python
validation_passed = False
```

This forced the fallback path.

The messages:

```text
Primary result failed validation.
Using fallback model...
```

were printed by **Python**, not Claude.

### Second Anthropic call

Claude Sonnet acted as the **fallback model**.

The invoice was supplied again because the fallback model needs the source document to perform the task.

```text
Invoice
   ↓
Claude Sonnet
   ↓
$2,500.00
```

## Important lesson

The same Anthropic API service can be used with different Claude models.

```text
Claude Haiku → Primary
Claude Sonnet → Fallback
```

## API key

**Anthropic API key used:** YES ✅

It was used for both API calls.

## Important limitation of this test

The primary failure was **simulated**, not a genuine Claude extraction failure.

---

# 13. `error_handling.py`

## Purpose

Demonstrates safe handling of an Anthropic API authentication failure.

For this test, we intentionally used:

```python
api_key="invalid-test-key"
```

instead of the real environment variable.

The terminal returned:

```text
Anthropic authentication failed.
Check the API key and try again.
```

## Why didn't the normal response print?

The code attempted:

```python
response = client.messages.create(...)
```

But Anthropic rejected the request because the test key was invalid.

Therefore Python never received a normal `response`.

This line was never reached:

```python
print(response.content[0].text)
```

Instead Python jumped directly to:

```python
except AuthenticationError:
```

and printed the friendly error message.

## Flow

```text
try
 ↓
Anthropic API request
 ↓
Authentication error
 ↓
skip remaining try code
 ↓
except AuthenticationError
 ↓
print error message
```

## API key

* Anthropic API contacted: YES ✅
* Real valid API key used: NO ❌
* Deliberately invalid test key used: YES
* Claude response received: NO

The real `ANTHROPIC_API_KEY` was previously tested successfully and was not the cause of this failure.

---

# Important Concepts Learned

## 1. Structured Output

Instead of receiving uncontrolled text:

```text
Here is the invoice information...
```

we can require a structured schema such as:

```text
document_type
document_number
date
total_amount
currency
summary
```

This makes the output easier for Python and other software to use.

---

## 2. Prompt Structure

A useful LLM prompt can contain:

```text
Instructions
Examples
Document/data
Task
Output requirements
```

These are different parts of the prompt.

Python code and prompt text have different jobs.

---

## 3. Few-shot Examples

Few-shot examples teach Claude the expected behavior.

They are not automatically documents to process.

```text
Example → teach behavior

Target document → actual task
```

---

## 4. Missing Information

Never invent information.

If the source does not contain a value:

```text
null
```

may be appropriate.

---

## 5. Ambiguous Information

If the source is unclear:

```text
08/09/26
```

and the date format is unknown, do not guess.

Return:

```text
null
```

when the schema and task require an undetermined value to remain empty.

---

## 6. Validation

LLM output should not always be trusted blindly.

A reliable system can use:

```text
LLM
 ↓
Structured output
 ↓
Deterministic validation
 ↓
Decision
```

---

## 7. Retry

Retry when the problem is potentially correctable.

```text
Source contains required information
        ↓
Result needs correction
        ↓
RETRY
```

---

## 8. Do Not Retry

Do not retry when the source itself lacks the information.

```text
Information does not exist
        ↓
Another LLM call cannot recover it
        ↓
DO_NOT_RETRY
```

---

## 9. Human Review

Human review is appropriate when the system cannot safely resolve an important issue.

Examples:

* Important information is missing.
* Information is ambiguous.
* Documents are unreadable.
* Important fields conflict.
* Validation repeatedly fails.
* The system cannot reliably determine the answer.
* The decision is high-risk.

Simple rule:

```text
Reliable automated decision
        ↓
ACCEPT

Uncertain / unsafe automated decision
        ↓
HUMAN_REVIEW
```

---

## 10. Retry Limits

Retries must have a maximum limit.

```text
Attempt 1
   ↓
Retry 1
   ↓
Retry 2
   ↓
Stop
   ↓
Human review
```

This prevents unlimited API calls and unnecessary cost.

---

## 11. Fallback Models

A system can use:

```text
Primary model
      ↓
Validation failure
      ↓
Fallback model
```

For example:

```text
Claude Haiku → primary
Claude Sonnet → fallback
```

Our fallback test simulated the validation failure using Python.

---

## 12. Cost Control

LLM calls consume tokens and may cost money.

Therefore:

```text
Already correct
→ NO_API_CALL

Correctable problem
→ RETRY_WITH_LLM

Information doesn't exist
→ DO_NOT_RETRY
```

The goal is not simply to call the LLM repeatedly.

The goal is to call it **only when useful**.

---

# Overall Project Flow

The concepts can be combined into a reliable extraction architecture:

```text
                    Document
                       ↓
                LLM / Claude
                       ↓
              Structured Output
                       ↓
                  Validation
                       ↓
             ┌─────────┴─────────┐
             ↓                   ↓
          Valid              Invalid
             ↓                   ↓
          ACCEPT          Can it be fixed?
                              ↓
                       ┌──────┴──────┐
                       ↓             ↓
                      YES            NO
                       ↓             ↓
                     RETRY       HUMAN_REVIEW
                       ↓
                  Retry limit
                       ↓
                 HUMAN_REVIEW
```

---

# Key FDE Engineering Lesson

The most important lesson from this project is:

> **An LLM should be part of a controlled system, not the entire system.**

A production workflow can combine:

```text
LLM
+
Structured schema
+
Validation
+
Retry rules
+
Retry limits
+
Cost controls
+
Human review
+
Error handling
```

This makes the application more reliable, predictable, and easier to operate.

---

# Anthropic API Usage Summary

| File                       | Anthropic API used? | Notes                                |
| -------------------------- | ------------------- | ------------------------------------ |
| `structured_extract.py`    | ✅ Yes               | Structured extraction                |
| `structured_extract2.py`   | ✅ Yes               | Few-shot prompting                   |
| `batch_handling.py`        | ✅ Yes               | Batch-style processing               |
| `targeted_retry.py`        | ✅ Yes               | Targeted correction                  |
| `confidence_review.py`     | ✅ Yes               | Human-review decision                |
| `stratified_review.py`     | ✅ Yes               | Segment analysis                     |
| `selective_retry.py`       | ✅ Yes               | Retry decision                       |
| `cost_control.py`          | ✅ Yes               | API-call decision                    |
| `structured_validation.py` | ✅ Yes               | Claude extraction; Python validation |
| `retry_limit.py`           | ✅ Yes               | Multiple Claude calls                |
| `fallback_model.py`        | ✅ Yes               | Primary + fallback Claude calls      |
| `error_handling.py`        | ⚠️ API contacted    | Deliberately invalid test key        |

---

# Final Project Status

## Completed

* ✅ Structured extraction
* ✅ Pydantic schema
* ✅ Multi-document extraction
* ✅ Few-shot prompting
* ✅ Ambiguous data handling
* ✅ Batch-processing concept
* ✅ Targeted retry
* ✅ Human review
* ✅ Segment-level accuracy
* ✅ Selective retry
* ✅ Cost control
* ✅ Deterministic validation
* ✅ Retry limits
* ✅ Fallback model
* ✅ API error handling

## Final takeaway

Project 09 demonstrates how to move from:

```text
"Ask Claude and trust the answer"
```

to:

```text
"Ask Claude → structure the result → validate it →
retry only when useful → control cost → involve a human when necessary."
```

This is the foundation of building reliable LLM-powered systems as an FDE.

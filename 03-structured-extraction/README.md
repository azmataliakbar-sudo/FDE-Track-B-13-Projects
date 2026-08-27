# Project 03 — Structured Extraction

## Project Purpose

This project teaches how to build a reliable structured-extraction workflow that converts **unstructured customer messages into structured data**.

The main goal is not simply to extract information. The system must also handle:

- Missing information
- Nullable fields
- Ambiguous information
- Unsupported information
- Controlled issue categories
- `other` + detail
- `unclear`
- Field descriptions
- Normalization
- Valid and invalid structured output
- Few-shot examples
- Edge-case testing
- Validation
- Human review
- Batch processing
- A complete extraction → normalization → validation → human-review pipeline

### Core Safety Rule

> **Never invent information that the customer did not provide.**

If information is absent, the system should use `None`/`null` where allowed.

If the structured result is unclear or unsafe to process automatically, it should be referred to human support.

---

# Project Structure

```text
03-structured-extraction
└── src
    ├── extractor.py
    ├── schema.py
    ├── extractor2.py
    ├── schema2.py
    ├── extractor3.py
    ├── schema3.py
    ├── schema4.py
    ├── validation1.py
    ├── examples.py
    ├── edge_cases.py
    ├── validator.py
    ├── human_review.py
    ├── batch.py
    ├── normalization.py
    └── pipeline.py

The earlier versions are intentionally kept as records of the learning progression rather than being deleted.

Step 1 — Basic Structured Extraction
File

src/extractor.py

Purpose

The first version demonstrates the basic idea of converting a customer message into structured fields.

The initial fields are:

name
order_id
product
issue

Missing information is represented by None.

Test Command
python src\extractor.py
Test Message
Hi, my name is Ali. My order #1001 hasn't arrived. I ordered wireless headphones.
Expected Output
Structured Extraction
---------------------
Customer message: Hi, my name is Ali. My order #1001 hasn't arrived. I ordered wireless headphones.

Extracted data:
{'name': 'Ali', 'order_id': '1001', 'product': 'wireless headphones', 'issue': "Order hasn't arrived"}
Concept Learned

The system can identify information from an unstructured customer message and place it into a predictable structure.

The first version also exposed an important issue: the original code did not initially identify the delivery problem correctly until the extraction rule was added.

Step 2 — Basic Schema
File

src/schema.py

Purpose

Defines the initial structured-output shape.

Test Command
python src\schema.py
Output
Structured Extraction Schema
-----------------------------
{'name': 'string or null', 'order_id': 'string or null', 'product': 'string or null', 'issue': 'string or null'}
Concept Learned

A schema defines what fields the structured output should contain and what kind of value each field can hold.

Step 3 — Required and Nullable Fields
File

src/schema.py

Purpose

The same file was extended to explicitly demonstrate required and nullable fields.

Test Command
python src\schema.py
Output
Required Fields
----------------
['name', 'order_id', 'product', 'issue']

Nullable Fields
----------------
['name', 'order_id', 'product', 'issue']
Concept Learned

A field can be required in the output structure while still being nullable.

For example:

{
    "name": None,
    "order_id": "1001",
    "product": None,
    "issue": "delivery"
}

The name and product fields are still present even though their values are unavailable.

Step 4 — Issue Categories and other
File

src/schema2.py

Purpose

Introduces controlled issue categories and the other category.

Test Command
python src\schema2.py
Output
Issue Categories
----------------
['delivery', 'damaged', 'wrong_item', 'other']

Other Example
-------------
{'issue': 'other', 'detail': 'Customer received an item with missing accessories'}
Concept Learned

The system should not invent arbitrary issue categories.

If a problem is clearly described but does not fit the predefined categories, it can use:

issue = other

and preserve the explanation in:

detail
Step 5 — Structured Extraction Version 2
File

src/extractor2.py

Purpose

Adds issue classification and detail extraction.

Test Command
python src\extractor2.py
Test Message
Hi, my name is Ali. My order #1001 hasn't arrived. I ordered wireless headphones.
Output
Structured Extraction - Version 2
----------------------------------
Customer message: Hi, my name is Ali. My order #1001 hasn't arrived. I ordered wireless headphones.

Extracted data:
{'name': 'Ali', 'order_id': '1001', 'product': 'wireless headphones', 'issue': 'delivery', 'detail': "Order hasn't arrived"}
Additional Test
Hi, my name is Sara. My order #1002 arrived, but it has missing accessories. I ordered a laptop.
Output
{'name': 'Sara', 'order_id': '1002', 'product': 'a laptop', 'issue': 'other', 'detail': 'Customer received an item with missing accessories'}
Concept Learned

A customer message can be mapped into:

issue → category
detail → explanation

This keeps the structured category controlled while preserving useful customer information.

Step 6 — Unclear Information
Files

src/schema3.py

src/extractor3.py

Purpose

Introduces the unclear category.

Schema Test Command
python src\schema3.py
Output
Issue Categories
----------------
['delivery', 'damaged', 'wrong_item', 'other', 'unclear']

Unclear Example
---------------
{'issue': 'unclear', 'detail': None}
Extraction Test Command
python src\extractor3.py
Example
Hi, my order #1003 has a problem.
Output
{'name': None, 'order_id': '1003', 'product': None, 'issue': 'unclear', 'detail': None}
Concept Learned

If the customer says there is a problem but does not explain what the problem is, the system must not guess.

Instead:

issue = unclear
detail = None
Step 7 — Multiple Extraction Tests
File

src/extractor3.py

Purpose

Tests different combinations of complete and incomplete information.

Test Command
python src\extractor3.py
Test Cases
Test 1 — Complete delivery information
Hi, my name is Ali. My order #1001 hasn't arrived. I ordered wireless headphones.

Result:

{'name': 'Ali', 'order_id': '1001', 'product': 'wireless headphones', 'issue': 'delivery', 'detail': "Order hasn't arrived"}
Test 2 — other issue
Hi, my name is Sara. My order #1002 arrived, but it has missing accessories. I ordered a laptop.

Result:

{'name': 'Sara', 'order_id': '1002', 'product': 'a laptop', 'issue': 'other', 'detail': 'Customer received an item with missing accessories'}
Test 3 — Unclear issue
Hi, my order #1003 has a problem.

Result:

{'name': None, 'order_id': '1003', 'product': None, 'issue': 'unclear', 'detail': None}
Test 4 — Missing name and product
Hi, my order #1004 hasn't arrived. I ordered a phone.

Result:

{'name': None, 'order_id': '1004', 'product': 'a phone', 'issue': 'delivery', 'detail': "Order hasn't arrived"}
Test 5 — Missing order ID and issue
Hi, my name is Ahmed. I ordered a tablet.

Result:

{'name': 'Ahmed', 'order_id': None, 'product': 'a tablet', 'issue': 'unclear', 'detail': None}
Test 6 — Missing product
Hi, my name is Fatima. My order #1006 hasn't arrived.

Result:

{'name': 'Fatima', 'order_id': '1006', 'product': None, 'issue': 'delivery', 'detail': "Order hasn't arrived"}
Test 7 — Punctuation problem
Hi, my name is Bilal. My order #1007. I ordered a keyboard.

Initial result:

{'name': 'Bilal', 'order_id': '1007.', 'product': 'a keyboard', 'issue': 'unclear', 'detail': None}
Concept Learned

This test discovered a normalization problem:

'1007.'

should represent:

'1007'

This led to the normalization stage.

Step 8 — Field Descriptions
File

src/schema4.py

Purpose

Adds clear descriptions for each field so the intended behavior is explicit.

Test Command
python src\schema4.py
Output
Field Descriptions
------------------
name: The customer's name. Use null if the customer's name is not provided.
order_id: The customer's order number. Return only the order number without surrounding punctuation. Use null if no order number is provided.
product: The product mentioned by the customer. Use null if no product is identified.
issue: The customer's issue category. Use delivery, damaged, wrong_item, other, or unclear.
detail: Additional detail about the issue. Use null when there is no specific detail or when the issue is unclear.
Concept Learned

Field descriptions reduce ambiguity.

For example, the description for order_id explicitly says:

Return only the order number without surrounding punctuation.

This establishes the intended normalized output.

Step 9 — Valid vs Invalid Structured Output
File

src/validation1.py

Purpose

Demonstrates the difference between an allowed issue category and an unsupported value.

Test Command
python src\validation1.py
Valid Output
{'name': 'Ali', 'order_id': '1001', 'product': 'wireless headphones', 'issue': 'delivery', 'detail': "Order hasn't arrived"}

Result:

Is issue valid?
True
Reason: 'delivery' matches one of the allowed ISSUE_CATEGORIES.
Invalid Output
{'name': 'Ali', 'order_id': '1001', 'product': 'wireless headphones', 'issue': 'shipping_problem', 'detail': "Order hasn't arrived"}

Result:

Is issue valid?
False
Reason: 'shipping_problem' is not in ISSUE_CATEGORIES.
Concept Learned

An output can be syntactically structured but still be invalid because its value is outside the allowed schema categories.

Step 10 — Few-Shot Examples
File

src/examples.py

Purpose

Demonstrates examples that show the expected relationship between customer messages and structured outputs.

Test Command
python src\examples.py
Example 1
Customer message: My order #1001 hasn't arrived.
Expected output: {'order_id': '1001', 'issue': 'delivery', 'detail': "Order hasn't arrived"}
Reason: The customer clearly says the order has not arrived, so the issue is delivery.
Example 2
Customer message: My order #1002 arrived, but it has missing accessories.
Expected output: {'order_id': '1002', 'issue': 'other', 'detail': 'Customer received an item with missing accessories'}
Reason: The customer clearly describes a problem, but it does not match the predefined delivery, damaged, or wrong_item categories, so it is other.
Example 3
Customer message: My order #1003 has a problem.
Expected output: {'order_id': '1003', 'issue': 'unclear', 'detail': None}
Reason: The customer says there is a problem but does not explain what the problem is, so the issue is unclear.
Concept Learned

Few-shot examples demonstrate desired behavior using concrete input/output pairs.

They are especially useful for showing how the system should behave with:

Clear information
other
unclear
Step 11 — Edge Cases
File

src/edge_cases.py

Purpose

Tests missing, ambiguous, and unsupported information.

Test Command
python src\edge_cases.py
Test 1 — Missing Information
Customer message: My order #2001 hasn't arrived.
Expected output: {'name': None, 'order_id': '2001', 'product': None, 'issue': 'delivery', 'detail': "Order hasn't arrived"}
Reason: The order ID and delivery problem are present, but the customer name and product are not provided, so those fields are null.
Test 2 — Ambiguous Information
Customer message: Something is wrong with my order #2002.
Expected output: {'name': None, 'order_id': '2002', 'product': None, 'issue': 'unclear', 'detail': None}
Reason: The customer says there is a problem but does not explain what the problem is, so the issue is unclear.
Test 3 — Unsupported Information
Customer message: My order #2003 arrived, but the box was wet.
Expected output: {'name': None, 'order_id': '2003', 'product': None, 'issue': 'other', 'detail': 'The box was wet when it arrived.'}
Reason: The customer clearly describes a problem, but a wet box does not match the predefined delivery, damaged, or wrong_item categories, so it is other and the detail is preserved.
Concept Learned

The system should behave safely when the customer's message does not perfectly match the expected information.

Step 12 — Structured Output Validator
File

src/validator.py

Purpose

Performs a validation check on structured output.

Test Command
python src\validator.py
Valid Output
Validation: PASSED
Reason: All required fields are present and the issue matches ISSUE_CATEGORIES.
Invalid Output
Validation: FAILED
Reason: Invalid issue 'shipping_problem'. It is not in ISSUE_CATEGORIES.
Concept Learned

Validation checks whether the generated structured result follows the defined schema rules.

Important distinction:

Validation PASSED does not automatically mean the case can be processed without human review.

An output can be structurally valid but still be unclear.

Step 13 — Human Review
File

src/human_review.py

Purpose

Determines whether a structured result needs human attention.

Test Command
python src\human_review.py
Test 1 — Clear Delivery Issue
Human Review: NOT REQUIRED
Reason: The extracted issue is clear and no review condition was triggered.
Test 2 — Unclear Issue
Human Review: REQUIRED
Reason: The issue is unclear and requires a human to determine the customer's problem.
Test 3 — Other Issue
Human Review: REQUIRED
Reason: The issue is outside the predefined categories and should be reviewed.
Concept Learned

Human review is a safety gate.

A structured result can pass schema validation but still require a human because the available information is insufficient or the issue needs interpretation.

Step 14 — Batch Processing
File

src/batch.py

Purpose

Processes multiple customer messages as a batch instead of testing only one message.

Test Command
python src\batch.py
Test 1
Customer message: Hi, my name is Ali. My order #4001 hasn't arrived. I ordered headphones.
Extracted data: {'name': 'Ali', 'order_id': '4001', 'product': 'headphones', 'issue': 'delivery', 'detail': "Order hasn't arrived"}
Human Review: NOT REQUIRED
Reason: The issue is clearly identified.
Test 2
Customer message: My order #4002 arrived, but it has missing accessories.
Extracted data: {'name': None, 'order_id': '4002', 'product': None, 'issue': 'other', 'detail': 'Customer received an item with missing accessories'}
Human Review: REQUIRED
Reason: The issue is outside the predefined categories.
Test 3
Customer message: Something is wrong with my order #4003.
Extracted data: {'name': None, 'order_id': '4003.', 'product': None, 'issue': 'unclear', 'detail': None}
Human Review: REQUIRED
Reason: The issue is unclear.
Concept Learned

Batch processing applies the same extraction and review logic to multiple messages.

It also exposed the punctuation problem again:

'4003.'

which led to normalization.

Step 15 — Order ID Normalization
File

src/normalization.py

Purpose

Cleans sentence punctuation from order IDs while preserving missing values as None.

Test Command
python src\normalization.py
Test 1
Customer message: My order #4001.
Input order_id: '4001.'
Expected output: '4001'
Actual output: '4001'
Reason: The period is sentence punctuation, not part of the order ID, so it is removed.
Result: PASSED
Test 2
Customer message: My order #4002
Input order_id: '4002'
Expected output: '4002'
Actual output: '4002'
Reason: There is no surrounding punctuation, so the order ID remains unchanged.
Result: PASSED
Test 3
Customer message: My order #4003!
Input order_id: '4003!'
Expected output: '4003'
Actual output: '4003'
Reason: The exclamation mark is surrounding punctuation, not part of the order ID, so it is removed.
Result: PASSED
Test 4 — Missing Order ID
Customer message: No order ID was provided.
Input order_id: None
Expected output: None
Actual output: None
Reason: No order ID is provided, so the input is None. The function correctly keeps the value as None instead of inventing an order ID. Because the expected output and actual output are both None, the test passes.
Result: PASSED
Concept Learned

Normalization converts extracted values into the expected clean format.

Most importantly:

Missing value → None

It must not invent a value.

Step 16 — Complete Pipeline
File

src/pipeline.py

Purpose

Combines the major stages into one workflow:

Customer message
       ↓
Extraction
       ↓
Normalization
       ↓
Validation
       ↓
Human Review
       ↓
Safe continuation or human support
Test Command
python src\pipeline.py
Test 1 — Clear Delivery Issue

Expected behavior:

Validation: PASSED
Reason: All required fields are present and the issue matches ISSUE_CATEGORIES.
Human Review: NOT REQUIRED
Reason: Validation passed and the information is clear enough for automated processing.
Why?

The customer provides enough clear information to process the request safely.

Test 2 — Unclear Issue

Expected behavior:

Validation: PASSED
Human Review: REQUIRED
Reason: The issue is unclear and requires human support.
Why?

unclear is a valid category in the schema, so validation passes.

However, the customer's actual problem is unknown, so human support is required.

Test 3 — Missing Order ID

Expected behavior:

Validation: PASSED
Human Review: REQUIRED
Why?

The schema allows missing information as None.

Therefore the structured output can still be valid.

However, without an order ID, the support process may not be able to identify the customer's order, so human support may be required.

Test 4 — Invalid Issue Category

Example:

issue = "shipping_problem"

But the allowed categories are:

delivery
damaged
wrong_item
other
unclear

Expected behavior:

Validation: FAILED
Reason: Invalid issue 'shipping_problem'. It is not in ISSUE_CATEGORIES.
Human Review: REQUIRED
Reason: Validation failed, so the structured output cannot be safely processed automatically.
Why?

shipping_problem is not an allowed schema value.

Therefore the structured output violates the schema.

Human review is required because the system must not automatically process invalid structured data.

Important Distinction — Validation vs Human Review

These two stages answer different questions.

Validation
Does the structured output follow the schema?

Example:

issue = unclear

unclear is allowed.

Therefore:

Validation: PASSED
Human Review
Is the information sufficiently clear and safe to continue automatically?

The same:

issue = unclear

can therefore produce:

Human Review: REQUIRED
Therefore
Validation PASSED + Human Review REQUIRED

is completely possible.

Likewise:

Validation FAILED + Human Review REQUIRED

is also correct.

Complete Project Flow
             Customer Message
                    ↓
             Structured Extraction
                    ↓
               Normalization
                    ↓
                Validation
                    ↓
          ┌─────────┴─────────┐
          │                   │
       PASSED               FAILED
          │                   │
          ↓                   ↓
   Human Review Check     HUMAN REVIEW
          │
     ┌────┴────┐
     │         │
   CLEAR     UNCLEAR
     │         │
     ↓         ↓
 Continue   HUMAN REVIEW
Main Rules Learned
Rule 1 — Never Invent

If the customer does not provide information:

None

should be used where the schema allows it.

Rule 2 — Use Controlled Categories

Issue values must come from:

ISSUE_CATEGORIES = [
    "delivery",
    "damaged",
    "wrong_item",
    "other",
    "unclear",
]
Rule 3 — Use other Carefully

When the problem is clear but does not fit the predefined categories:

issue = other
detail = explanation
Rule 4 — Use unclear When Necessary

When the customer says there is a problem but does not explain it:

issue = unclear
detail = None

Do not guess.

Rule 5 — Normalize Extracted Values

For example:

'4001.'

becomes:

'4001'

because the period is sentence punctuation.

Rule 6 — Validation and Human Review Are Different

Validation checks schema correctness.

Human review checks whether the case is safe and sufficiently clear for automatic handling.

Rule 7 — Test Both Success and Failure

A reliable test suite should include:

Valid → PASSED
Invalid → FAILED
Missing → handled safely
Ambiguous → human review
Unsupported → other/review
Project 03 Completion Checklist
 Structured extraction
 Schema design
 Required fields
 Nullable fields
 None for missing information
 other category
 other + detail
 unclear category
 Field descriptions
 Valid output testing
 Invalid output testing
 Few-shot examples
 Missing-information tests
 Ambiguous-information tests
 Unsupported-information tests
 Validation
 Normalization
 Human review
 Batch processing
 Combined pipeline
 Human-review safety gate
Testing Philosophy

This project follows the working method:

One step
   ↓
Create file
   ↓
Run
   ↓
Observe output
   ↓
Understand
   ↓
Test
   ↓
Move forward

The earlier files remain in the project because they document how the structured-extraction design evolved from a simple extractor into a safer pipeline.
"""

path = Path("/mnt/data/README.md")
path.write_text(readme, encoding="utf-8")
print(f"Created: {path}")
print(f"Size: {path.stat().st_size} bytes")
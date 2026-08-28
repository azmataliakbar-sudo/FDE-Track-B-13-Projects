# Refined Task — Explicit Instructions

Build a small Python order-processing module.

## Requirements

### 1. Input

An order is a list of items.

Each item must contain:

* `name`: non-empty string
* `price`: number greater than or equal to 0
* `quantity`: positive integer

### 2. Empty Orders

An empty order is invalid.

The processor must raise a clear `ValueError` explaining that an order must contain at least one item.

### 3. Validation

Reject an item when:

* `name` is missing or empty
* `price` is negative
* `quantity` is zero or negative
* a required field is missing

The error should identify the validation problem clearly.

### 4. Calculation

For every valid item:

`item total = price × quantity`

The order total is the sum of all item totals.

### 5. Currency

Use USD for display.

Display monetary totals with exactly two decimal places.

### 6. Output

The processing function should return the numeric order total.

A simple command-line demonstration should print the formatted total.

### 7. Scope

Do not add:

* database storage
* web interface
* external APIs
* authentication
* unnecessary frameworks

Keep the implementation small and focused.

### 8. Testing

Create automated tests covering:

1. A normal order.
2. Multiple quantities.
3. Multiple items.
4. Empty order.
5. Negative price.
6. Zero quantity.
7. Negative quantity.
8. Missing required field.

### Acceptance Criteria

The implementation is acceptable only when:

* all required validation rules are enforced;
* invalid orders produce clear errors;
* valid orders calculate the correct total;
* the command-line demonstration produces the expected formatted output;
* all automated tests pass.

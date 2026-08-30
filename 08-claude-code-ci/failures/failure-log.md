# Intentional Failure Log

## Failure 1 — Missing User

### Defect

`get_user_profile()` returns `None` when the requested user does not exist, but `run_job()` assumes a profile is always returned.

### Observable Symptom

Running the application with an unknown user produces:

`TypeError: 'NoneType' object is not subscriptable`

### Diagnosis

The code dereferences `profile["name"]` without checking whether `profile` is `None`.

### Repair

Validate the profile before accessing its fields and return a controlled error when the user does not exist.

---

## Failure 2 — Empty Item List

### Defect

`calculate_average_price()` divides by the number of items without checking whether the list is empty.

### Observable Symptom

Running the application with an empty item list produces:

`ZeroDivisionError: division by zero`

### Diagnosis

`len(items)` is zero, so the average calculation performs division by zero.

### Repair

Handle an empty item list before calculating the average and return a controlled result or error.

---

## Failure 3 — Hard-Coded Secret

### Defect

An API key is stored directly in the source code.

### Observable Symptom

The source contains:

`API_KEY = "sk-test-intentionally-insecure-key"`

### Diagnosis

A credential embedded in source code can be exposed through the repository and should not be treated as a secure secret-management mechanism.

### Repair

Remove the hard-coded credential and obtain the secret from an appropriate runtime secret or environment-variable mechanism.

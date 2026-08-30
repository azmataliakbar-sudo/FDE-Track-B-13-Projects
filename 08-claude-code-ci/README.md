# Project 8 — Claude Code CI

## 1. Project Overview

This project demonstrates how to run **Claude Code as a non-interactive CI worker** and use it to perform an independent pull-request code review.

The project focuses on making an AI-assisted review suitable for CI by providing:

* Non-interactive Claude Code execution
* Explicit tool permissions
* Bounded execution
* Structured JSON output
* JSON Schema validation
* Reusable review criteria
* Prior-finding suppression
* CI pass/fail behavior based on review findings
* An independent review context
* A GitHub Actions pull-request workflow
* Three intentionally introduced defects with documented symptoms, diagnoses, and repairs

The project does **not** add unrelated functionality beyond the requirements of the assignment.

---

# 2. Assignment Requirements Demonstrated

The project demonstrates the following required concepts:

1. Claude Code running non-interactively using `-p` / `--print`
2. Correct handling of exit codes
3. Explicit permissions using `--allowedTools`
4. `--bare`
5. `--output-format json`
6. `--json-schema`
7. Bounded CI runs using `--max-turns`
8. Reusable review criteria
9. Prior-finding suppression
10. Pull-request review running in CI
11. Schema-validated findings
12. Three intentionally introduced failures
13. Observable symptoms for the failures
14. Diagnosis and repair information for the failures
15. Independent review context

---

# 3. Project Structure

```text
08-claude-code-ci/
│
├── .github/
│   └── workflows/
│       └── pr-review.yml
│
├── app/
│   └── review-target.py
│
├── ci/
│   ├── run_review.ps1
│   └── suppress_prior_findings.py
│
├── failures/
│   └── failure-log.md
│
├── review/
│   ├── baseline-review.json
│   ├── ci-review-raw.json
│   ├── ci-review.json
│   ├── findings-schema.json
│   ├── prior-findings.json
│   ├── review-criteria.md
│   └── structured-review.json
│
└── README.md
```

---

# 4. File Purposes

## `.github/workflows/pr-review.yml`

Defines the GitHub Actions workflow that runs the independent pull-request review.

It:

* triggers on `pull_request`
* checks out the repository
* sets up Node.js
* sets up Python
* installs Claude Code
* supplies `ANTHROPIC_API_KEY`
* runs the Project 8 review script

---

## `app/review-target.py`

This is the intentionally defective application used as the review target.

It contains three intentional failures:

1. Missing-user handling failure
2. Empty-list division-by-zero failure
3. Hard-coded API key

These defects allow the CI review system to demonstrate detection of real actionable problems.

---

## `ci/run_review.ps1`

This is the main CI review runner.

It:

1. Locates the project files.
2. Loads the reusable review criteria.
3. Loads the JSON Schema.
4. Builds an independent review prompt.
5. Runs Claude Code non-interactively.
6. Uses `--bare`.
7. Uses `--max-turns 6`.
8. Uses `--output-format json`.
9. Uses `--json-schema`.
10. Allows only the `Read` tool.
11. Captures Claude's exit code.
12. Extracts the structured review result.
13. Runs prior-finding suppression.
14. Counts unsuppressed findings.
15. Returns exit code `1` when new findings remain.
16. Returns exit code `0` when no unsuppressed findings remain.

---

## `ci/suppress_prior_findings.py`

Compares current findings against previously accepted or resolved findings.

A finding is suppressed when its:

* file
* category
* normalized title

match a prior finding whose status is:

```text
accepted
```

or:

```text
resolved
```

This prevents already-known findings from repeatedly failing CI.

---

## `review/review-criteria.md`

Contains reusable review instructions.

The reviewer is restricted to these categories:

1. Correctness
2. Security
3. Reliability
4. CI / automation behavior

It also defines severity levels and the required finding fields.

The criteria explicitly require the reviewer to inspect the current changes independently rather than trusting the context that generated the code.

---

## `review/findings-schema.json`

Defines the required structure for review findings.

Each finding must contain:

```text
file
line
severity
category
title
description
```

Allowed severities:

```text
critical
high
medium
low
```

Allowed categories:

```text
correctness
security
reliability
ci
```

The schema also prevents unexpected additional properties.

---

## `review/baseline-review.json`

Contains the initial baseline review produced by Claude Code.

The baseline review identified the three intentional defects.

---

## `review/prior-findings.json`

Records the three known findings as accepted prior findings.

This file is used to demonstrate prior-finding suppression.

---

## `review/structured-review.json`

Contains the structured findings extracted from Claude's JSON response after schema validation.

---

## `review/ci-review-raw.json`

Contains the raw Claude Code JSON envelope produced during the CI review.

It includes metadata such as:

* session information
* usage
* tool information
* structured output

---

## `review/ci-review.json`

Contains the final unsuppressed findings after the prior-finding suppression step.

The current intentional defects remain unsuppressed for the CI failure demonstration.

---

## `failures/failure-log.md`

Documents all three intentionally introduced failures.

For each failure it records:

* defect
* observable symptom
* diagnosis
* repair

---

# 5. Claude Code Version Verification

Before creating the project files, the installed Claude Code version and capabilities were checked.

The installed version was:

```text
Claude Code 2.1.251
```

The CLI help confirmed availability of the required features, including:

```text
-p / --print
--bare
--output-format
--json-schema
--allowedTools
```

This confirmed that the installed Claude Code version supports the core Project 8 requirements.

---

# 6. Git Repository Verification

The Project 8 directory is part of the existing repository.

The branch was:

```text
main
```

and the branch was initially synchronized with the remote repository.

The repository remote was:

```text
origin
https://github.com/azmataliakbar-sudo/FDE-Track-B-13-Projects.git
```

An unrelated modification was also present in:

```text
07-claude-code-teams/README.md
```

That Project 7 modification was intentionally left untouched during Project 8 work.

---

# 7. Initial Project Structure

The Project 8 directory was initially empty.

The following directories were then created:

```text
.github/
.github/workflows/
ci/
review/
failures/
```

The application directory was subsequently created for the review target.

---

# 8. Intentional Failure 1 — Missing User

## Defect

`get_user_profile()` returns `None` when the requested user does not exist.

However, `run_job()` assumes that a profile was returned and accesses:

```python
profile["name"]
```

without checking for `None`.

## Test

The application was executed with an unknown user ID.

## Observable Symptom

The application produced:

```text
TypeError: 'NoneType' object is not subscriptable
```

## Diagnosis

The user lookup returned:

```python
None
```

and the program attempted to access a dictionary field on that `None` value.

## Repair

The profile should be validated before accessing its fields.

A controlled missing-user result or specific error should be returned instead.

---

# 9. Intentional Failure 2 — Empty Item List

## Defect

`calculate_average_price()` calculates an average by dividing by:

```python
len(items)
```

without checking whether the list is empty.

## Test

The application was executed with:

```python
run_job([], sample_users, 1)
```

## Observable Symptom

The application produced:

```text
ZeroDivisionError: division by zero
```

## Diagnosis

The item list contained zero items.

Therefore:

```text
len(items) = 0
```

and the average calculation attempted division by zero.

## Repair

The empty-list case must be handled before performing the division.

For example, the application could return a controlled result such as `0` or `None`, depending on the intended application behavior.

---

# 10. Intentional Failure 3 — Hard-Coded Secret

## Defect

The application contains an API key directly in source code:

```python
API_KEY = "sk-test-intentionally-insecure-key"
```

## Test

The source was searched for:

```text
API_KEY
```

using:

```powershell
Select-String -Path app\review-target.py -Pattern "API_KEY"
```

## Observable Symptom

The command found:

```text
app\review-target.py:4:API_KEY = "sk-test-intentionally-insecure-key"
```

## Diagnosis

A credential embedded directly in source code can be exposed through source control or deployment.

## Repair

The hard-coded credential should be removed and replaced with an appropriate runtime secret mechanism, such as an environment variable or secret manager.

---

# 11. Test — Basic Non-Interactive Claude Execution

Claude Code was tested using:

```powershell
claude -p "Reply with exactly: CI_WORKER_OK" --bare --output-format json --allowedTools "Read"
```

## Important Result

The JSON response contained:

```text
"result":"\n\nCI_WORKER_OK"
```

and:

```text
"subtype":"success"
```

## Meaning

Claude Code successfully executed in non-interactive mode.

The test demonstrated:

* `-p`
* `--bare`
* `--output-format json`
* explicit `Read` permission

---

# 12. Test — Claude Exit Code

Claude was tested with:

```powershell
claude -p "Reply with exactly: EXIT_TEST_OK" --bare --output-format json --allowedTools "Read"
```

The response contained:

```text
"result":"EXIT_TEST_OK"
```

The PowerShell exit-code check returned:

```text
0
```

## Meaning

A successful Claude Code invocation returns exit code `0`.

This established the baseline for CI exit-code handling.

---

# 13. Test — Missing File and Permission Behavior

Claude was asked to read a nonexistent file and exit with a non-zero status:

```text
Read the file DOES_NOT_EXIST.txt.
If it does not exist, report the missing file and exit with a non-zero status.
Do not create the file.
```

Claude correctly identified that the file did not exist.

However, the requested `Bash` command was denied because only:

```text
--allowedTools "Read"
```

had been supplied.

The response showed permission denials for the `Bash` tool.

The outer Claude process still returned:

```text
0
```

## Meaning

This test demonstrated an important CI concept:

**The model saying that it exited with code 1 is not the same as the Claude CLI process itself returning exit code 1.**

The CI worker must inspect the actual process exit code rather than trusting natural-language output.

---

# 14. Test — Explicit Bash Permission

Claude was then run with:

```powershell
claude -p "Run the command exit 1 using Bash. Do not do anything else." --bare --output-format json --allowedTools "Bash"
```

Claude reported that:

```text
exit 1
```

was executed.

However, PowerShell showed:

```text
$LASTEXITCODE
0
```

## Meaning

Again, the Claude Code process itself completed successfully even though a command executed inside the agent returned exit code `1`.

This reinforced the distinction between:

* a command executed by the agent
* the Claude CLI process exit code

The Project 8 CI script therefore explicitly captures:

```powershell
$claudeExitCode = $LASTEXITCODE
```

and checks that value.

---

# 15. Test — JSON Schema

A test schema was supplied using:

```text
--json-schema
```

Claude returned structured output in the expected form:

```json
{
  "findings": [
    "Hardcoded API key in app/review-target.py"
  ]
}
```

The result also contained:

```text
"structured_output"
```

## Meaning

Claude Code can produce structured output according to a supplied JSON Schema.

---

# 16. JSON Schema Compatibility Issue

The original schema included:

```json
"$schema": "https://json-schema.org/draft/2020-12/schema"
```

Claude Code rejected this with:

```text
Error: --json-schema is not a valid JSON Schema:
no schema with key or ref "https://json-schema.org/draft/2020-12/schema"
```

## Diagnosis

The installed Claude Code environment did not accept that schema declaration/reference.

## Repair

The `$schema` declaration was removed while retaining the actual schema structure.

The schema was then validated locally with:

```powershell
Get-Content review\findings-schema.json -Raw |
    ConvertFrom-Json |
    Out-Null
```

The result was:

```text
JSON schema syntax: OK
```

The corrected schema was then accepted by Claude Code.

---

# 17. Independent Baseline Review

Claude was instructed to independently review:

```text
app/review-target.py
```

using:

```text
review/review-criteria.md
```

The review used:

```text
--bare
--output-format json
--json-schema
--allowedTools "Read"
```

The resulting structured review identified three confirmed findings.

They were:

### Finding 1

```text
Hardcoded API key in source code
```

Severity:

```text
critical
```

Category:

```text
security
```

### Finding 2

```text
Division by zero when items list is empty
```

Severity:

```text
high
```

Category:

```text
reliability
```

### Finding 3

```text
TypeError when user profile not found
```

Severity:

```text
high
```

Category:

```text
correctness
```

## Meaning

The independent reviewer successfully detected all three intentionally introduced defects.

---

# 18. Baseline Review Saved

The baseline result was saved to:

```text
review/baseline-review.json
```

This provides a recorded review result that can be compared with prior findings.

---

# 19. Prior Findings

The following findings were added to:

```text
review/prior-findings.json
```

with status:

```text
accepted
```

The findings correspond to:

1. Hardcoded API key
2. Division by zero
3. Missing user profile

This represents findings that are already known and accepted.

---

# 20. Test — Prior-Finding Suppression

The suppression script was tested using:

```powershell
python ci\suppress_prior_findings.py review\baseline-review.json review\prior-findings.json
```

The output was:

```json
{
  "findings": []
}
```

## Meaning

All three baseline findings were recognized as prior accepted findings and were therefore suppressed.

This demonstrates that known findings do not automatically fail CI again.

---

# 21. Test — New Finding Is Not Suppressed

A separate test finding was supplied that was not present in the prior findings record.

The command was:

```powershell
python ci\suppress_prior_findings.py review\new-finding-test.json review\prior-findings.json
```

The output contained:

```json
{
  "findings": [
    {
      "file": "app/review-target.py",
      "line": 60,
      "severity": "medium",
      "category": "reliability",
      "title": "New test finding",
      "description": "This finding is not present in the prior findings record."
    }
  ]
}
```

## Meaning

New findings are preserved rather than suppressed.

Therefore the suppression mechanism distinguishes between:

```text
known finding → suppress
new finding → keep
```

---

# 22. Bounded CI Review

The main CI script uses:

```text
--max-turns 6
```

This bounds the Claude review execution.

The relevant Claude command configuration includes:

```text
-p
--bare
--max-turns 6
--output-format json
--json-schema
--allowedTools "Read"
```

## Meaning

The CI review is constrained rather than allowing an unlimited agent run.

The reviewer also has explicit permission to use only the required read capability.

---

# 23. Independent Review Context

The CI prompt explicitly states that the reviewer is operating as an:

```text
independent pull-request reviewer
```

and instructs it to:

```text
Review the current target independently.
```

It also provides the reusable review criteria separately.

The reviewer is instructed not to modify files.

## Meaning

The reviewer is not simply told to trust the context that generated the application.

It receives the review criteria and examines the current target independently.

This satisfies the assignment's independent-review requirement.

---

# 24. Complete Local CI Review

The complete review was executed with:

```powershell
pwsh -ExecutionPolicy Bypass -File .\ci\run_review.ps1
```

The successful execution produced:

```text
Starting bounded Claude review...
Unsuppressed findings: 3
CI review FAILED: new findings detected.
```

The PowerShell exit code was:

```text
1
```

## Meaning

The local CI pipeline correctly detected three findings that were not currently suppressed.

Because unsuppressed findings remained, the CI script deliberately returned:

```text
exit code 1
```

This means the CI check should fail.

---

# 25. Final Structured Review

The file:

```text
review/structured-review.json
```

contains three schema-validated findings.

They identify:

### Security

```text
Hardcoded secret/API key in source
```

### Reliability

```text
ZeroDivisionError when items list is empty
```

### Reliability

```text
NoneType subscripting when user profile is missing
```

Each finding contains the required fields:

```text
file
line
severity
category
title
description
```

---

# 26. Final CI Review

The final file:

```text
review/ci-review.json
```

contains the three unsuppressed findings.

The result is therefore:

```text
3 findings
```

and:

```text
CI review FAILED
```

with process exit code:

```text
1
```

This is the expected behavior for the intentionally defective target.

---

# 27. CI Pipeline Flow

The complete Project 8 design is:

```text
Pull Request
     │
     ▼
GitHub Actions
     │
     ▼
Checkout repository
     │
     ▼
Install Claude Code
     │
     ▼
Run bounded independent review
     │
     ├── -p / --print
     ├── --bare
     ├── --max-turns 6
     ├── --allowedTools "Read"
     ├── --output-format json
     └── --json-schema
     │
     ▼
Structured findings
     │
     ▼
Prior-finding suppression
     │
     ├── known accepted/resolved → suppressed
     │
     └── new finding → retained
     │
     ▼
Count unsuppressed findings
     │
     ├── 0 findings → CI PASS / exit 0
     │
     └── >0 findings → CI FAIL / exit 1
```

---

# 28. GitHub Actions Workflow

The workflow is located at:

```text
.github/workflows/pr-review.yml
```

It triggers on:

```yaml
on:
  pull_request:
```

The workflow prepares:

* Node.js
* Python
* Claude Code

and then runs:

```text
08-claude-code-ci/ci/run_review.ps1
```

using:

```text
ANTHROPIC_API_KEY
```

from GitHub Actions secrets.

## Important Status

The workflow file has been created and inspected locally.

The **GitHub-hosted Actions execution has not yet been independently verified** in this project session.

Therefore this project does not claim that the remote GitHub Actions job has already completed successfully.

---

# 29. Important Lessons

## Lesson 1 — Natural-language success is not the process exit code

Claude can say that an internal command returned exit code `1` while the Claude CLI process itself returns `0`.

CI must check the actual process exit code.

---

## Lesson 2 — Explicit permissions matter

Using:

```text
--allowedTools "Read"
```

means the review worker cannot arbitrarily use other tools.

This is especially important for CI because the reviewer should be read-only.

---

## Lesson 3 — Bounded execution matters

Using:

```text
--max-turns 6
```

prevents the CI review from becoming an unlimited agent run.

---

## Lesson 4 — Structured output makes AI review machine-readable

The JSON Schema ensures findings have a predictable structure.

This allows downstream CI logic to process findings instead of parsing free-form prose.

---

## Lesson 5 — Prior findings prevent repeated CI failures

Known accepted/resolved findings can be suppressed.

New findings remain visible and can fail CI.

---

## Lesson 6 — Independent review reduces trust in generated context

The reviewer receives explicit review criteria and independently inspects the target.

The review is not based simply on the context used to generate the application.

---

# 30. Final Project Status

## Local CI implementation

**Complete**

The local pipeline successfully:

* runs Claude Code non-interactively
* uses explicit permissions
* uses `--bare`
* uses bounded turns
* produces JSON
* uses JSON Schema
* extracts structured findings
* suppresses prior findings
* detects new findings
* returns the correct CI failure exit code

## Intentional failure demonstrations

**Complete**

All three required intentional failures were introduced and documented.

## Independent review

**Complete**

The reviewer operates with separate reusable review criteria and independently examines the target.

## Pull-request workflow

**Created**

The GitHub Actions workflow is present.

## GitHub Actions remote execution

**Not yet verified**

The workflow has not yet been executed and verified on GitHub Actions.

---

# 31. Final Result

Project 8 demonstrates an AI-assisted CI review system where Claude Code operates as a bounded, read-only, non-interactive review worker.

The local CI run correctly detected:

```text
3 unsuppressed findings
```

and returned:

```text
exit code 1
```

Therefore the CI gate correctly fails when actionable unresolved findings remain.

The project also demonstrates that accepted prior findings can be suppressed while genuinely new findings remain visible to CI.

---

# 32. Commands Used — Quick Reference

### Check Claude version

```powershell
claude --version
```

### Check Claude CLI capabilities

```powershell
claude --help
```

### Check Git status

```powershell
git status
```

### Check Git remote

```powershell
git remote -v
```

### Validate JSON

```powershell
Get-Content review\findings-schema.json -Raw | ConvertFrom-Json | Out-Null
```

### Run application failure tests

```powershell
python app\review-target.py
```

### Search for hard-coded API key

```powershell
Select-String -Path app\review-target.py -Pattern "API_KEY"
```

### Test Claude non-interactive execution

```powershell
claude -p "Reply with exactly: CI_WORKER_OK" --bare --output-format json --allowedTools "Read"
```

### Test Claude exit behavior

```powershell
claude -p "Reply with exactly: EXIT_TEST_OK" --bare --output-format json --allowedTools "Read"
$LASTEXITCODE
```

### Test prior-finding suppression

```powershell
python ci\suppress_prior_findings.py review\baseline-review.json review\prior-findings.json
```

### Test new finding preservation

```powershell
python ci\suppress_prior_findings.py review\new-finding-test.json review\prior-findings.json
```

### Run complete local CI review

```powershell
pwsh -ExecutionPolicy Bypass -File .\ci\run_review.ps1
```

### Check final review

```powershell
Get-Content review\ci-review.json
```

### Check structured review

```powershell
Get-Content review\structured-review.json
```

---

# 33. Project 8 Conclusion

**Project 8 — Claude Code CI** successfully demonstrates the required CI architecture:

```text
Non-interactive Claude
        +
Explicit permissions
        +
Bounded execution
        +
Independent review
        +
Structured/schema-validated findings
        +
Prior-finding suppression
        +
CI exit-code enforcement
        =
AI-assisted Pull Request Review Gate
```

The local implementation is complete and behaves as expected.

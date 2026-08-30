# Pull Request Review Criteria

## Purpose

Review the pull request changes independently and identify actionable defects.

## Review Categories

Report findings only when they belong to one of these categories:

1. Correctness
2. Security
3. Reliability
4. CI / automation behavior

## Severity

- critical: A severe defect that can cause major security, data, or system failure.
- high: A defect that can cause incorrect behavior, failed CI, or significant reliability/security problems.
- medium: A real defect with meaningful but limited impact.
- low: A minor issue that is still actionable.

## Finding Requirements

Each finding must include:

- file
- line
- severity
- category
- title
- description

Do not report:

- stylistic preferences
- speculative concerns without evidence
- issues outside the changed code
- duplicate findings for the same underlying problem

## Prior Findings

If a finding is already documented as resolved or accepted in the prior review record, do not report it again unless the current change introduces a new instance of the same problem.

## Review Principle

The reviewer must inspect the current changes independently. Do not assume that the code-generation context was correct.

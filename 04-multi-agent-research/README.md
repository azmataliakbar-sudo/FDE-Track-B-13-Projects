# Project 04 — Multi-Agent Research

A multi-agent research pipeline demonstrating parallel subagents, structured provenance, timeout handling, partial results, and conflicting credible sources.

## Requirements Demonstrated

* Parallel research subagents
* Structured provenance
* Simulated timeout
* Preservation of partial results
* Conflicting credible sources
* Source attribution
* Publication dates

## Project Structure

```text
04-multi-agent-research/
├── data/
│   └── sources.json
├── src/
│   ├── agents.ts
│   ├── research.ts
│   └── types.ts
├── tests/
│   └── research.test.ts
├── .gitignore
├── package.json
├── package-lock.json
├── tsconfig.json
└── README.md
```

## How It Works

Three independent research agents are started in parallel.

* `agentA` returns a credible source with a higher-value claim.
* `agentB` returns a credible source with a lower-value claim.
* `agentC` intentionally exceeds the timeout and returns a timeout result.

The system preserves successful results even when one agent times out.

## Provenance

Each source contains:

* Source ID
* Title
* Publisher
* Publication date
* Claim
* Credibility status

This keeps each research claim attributable to its source.

## Conflicting Sources

The system detects conflicting claims from Source A and Source B.

Both claims are preserved together with their source IDs, publisher information, publication dates, and credibility status.

## Timeout and Partial Results

The research coordinator applies a `1000 ms` timeout to each agent.

When an agent exceeds the timeout:

* Its result is marked as `timeout`.
* An error message is recorded.
* Results returned by other agents are preserved.

## Installation

Install the project dependencies:

```powershell
npm install
```

## Build

Compile the TypeScript source:

```powershell
npm run build
```

Expected result:

```text
> multi-agent-research@1.0.0 build
> tsc
```

No TypeScript errors should be reported.

## Tests

Run the complete test suite:

```powershell
npm test
```

Expected result:

```text
✔ runs three independent research agents
✔ preserves partial results when one agent times out
✔ preserves conflicting credible sources with attribution and dates

ℹ tests 3
ℹ pass 3
ℹ fail 0
```

## Run the Research System

Start the compiled research program:

```powershell
npm start
```

The program prints a JSON research report containing:

* Query
* Agent results
* Completed and timed-out agents
* Provenance
* Conflicting claims
* Source attribution

## Verification

The project is considered working when:

1. `npm run build` completes without errors.
2. `npm test` reports 3 passing tests and 0 failures.
3. `npm start` produces the multi-agent research report.
4. Partial results remain available when one agent times out.
5. Conflicting credible sources remain attributed with publication dates.

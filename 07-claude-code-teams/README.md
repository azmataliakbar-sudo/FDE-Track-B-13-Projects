# Project 7 — Claude Code for Teams

## Week 7 — Claude Code for Teams

This project implements and tests the required concepts from the **Claude Code for Teams** assignment.

The goal is to understand how Claude Code instructions, rules, skills, MCP configuration, environment variables, and isolated skill contexts can be organized for team development.

---

# 1. Assignment Requirements

The Week 7 assignment requires working with:

* Managed, user, project, and local instruction scopes
* `CLAUDE.md`
* Nested/directory `CLAUDE.md`
* `@import`
* `.claude/rules/`
* `paths` globs
* `/memory`
* Skills
* Project vs user MCP configuration
* Environment-variable expansion
* `allowed-tools`
* `context: fork`

The required team-development lab also requires:

1. Diagnose a team rule stored in the wrong scope.
2. Move the rule to a repository-shared scope.
3. Verify the shared rule from a clean clone.
4. Run a skill with `context: fork`.
5. Confirm that the forked work remains isolated from the main conversation.

The project follows the assignment requirements rather than adding unrelated application architecture.

---

# 2. Project Location

```text
C:\Projects\FDE-Track-B\07-claude-code-teams
```

Parent repository:

```text
C:\Projects\FDE-Track-B
```

Git branch:

```text
main
```

---

# 3. Claude Code Version

Claude Code was tested with:

```text
2.1.131 (Claude Code)
```

Version verification command:

```powershell
claude --version
```

Observed result:

```text
2.1.131 (Claude Code)
```

Meaning:

Claude Code is installed and available from PowerShell.

---

# 4. Final Project Structure

The project currently contains:

```text
07-claude-code-teams/
│
├── .claude/
│   ├── rules/
│   │   └── team-work-markdown.md
│   │
│   ├── skills/
│   │   ├── team-check/
│   │   │   └── SKILL.md
│   │   │
│   │   ├── allowed-tools-test/
│   │   │   └── SKILL.md
│   │   │
│   │   └── fork-isolation-test/
│   │       └── SKILL.md
│   │
│   └── settings.local.json
│
├── team-work/
│   ├── CLAUDE.md
│   ├── imported-rules.md
│   └── rules-test.md
│
├── .mcp.json
├── CLAUDE.md
└── README.md
```

---

# 5. Project-Level `CLAUDE.md`

File:

```text
CLAUDE.md
```

Content:

```text
# Team Rule — Commit Messages

Use conventional commit prefixes:

- feat: new functionality
- fix: bug fixes
- docs: documentation changes
- refactor: code restructuring

Example:

feat: add customer validation
```

Purpose:

This is the repository-shared team instruction.

It demonstrates that a rule intended for the team should live in the project/repository scope rather than only in a developer's local instruction file.

---

# 6. Wrong Scope → Correct Scope

Initially, the commit-message rule existed in:

```text
CLAUDE.local.md
```

This represented a local/private instruction.

We verified the original file:

```powershell
Get-Content .\CLAUDE.local.md
```

Claude was able to answer:

```text
feat, fix, docs, refactor
```

The rule was then moved/copied into:

```text
CLAUDE.md
```

and the local file was removed.

Verification:

```powershell
Get-ChildItem -Force CLAUDE*.md
```

Final result:

```text
CLAUDE.md
```

Meaning:

The team rule is now stored in the repository-shared `CLAUDE.md` rather than only in a local instruction file.

---

# 7. Testing Project Instructions

Claude Code was started from the project directory with:

```powershell
claude
```

Prompt:

```text
What commit-message prefixes does this project require according to its project instructions? Answer with only the prefixes.
```

Claude returned:

```text
feat, fix, docs, refactor
```

Meaning:

Claude successfully loaded the project-level `CLAUDE.md`.

Result:

**PASS**

---

# 8. Nested `CLAUDE.md`

A nested instruction file was created at:

```text
team-work\CLAUDE.md
```

Content:

```text
# Team Work Directory Rule

When working inside team-work, identify the working area as TEAM-WORK.
```

The directory was entered:

```powershell
cd .\team-work
```

Claude was then asked:

```text
According to the CLAUDE.md file in the current directory, what special working-area name must you use? Answer with only the exact name.
```

Claude returned:

```text
TEAM-WORK
```

Meaning:

The nested `CLAUDE.md` applies to work inside that directory.

Result:

**PASS**

---

# 9. `@import`

File:

```text
team-work\imported-rules.md
```

Content:

```text
# Imported Team Instruction

The imported project code name is TEAM-IMPORT.
```

The nested `team-work\CLAUDE.md` was updated to:

```text
# Team Work Directory Rule

When working inside team-work, identify the working area as TEAM-WORK.

@./imported-rules.md
```

The initial syntax used during the experiment was:

```text
@import ./imported-rules.md
```

That did not produce the desired imported value.

It was corrected to:

```text
@./imported-rules.md
```

The file was verified with:

```powershell
Get-Content .\CLAUDE.md
```

Then Claude was started and asked:

```text
What is the imported project code name from the instructions? Answer with only the exact name.
```

Claude returned:

```text
TEAM-IMPORT
```

Meaning:

The nested `CLAUDE.md` successfully imported the additional instruction file.

Result:

**PASS**

---

# 10. `/memory`

Inside Claude Code, the command:

```text
/memory
```

was executed.

Claude opened:

```text
C:\Projects\FDE-Track-B\07-claude-code-teams\CLAUDE.md
```

Meaning:

The `/memory` interface can inspect/manage the instruction and memory configuration associated with the project.

Result:

**PASS**

Note:

During an early fork test, Claude interpreted a "remember this marker" instruction as a request to write memory. That test was discarded because it would have tested memory persistence rather than clean context isolation.

---

# 11. `.claude/rules/` With `paths`

Rule file:

```text
.claude\rules\team-work-markdown.md
```

Content:

```text
---
paths:
  - "team-work/**/*.md"
---

# Markdown Team-Work Rule

When working with matching Markdown files, identify the file category as MARKDOWN-TEAM-WORK.
```

The file was verified using:

```powershell
Get-Content .\.claude\rules\team-work-markdown.md -Raw
```

A matching test file was created:

```powershell
New-Item -ItemType File -Path .\team-work\rules-test.md -Force
```

Claude was asked:

```text
Read team-work/rules-test.md and tell me the file category required by the applicable instructions. Answer with only the exact category.
```

Claude reported that it loaded:

```text
team-work\CLAUDE.md
team-work\imported-rules.md
.claude\rules\team-work-markdown.md
```

and returned:

```text
MARKDOWN-TEAM-WORK
```

Meaning:

The `.claude/rules/` rule was discovered and applied because the target file matched:

```text
team-work/**/*.md
```

Result:

**PASS**

---

# 12. Skills

A project skill was created:

```text
.claude\skills\team-check\SKILL.md
```

Content:

```text
---
name: team-check
description: Checks the team-work configuration.
---

# Team Check

When this skill runs, report the skill identifier as TEAM-CHECK-SKILL.
```

Claude was asked to list the available project skills.

It identified:

```text
team-check
```

Meaning:

Claude Code discovered the project skill.

Result:

**PASS**

The skill was then invoked with:

```text
/team-check
```

Claude reported:

```text
Skill(team-check)
Successfully loaded skill
```

and returned:

```text
TEAM-CHECK-SKILL
```

Meaning:

The skill was not only discovered but successfully executed.

Result:

**PASS**

---

# 13. Project vs User MCP Configuration

Initially:

```powershell
claude mcp list
```

returned:

```text
No MCP servers configured. Use `claude mcp add` to add a server.
```

This provided a clean starting point.

The installed Claude Code version was checked with:

```powershell
claude mcp add --help
```

The CLI confirmed support for:

```text
local
user
project
```

MCP configuration scopes.

---

## 13.1 Project-Scoped MCP

A harmless test MCP was added:

```powershell
claude mcp add --scope project team-project-test -- cmd /c echo MCP_PROJECT_TEST
```

Claude reported:

```text
Added stdio MCP server team-project-test with command:
cmd /c echo MCP_PROJECT_TEST to project config
```

The project configuration file was:

```text
.mcp.json
```

Its relevant content was:

```json
{
  "mcpServers": {
    "team-project-test": {
      "type": "stdio",
      "command": "cmd",
      "args": [
        "/c",
        "echo",
        "MCP_PROJECT_TEST"
      ],
      "env": {}
    }
  }
}
```

Command:

```powershell
claude mcp get team-project-test
```

Reported:

```text
Scope: Project config (shared via .mcp.json)
```

Meaning:

The MCP belongs to the repository/project configuration and can be shared with the team through `.mcp.json`.

Result:

**PASS**

---

## 13.2 User-Scoped MCP

A separate harmless test MCP was configured at user scope.

Claude reported:

```text
Scope: User config (available in all your projects)
```

Command:

```powershell
claude mcp get team-user-test
```

Reported:

```text
Scope: User config (available in all your projects)
```

Meaning:

The MCP belongs to the user's configuration and is available across that user's projects rather than being stored as a repository-shared project configuration.

Result:

**PASS**

---

# 14. Environment-Variable Configuration

A temporary PowerShell environment variable was created:

```powershell
$env:TEAM_TEST_VALUE = "TEAM-ENV-OK"
```

Verification:

```powershell
$env:TEAM_TEST_VALUE
```

Output:

```text
TEAM-ENV-OK
```

A project MCP configuration was then created with:

```json
"env": {
  "TEAM_TEST_VALUE": "${TEAM_TEST_VALUE}"
}
```

Verification:

```powershell
claude mcp get team-env-test
```

reported:

```text
Environment:
  TEAM_TEST_VALUE=${TEAM_TEST_VALUE}
```

Meaning:

Claude Code accepted the environment-variable reference in the project MCP configuration.

Result:

**PASS — configuration/reference verified**

Important limitation:

The dummy `cmd /c echo` process was not a real MCP server capable of reporting the environment variable at runtime. Therefore this project does **not** claim a runtime expansion test beyond the configuration/reference verification.

---

# 15. `allowed-tools`

A skill was created:

```text
.claude\skills\allowed-tools-test\SKILL.md
```

Content:

```text
---
name: allowed-tools-test
description: Demonstrates allowed-tools behavior.
allowed-tools:
  - Read
---

# Allowed Tools Test

Report exactly: ALLOWED-TOOLS-TEST
```

The file was verified with:

```powershell
Get-Content .\.claude\skills\allowed-tools-test\SKILL.md -Raw
```

Claude was then instructed:

```text
/allowed-tools-test
```

Claude reported:

```text
Skill(allowed-tools-test)
Successfully loaded skill · 1 tool allowed
```

and returned:

```text
ALLOWED-TOOLS-TEST
```

Meaning:

The `allowed-tools` declaration was recognized and the skill was successfully executed.

Result:

**PASS**

Important assignment rule:

`allowed-tools` does **not** mean that all other tools are automatically forbidden.

It pre-approves the tools listed in the skill.

Actual tool restriction requires a permission/deny mechanism or another enforcement mechanism.

---

# 16. `context: fork`

A skill was created:

```text
.claude\skills\fork-isolation-test\SKILL.md
```

Content:

```text
---
name: fork-isolation-test
description: Tests isolated skill context.
context: fork
---

# Fork Isolation Test

In this forked context, report exactly:

FORK-CONTEXT-ISOLATED
```

The file was verified with:

```powershell
Get-Content .\.claude\skills\fork-isolation-test\SKILL.md -Raw
```

Claude was then started and the skill was invoked:

```text
/fork-isolation-test
```

Claude reported:

```text
Running in the background as @fork-isolation-test
```

Then:

```text
Agent "/fork-isolation-test" finished
```

and the result was:

```text
FORK-CONTEXT-ISOLATED
```

Meaning:

The skill was executed as a separate background/forked agent context.

Result:

**PASS**

An earlier marker-based test was intentionally discarded because Claude interpreted the marker as a memory-writing request. The final test avoided that contamination and directly tested the forked skill.

---

# 17. Test Summary

| #  | Requirement                    | Test                                | Result |
| -- | ------------------------------ | ----------------------------------- | ------ |
| 1  | Claude Code installed          | `claude --version`                  | PASS   |
| 2  | Project `CLAUDE.md`            | Ask Claude for commit prefixes      | PASS   |
| 3  | Nested `CLAUDE.md`             | Ask for `TEAM-WORK`                 | PASS   |
| 4  | `@import`                      | Ask for imported code name          | PASS   |
| 5  | `/memory`                      | Run `/memory`                       | PASS   |
| 6  | `.claude/rules/` + `paths`     | Matching Markdown test              | PASS   |
| 7  | Skills                         | Skill discovery                     | PASS   |
| 8  | Skill execution                | `/team-check`                       | PASS   |
| 9  | Project MCP scope              | `claude mcp get team-project-test`  | PASS   |
| 10 | User MCP scope                 | `claude mcp get team-user-test`     | PASS   |
| 11 | Environment variable reference | `${TEAM_TEST_VALUE}` in `.mcp.json` | PASS   |
| 12 | `allowed-tools`                | `/allowed-tools-test`               | PASS   |
| 13 | `context: fork`                | `/fork-isolation-test`              | PASS   |

---

# 18. Important Files Created

## Root

```text
CLAUDE.md
README.md
.mcp.json
```

## Nested instructions

```text
team-work/
├── CLAUDE.md
├── imported-rules.md
└── rules-test.md
```

## Claude rules

```text
.claude/
└── rules/
    └── team-work-markdown.md
```

## Claude skills

```text
.claude/
└── skills/
    ├── team-check/
    │   └── SKILL.md
    ├── allowed-tools-test/
    │   └── SKILL.md
    └── fork-isolation-test/
        └── SKILL.md
```

---

# 19. Git / Repository Status

Project 7 is part of:

```text
C:\Projects\FDE-Track-B
```

Remote:

```text
origin
https://github.com/azmataliakbar-sudo/FDE-Track-B-13-Projects.git
```

Branch:

```text
main
```

At the time this README was created, Project 7 had not yet been committed.

The parent repository reported:

```text
?? 07-claude-code-teams/
```

Meaning:

Project 7 exists locally but is not yet tracked by Git.

No commit or push has been performed at this stage.

---

# 20. Remaining Assignment Verification

The final required clean-clone test still needs to be performed.

Required sequence:

```text
Finish local Project 7
        ↓
Commit Project 7
        ↓
Push to main
        ↓
Create a separate clean clone
        ↓
Verify repository-shared CLAUDE.md
        ↓
Run Claude Code in clean clone
        ↓
Confirm the team rule is available
```

This test is intentionally marked **pending** because a clean clone cannot contain the new Project 7 files until they exist in Git.

---

# 21. Final Learning Outcome

This project demonstrates the practical difference between:

```text
Local instructions
        ↓
User-specific configuration
```

and:

```text
Project/repository instructions
        ↓
Shared team configuration
```

It also demonstrates that Claude Code can combine:

```text
CLAUDE.md
   +
nested CLAUDE.md
   +
@imports
   +
.claude/rules/
   +
paths globs
   +
skills
   +
MCP configuration
   +
environment variables
   +
allowed-tools
   +
context: fork
```

The key team-development lesson is:

> Rules intended for the whole team should live in repository-shared configuration rather than only in a developer's local configuration.

The `allowed-tools` lesson is equally important:

> `allowed-tools` pre-approves listed tools; it is not a complete deny-list.

Finally:

> `context: fork` allows a skill to execute in an isolated forked/background context rather than continuing directly in the main conversation context.

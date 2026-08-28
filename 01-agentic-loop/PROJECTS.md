You are being trained to become an AI/FDE engineer.

You will learn:

How AI agents work
How to build agents
How to give agents tools
How to use MCP
How to make agents reliable and safe
How to make multiple agents work together
How to use Claude Code
How to extract structured information from documents
How to build a knowledge system
How to deploy it for a real business/domain

The program has two parts:

Part	What you do
Architect / Certification	Learn AI architecture + build 4 projects + prepare for exam
FDE Practicum	Choose a real domain and build a Vertical System of Record (SoR)

The final grade is 70% architect + 30% practicum.

The important assignments/projects

There are 4 major architect projects:

Project 1 — Agentic Loop
Build an AI agent manually, without an agent framework.

Project 2 — Customer Support Agent
Build an agent with tools, permissions, refund controls, and human escalation.

Project 3 — Structured Extraction Pipeline
Give documents to AI and make it extract information into a defined structure, while handling missing/incorrect information.

Project 4 — Multi-Agent Research System
Build several agents that research information in parallel and preserve sources/provenance.

There is also a BIG final project

This is probably the part you are asking about.

You must choose one real-world vertical/domain, for example:

Healthcare
Law
Engineering
Education
Finance
etc.

Then you build a Vertical System of Record (SoR).

In simple words:

A trusted knowledge system for one specific domain that both humans and AI agents can use.

The course describes it as one governed knowledge corpus with:

Human website + Agent/MCP interface.

For example, if we choose Orthopedic Healthcare:

Orthopedic Knowledge
        ↓
   Governed Sources
        ↓
   ┌───────────────┐
   │   Knowledge   │
   │     Base      │
   └───────────────┘
       ↓       ↓
   Website     MCP
    Human       AI
       ↓       ↓
    Doctor     AI Agent

This is actually very close to the orthopedic health application you have been working on.

How we would do it

The practicum has 13 steps:

P1: Understand FDE + choose possible domains
P2: Select one domain
P3: Design the knowledge system
P4: Build the documentation website
P5: Deploy it with at least 5 governed documents
P6: Build MCP
P7: Add schemas and input handling
P8: Make an AI agent use the knowledge
P9: Organize the knowledge into KSoR
P10: Add governance and source tracking
P11: Test whether the AI answers correctly or abstains
P12: Polish everything
P13: Demonstrate the finished system.

So yes, we can do this step-by-step together.

And importantly, you do NOT need to build everything at once.

I suggest we start with P1 and P2 only:

P1 — Understand the FDE/SoR idea and identify 3 possible verticals.
P2 — Choose ONE vertical and commit to it.

Then we can build the project progressively, using your existing coding knowledge and projects where appropriate.

If you want, I can next explain P1 → P2 in very easy words and show exactly what you need to submit/do for these first two assignments.

C:\Projects\FDE-Track-B
│
├── 01-agentic-loop
├── 02-customer-support-agent
├── 03-structured-extraction
├── 04-multi-agent-research
├── 05-trust-hooks-context
├── 06-claude-code-refinement
├── 07-claude-code-teams
├── 08-claude-code-ci
├── 09-structured-output
├── 10-validation-human-review
├── 11-context-reliability
├── 12-six-scenario-workshop
└── 13-final-capstone

Small clarification: the syllabus has 13 weeks, but only 4 official architect projects plus the separate FDE Practicum. So these folders are our working organization, not 13 official assignments.
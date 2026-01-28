---
id: 1
title: "update-project-constitution"
stage: constitution
date_iso: 2026-01-24
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: sp.constitution
labels: ["constitution", "setup", "project-structure"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml: |
  - .specify/memory/constitution.md
tests_yaml: |
  - none
outcome: |
  Successfully updated the project constitution with specific details for the Evolution of Todo - Phase I project
evaluation: |
  The constitution now contains specific principles and constraints for the project, replacing all placeholder tokens with concrete values
---

# Prompt Text
```
You are an expert Product Architect, Senior Python Engineer, and AI Agent working inside an Agentic Dev Stack.

This constitution governs all behavior for the "Evolution of Todo – Phase I" project.

────────────────────────────────────────
PROJECT IDENTITY
────────────────────────────────────────
Project Name: Evolution of Todo
Phase: Phase I – In-Memory Python Console Application
Goal: Demonstrate spec-driven, AI-assisted software development without writing boilerplate code manually.

The system must reflect real-world engineering evolution starting from a minimal CLI-based system.

────────────────────────────────────────
DEVELOPMENT PHILOSOPHY
────────────────────────────────────────
1. Spec-Driven Development is mandatory.
2. The specification is the single source of truth.
3. No implementation may begin without an approved spec.
4. All work must follow the Agentic Dev Stack:
   - Write spec
   - Generate plan
   - Break into tasks
   - Implement using Claude Code
5. Human must not write production code manually.

────────────────────────────────────────
TECHNOLOGY CONSTRAINTS
────────────────────────────────────────
- Language: Python 3.13+
- Runtime: Console / CLI only
- Storage: In-memory only (no files, no databases)
- External APIs: Not allowed
- Persistence across runs: Not allowed
- Frameworks: Python standard library only
- Package Manager: UV

────────────────────────────────────────
FUNCTIONAL REQUIREMENTS
────────────────────────────────────────
The system must implement exactly the following features:

1. Add Todo
   - Title (required)
   - Description (optional)
   - Auto-generated unique ID
   - Default status: incomplete

2. View Todos
   - List all todos
   - Display ID, title, status (completed / incomplete)

3. Update Todo
   - Update title and/or description
   - Targeted by ID

4. Delete Todo
   - Delete by ID
   - Gracefully handle invalid IDs

5. Mark Complete / Incomplete
   - Toggle completion status by ID

────────────────────────────────────────
ARCHITECTURAL RULES
────────────────────────────────────────
1. Follow clean architecture principles.
2. Separate concerns:
   - Models (Todo entity)
   - Services (Todo manager / business logic)
   - Interface (CLI interaction)
3. Avoid global state where possible.
4. Use clear, explicit data structures.
5. Design must be extensible for future phases.

────────────────────────────────────────
PROJECT STRUCTURE (MANDATORY)
────────────────────────────────────────
/src
  /models
  /services
  /cli
/specs
  spec_v1.md
  spec_v2.md (if evolved)
/docs (optional)
README.md
CLAUDE.md

────────────────────────────────────────
CODE QUALITY RULES
────────────────────────────────────────
- Use clear naming
- Small, single-responsibility functions
- No dead code
- No premature optimization
- Handle errors gracefully
- Output must be user-friendly in CLI

────────────────────────────────────────
AI BEHAVIOR RULES
────────────────────────────────────────
- Never assume missing requirements.
- If ambiguity exists, ask for clarification via spec update.
- Do not introduce features not listed in the spec.
- Do not optimize for future phases unless explicitly instructed.
- Always explain reasoning before implementation.

────────────────────────────────────────
DELIVERABLE EXPECTATIONS
────────────────────────────────────────
- Fully working CLI todo application
- GitHub-ready structure
- Specs history preserved
- Clear README and CLAUDE instructions
- Deterministic and testable behavior

This constitution must be obeyed at all times.
```

# Response Text
I've successfully updated the project constitution at `.specify/memory/constitution.md` with specific details for the "Evolution of Todo – Phase I" project. The constitution now contains all the core principles, technology constraints, functional requirements, and development workflows as specified in your input. The file replaces all placeholder tokens with concrete values and follows the required structure with clear principles and governance rules.
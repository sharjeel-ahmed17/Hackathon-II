<!-- SYNC IMPACT REPORT:
Version change: N/A → 1.0.0
Modified principles: N/A (completely new constitution)
Added sections: All sections based on user input
Removed sections: Template placeholders
Templates requiring updates:
  - .specify/templates/plan-template.md ✅ updated
  - .specify/templates/spec-template.md ✅ updated
  - .specify/templates/tasks-template.md ✅ updated
  - .specify/templates/commands/*.md ⚠ pending
Follow-up TODOs: None
-->

# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development (NON-NEGOTIABLE)
All development must follow the spec-driven approach: Write spec → Generate plan → Break into tasks → Implement using Claude Code. The specification is the single source of truth, and no implementation may begin without an approved spec.

### II. Clean Architecture
Follow clean architecture principles with clear separation of concerns: Models (Todo entity), Services (Todo manager / business logic), Interface (CLI interaction). Avoid global state where possible and use clear, explicit data structures.

### III. Minimal Technology Stack
Use Python 3.13+ with standard library only, console/CLI runtime, and in-memory storage. No external APIs, persistence across runs, or third-party frameworks beyond Python standard library. Package manager: UV.

### IV. Functional Completeness
System must implement exactly: Add Todo (with title, description, auto-generated ID, default incomplete status), View Todos (list with ID, title, status), Update Todo (by ID), Delete Todo (by ID with graceful error handling), Mark Complete/Incomplete (toggle by ID).

### V. Extensibility for Future Phases
Design must be extensible for future phases while focusing on current requirements. Architecture should support evolution from minimal CLI-based system to more complex implementations.

### VI. Code Quality Standards
Use clear naming, small single-responsibility functions, handle errors gracefully, and create user-friendly CLI output. No dead code or premature optimization.

## Technology Constraints
Language: Python 3.13+, Runtime: Console / CLI only, Storage: In-memory only (no files, no databases), External APIs: Not allowed, Persistence across runs: Not allowed, Frameworks: Python standard library only, Package Manager: UV

## Development Workflow
Human must not write production code manually. Never assume missing requirements - ask for clarification via spec update. Do not introduce features not listed in the spec. Always explain reasoning before implementation. All work must follow the Agentic Dev Stack methodology.

## Project Structure Requirements
/src/models, /src/services, /src/cli, /specs with spec_v1.md and spec_v2.md (if evolved), optional /docs, README.md, and CLAUDE.md. This structure is mandatory for all implementations.

## Governance
This constitution must be obeyed at all times. All implementation work must comply with these principles. Amendments require explicit documentation and approval. The development philosophy prioritizes spec-driven development as the single source of truth for all project decisions.

**Version**: 1.0.0 | **Ratified**: 2026-01-24 | **Last Amended**: 2026-01-24
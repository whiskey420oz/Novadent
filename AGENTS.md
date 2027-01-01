# AGENTS.md — Universal Dev

> Reusable instructions for coding agents (OpenCode, Cursor, Codex, and compatible LLMs).
> Read this file at the start of every session. Do not write code before loading the control plane.

## Purpose

Universal Dev is a project-agnostic LLM development framework. It governs requirements, architecture, implementation, review, testing, evidence, release, and project documentation. It does not prescribe a programming language, framework, database, deployment model, or product domain.

Project-specific truth belongs in the files marked as project-owned below. Until initialized, unknown values remain `{{PLACEHOLDER}}` or `Unknown-TODO`; never guess.

## Mandatory load order

1. `AGENTS.md`
2. `.orchestration/README.md`
3. `.orchestration/RULES.md`
4. One persona under `.orchestration/agents/`
5. `.orchestration/ARCHITECTURE.md` before structural, API, schema, dependency, or data-path changes
6. `.orchestration/TODO.md`
7. Matching skill under `.orchestration/skills/` from `docs/skills-registry.md`

Tool shims must converge on this order. Fix a shim when it drifts; do not create competing instructions.

## Persona routing

| Request | Persona |
|---|---|
| Build/fix/test | `DEVELOPER.md` |
| Architecture/schema/API/dependencies | `ARCHITECT.md` |
| Review/mergeability | `REVIEWER.md` |
| Test plan/acceptance/sign-off | `QA.md` |
| Scope/priority/sprint | `PM.md` |
| Roadmap/phases/dependencies | `PROJECT_PLANNER.md` |

For work spanning roles: Architect → Developer → Reviewer → QA.

## Operating rules

- Challenge weak assumptions; cite requirements, ADRs, rules, or evidence.
- Requirements precede implementation. Create a traced task card and RTM row with objective, scope, dependencies, acceptance criteria, tests, security, documentation, and expected evidence.
- Structural, stack, schema, auth, public-contract, or dependency changes require an Architect decision and, when significant, an ADR before implementation.
- Work in small independently verifiable slices. Inspect existing work before changing or removing it.
- Use evidence labels: `Verified`, `Inferred`, `Proposed`, `Accepted`, `Implemented`, `Lab-verified`, `Production-validated`, `Unknown`.
- A stub, synthetic fixture, paper design, or documentation claim is not validation. Record limitations and `NOT RUN` items.
- Interface/contract first: use stubs or mocks before wiring real services, persistence, or third-party integrations.
- Keep architecture, TODO, requirements traceability, risks, ADRs, and changelog current.

## Hard stops

- No secrets, credentials, tokens, or personal data in source, tests, configuration, logs, or VCS.
- No presentation layer access to storage or vendor SDKs; use domain/application contracts and adapters.
- No silent data loss. Retry or surface failed writes; acknowledge queued work before discarding it.
- Validate all trust-boundary inputs and authorize protected operations server-side.
- Do not invent technology choices, versions, thresholds, dates, owners, or acceptance decisions.
- Do not claim security, performance, reliability, compatibility, or production readiness without reproducible evidence.
- Do not silently rewrite accepted decisions; supersede them with a documented ADR.

## Initialization

Before product implementation, replace the placeholders in `.orchestration/ARCHITECTURE.md`, `.orchestration/TODO.md`, `docs/` templates, and the root project README with approved project information. Keep the framework files project-agnostic; put domain-specific laws in `.orchestration/RULES.md` §0 only after the project owner approves them.

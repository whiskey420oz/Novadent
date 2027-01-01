# .orchestration — Universal Dev control plane

Purpose: a project control plane for humans and coding agents. It is not an in-app chatbot and not product documentation.

## Map

```text
.orchestration/
├── README.md, RULES.md, ARCHITECTURE.md, TODO.md
├── skills-lock.json
├── agents/       # six task-focused role instructions
├── docs/         # standards, templates, ADR process, RTM and risk records
└── skills/       # on-demand agent procedures
```

## Role flow

```text
PROJECT_PLANNER → PM → ARCHITECT → DEVELOPER → REVIEWER → QA → PM
```

Use one persona per task. Typical skill flow is requirements-gate, then the relevant architecture/threat/implementation skill, verification-evidence, and release-licensing.

## Generic principles

1. Dependencies point inward; presentation never calls storage or vendor SDKs directly.
2. Contracts come before services; stubs/mocks enable review before integrations exist.
3. Numbered rules beat preference; cite rule IDs when blocking work.
4. Security by default: least privilege, boundary validation, environment-managed secrets, redacted logs.
5. No silent data loss; queues and outboxes require acknowledgement before discard.
6. Document as you build: architecture, decisions, risks, requirements, evidence, TODO, and changelog.
7. Unknown project decisions stay Unknown-TODO until accepted by the owner or ADR.

## New session

Read `AGENTS.md`, this file, `RULES.md`, one persona, `ARCHITECTURE.md`, `TODO.md`, then the matching skill. Do not load every skill by default.

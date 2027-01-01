# Engineering Standards — Universal Dev

RULES.md is law; this document describes the normal method. Adapt tooling to the chosen stack, never the quality intent.

## Git and change management

Keep the protected main branch releasable. Use focused `feat/`, `fix/`, `docs/`, `chore/`, or `hotfix/` branches, one logical change per PR, committed lockfiles, and no generated output, logs, local databases, or secrets. Use a documented versioning scheme when the project adopts one.

## Requirements and decisions

Every implementation task has a traced task card and RTM row. Compare technology alternatives using consistent criteria. Significant decisions use the 13-field ADR template. Accepted decisions are superseded, never silently edited. Label evidence and preserve unknowns.

## Testing and validation

Use unit, integration, end-to-end, security, and operational tests as applicable. Every evidence record contains preconditions, environment, procedure, expected/actual results, artifacts/commands, verdict, status, and limitations. Synthetic tests prove only the tested contract.

## Errors, logs, configuration

Use typed/domain errors and safe edge mapping. Structured logs include useful correlation context without secrets or unnecessary personal data. Validate configuration at startup. Secrets come from environment or a secret manager. `.env.example` contains shapes/placeholders only.

## CI minimum

Adapt a pre-merge gate to run locked dependency install, format/lint, build, tests, dependency/security audit, and artifact scan where applicable. Red gates block merge. Do not put production secrets in CI.

## Release gate

- [ ] Tests and regression evidence recorded
- [ ] Evidence labels, limitations, and NOT RUN items accurate
- [ ] Dependency, licensing, and SBOM review recorded
- [ ] Migrations, backups/restore, and rollback tested where applicable
- [ ] Secure production configuration verified
- [ ] Health/readiness and error reporting available
- [ ] Changelog and rollback plan complete

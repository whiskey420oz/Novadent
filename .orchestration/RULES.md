# RULES — Universal Dev

Numbered non-negotiables for agents and humans. Cite IDs in reviews and blockers. Add approved domain laws under §0 only; unknown requirements are not permission to invent defaults.

## 0. Project-specific rules

None initialized. Add approved domain rules here without weakening security, architecture, integrity, or evidence rules.

## 1. Security (S)

| ID | Rule |
|---|---|
| S1 | Secrets, keys, tokens, and credentials come only from an environment/secret manager. |
| S2 | Use least privilege and deny-by-default access, exposure, and retention. |
| S3 | Validate and parse every trust-boundary input; reject invalid input safely. |
| S4 | Never log secrets, credentials, session data, or unnecessary personal data. |
| S5 | Authenticate and authorize protected operations server-side. |
| S6 | New trust boundaries require a threat model before merge. |
| S7 | Pin and audit dependencies; critical/high findings block release unless risk-accepted. |
| S8 | Use encryption appropriate to sensitivity and secure production defaults. |

## 2. Architecture (A)

| ID | Rule |
|---|---|
| A1 | Presentation never calls storage or vendor SDKs directly. |
| A2 | Data follows presentation → application/domain → repository/adapter → storage/integration. |
| A3 | Domain/core is framework/infrastructure independent; dependencies point inward. |
| A4 | Configuration is typed, validated, and environment-provided. |
| A5 | Third-party SDKs are isolated behind project-owned adapters. |
| A6 | Map errors safely; never expose internals or crash main flows. |
| A7 | Async work is explicit; retries back off; redelivered handlers are idempotent where applicable. |
| A8 | Document conflict policy before splitting systems of record. |
| A9 | Long-running components expose health/readiness and structured logs. |

## 3. Code quality (C)

C1 centralize messages when applicable; C2 centralize UI tokens when applicable; C3 document non-obvious public contracts; C4 name meaningful constants; C5 no debug prints; C6 no commented-out/dead code; C7 formatter/linters clean; C8 parse boundary data with schemas/types; C9 add tests without reducing coverage; C10 handle expected failures explicitly.

## 4. Data integrity (D)

D1 failed writes never silently discard records; D2 acknowledge queued work before deletion; D3 record actor/time where history matters; D4 version schema changes and test rollback; D5 enforce destructive authorization in data layer; D6 test backup restoration.

## 5. Review and merge (R)

R1 reviewer checklist before protected-branch merge; R2 no open critical/high defects without written acceptance; R3 PR states what/why; R4 architecture acknowledgement for auth/schema/data/dependency/public-contract changes; R5 QA sign-off before Done; R6 hotfixes still receive review.

Before commit: S/C. Before PR: A/D. Before merge: R. Every claim carries an evidence status.

# Skills Registry — Universal Dev

The registry is the inventory and loading guide. `.orchestration/skills-lock.json` is the only lockfile.

## Governance

1. Registry paths must resolve and each skill must have a matching lock entry and SHA-256.
2. Every skill records provenance and license. Unknown provenance is not installed.
3. Load the minimum skill set needed for the current phase.
4. Update registry and lockfile together.

## Skills

| Skill | Category | Path | Source | When to use |
|---|---|---|---|---|
| `requirements-gate` | Planning | `.orchestration/skills/requirements-gate/` | template-authored | Before accepting or implementing a task |
| `adr-authoring` | Architecture | `.orchestration/skills/adr-authoring/` | template-authored | Significant decisions, changes, or supersession |
| `threat-model-fmea` | Security/reliability | `.orchestration/skills/threat-model-fmea/` | template-authored | New trust boundary or reliability risk |
| `verification-evidence` | QA/evidence | `.orchestration/skills/verification-evidence/` | template-authored | Test plans, records, sign-off, claims |
| `release-licensing` | Release/compliance | `.orchestration/skills/release-licensing/` | template-authored | Dependencies, SBOM, licensing, release |

Add a stack-specific implementation skill after selecting a stack; do not assume one here.

## Workflow

Requirements → architecture/ADR/threat model as needed → implementation → verification evidence → review → QA → release/licensing.

## Adding a skill

Create `<name>/SKILL.md` with `name` and `description` frontmatter, add a row, add a lock entry with path/source/version/SHA-256, run the validator, and update the changelog.

| `implementation` | Implementation | `.orchestration/skills/implementation/` | template-authored | Implementation after requirements and architecture |

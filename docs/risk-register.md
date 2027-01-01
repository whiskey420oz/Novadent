# Risk Register

| ID | Risk | Severity | Treatment | Owner decision | Status |
|---|---|---:|---|---|---|
| RISK-001 | Astro 7.5.8 transitive build dependency tree reports 2 high and 3 moderate npm audit findings in `domutils`, `css-select`, `css-what`, and `svgo`. | High | Keep the latest compatible Astro release; do not apply the breaking Astro 5 downgrade. Restrict production to static `dist` output, keep CI audit evidence, and monitor upstream releases for remediation. | Project owner accepted documented risk on 2027-01-01. | Accepted pending upstream fix |

## Evidence

- Audit output: `docs/evidence/npm-audit-omit-dev.txt`
- Current direct dependency: Astro `7.5.8`
- `npm audit fix --dry-run`: no non-breaking changes; proposed fix is Astro `5.15.9`
- Static build output does not include the Astro build dependency tree.

This acceptance does not claim the dependencies are vulnerability-free or production-validated. Reassess on dependency updates and before any server-rendered/runtime integration is added.

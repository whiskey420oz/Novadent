# TODO.md — NovaDent Labs Philippines replacement

Implementation is blocked until the discovery report, architecture proposal, roadmap, and approval checklist are accepted.

## Approval gate — P0

- [ ] Owner reviews `docs/discovery-report.md` — PM
- [x] Owner approves content/asset reuse and legal review path — PM — authorization recorded in `docs/authorization-register.md`
- [ ] Owner reviews `docs/architecture-proposal.md` — ARCHITECT
- [ ] Owner approves `docs/development-roadmap.md` — PROJECT_PLANNER/PM
- [ ] Privacy/security owner approves form and clinical-upload requirements — ARCHITECT/QA
- [ ] GitHub/repository/deployment ownership authorized — PM

## Discovery — P0

- [x] Extract complete public text snapshot — 140/140 pages, `docs/public-text-snapshot.json`; publication still authorization-gated

- [x] Complete sitemap-only route inspection — DEVELOPER/QA — 140 public URLs inventoried in `docs/route-inventory.md`; no forms submitted
- [ ] Complete responsive viewport and interaction matrix — QA — representative local routes verified; full device/browser matrix pending
- [x] Capture representative mobile-menu screenshot — QA — `docs/evidence/homepage-mobile-menu.png`; additional approved viewport captures pending
- [x] Complete public robots/sitemap/basic metadata inventory — DEVELOPER/QA — 140 sitemap URLs; structured-data/redirect audit remains pending
- [x] Complete authorization register — PM — owner authorization recorded for captured text, assets, marks, testimonials, claims, legal copy, and SEO metadata

## Decisions — `[!]` blocked

- [ ] Review proposed ADR-0001 platform recommendation — ARCHITECT
- [ ] Review proposed ADR-0002 content model and ADR-0003 form boundary — ARCHITECT
- [ ] Define clinical upload security, storage, retention, access, deletion, and audit — ARCHITECT/QA
- [ ] Define analytics and consent policy — ARCHITECT/PM
- [x] Dependency audit risk decision — project owner accepted documented build-time risk; monitor upstream Astro remediation in `docs/risk-register.md`

## Implementation — not started

- [x] Repository/CI/local foundation — Astro shell, TypeScript, CI workflow, and local build verified in `docs/evidence/foundation-verification.md`
- [x] Cloudflare Workers Static Assets configuration prepared - `wrangler.jsonc`, package scripts, deployment guide, and `novadentlabs.cv` canonical URL configured; Cloudflare custom-domain activation still pending
- [x] Design system and global navigation — responsive branded system and route directories verified locally
- [x] Exact public-text source migration — 140/140 pages generated from `docs/public-text-snapshot.json`; verified on homepage and blog route
- [x] Branded design layer — responsive hero, typography, imagery, navigation, feature strip, and grouped footer verified locally
- [ ] Owned forms and integrations — blocked pending privacy/security/provider decisions
- [ ] Staging verification and UAT
- [ ] Production release planning

Do not mark any item complete without evidence and the required approval. Do not use real patient data. Do not modify the live website or DNS.















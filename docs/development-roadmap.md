# Development Roadmap — NovaDent Labs Philippines Replacement

**Status:** Proposed — implementation blocked pending discovery, architecture, and roadmap approval

## Phase 0 — Governance and authorization

- Confirm Philippine branch ownership, repository administrators, deployment administrators, and approvers.
- Confirm authorization to reuse text, images, logos, testimonials, partner marks, legal documents, and offer terms.
- Approve discovery report, architecture proposal, privacy/data requirements, and roadmap.
- Create the private GitHub repository only after owner approval.

**Gate:** written approval and named owners.

## Phase 1 — Complete read-only discovery

- Finish responsive viewport matrix and representative screenshots.
- Inventory all public routes, metadata, structured data, redirects, sitemap/robots, assets, forms, interactions, and accessibility semantics.
- Separate content facts from claims requiring owner/legal confirmation.
- Produce content inventory and recoverability register.

**Gate:** signed discovery baseline; no implementation yet.

## Phase 2 — Foundation and design system

- Select stack/hosting/content approach through an ADR.
- Establish repository, branch protection, CI, staging/production configuration boundaries, and secret policy.
- Implement approved design tokens, typography, layout primitives, navigation, footer, and accessibility baseline.
- Build visual comparison harness using approved screenshots.

**Gate:** architecture and visual foundation review.

## Phase 3 — Static content migration

- Implement homepage, company/support/legal pages, service pages, product pages, and blog/content routes.
- Preserve approved slugs, titles, descriptions, canonical URLs, headings, alt text, internal links, and redirects.
- Add sitemap, robots, structured data, Open Graph, and 404 handling.

**Gate:** content/SEO/accessibility approval.

## Phase 4 — New owned workflows

- Define and approve contracts for contact, newsletter, pickup, scanner offer, support registration, and case submission.
- Implement low-risk contact/newsletter flow first using synthetic data and a test mail sink.
- Threat-model case submission and clinical uploads before implementation.
- Add validation, rate limiting, bot controls, secure upload handling, notifications, audit trail, retention/deletion, and operator access only after approval.

**Gate:** security/privacy/owner acceptance and evidence.

## Phase 5 — Staging verification

- Run unit, integration, accessibility, SEO, visual, responsive, security, and performance tests.
- Test only synthetic data; never use real patient data.
- Verify no Webflow runtime requests remain unless explicitly approved.
- Obtain stakeholder UAT and document limitations/NOT RUN items.

**Gate:** QA sign-off and release candidate approval.

## Phase 6 — Production readiness and launch planning

- Confirm domain/DNS owner-led migration plan; do not modify DNS in this project without explicit authorization.
- Configure production secrets, monitoring, backups, rollback, consent, legal documents, and support ownership.
- Run a final link/SEO/accessibility/security smoke test.
- Publish only after written launch approval.

**Gate:** production approval; deployment evidence recorded.

## Phase 7 — Post-launch operations

- Monitor uptime, errors, forms, SEO, performance, security findings, and content freshness.
- Review dependencies, backups/restores, access, privacy requests, and rollback readiness on an agreed cadence.
- Keep the architecture, ADRs, risk register, RTM, and changelog current.

# Architecture Proposal — NovaDent Labs Philippines Replacement

**Status:** Proposed — requires approval before implementation

## Goals

Create an independently owned, maintainable, SEO-preserving public website with separate staging and production deployments, no runtime dependency on Webflow, and a secure path for future lead, pickup, case-submission, and support workflows.

## Recommended baseline

- **Frontend:** Astro + TypeScript, server-rendered/static pages by default, component islands only for interactions (navigation, FAQ, sliders, forms).
- **Styling:** CSS modules or scoped CSS with explicit design tokens; no dependency on Webflow CSS/runtime.
- **Content:** Version-controlled Markdown/MDX initially, with a small owned CMS only if non-technical editors require it. Do not introduce a database-backed CMS until editorial requirements are approved.
- **Forms/API:** Separate serverless/API boundary with schema validation, rate limiting, CSRF protection where applicable, bot protection, safe error handling, and provider-neutral adapters. Case uploads require a separate security and storage design.
- **Hosting:** Static/edge hosting with preview deployments and separate staging/production projects. Candidate: Cloudflare Pages/Workers or equivalent after cost, data residency, operational, and provider evaluation.
- **Repository:** Private GitHub repository controlled by the Philippine branch; protected `main`, required reviews, CI, secret scanning, dependency updates, and environment-scoped secrets.
- **Observability:** Privacy-aware error monitoring and uptime checks, selected only after owner/privacy approval.

## Why this baseline

The public site is content-heavy, SEO-sensitive, and mostly static. Static generation reduces runtime cost and attack surface. TypeScript provides maintainable contracts. A separate API boundary prevents presentation code from directly accessing storage or third-party SDKs. The recommendation remains `Proposed` until the owner confirms editor needs, form provider, upload sensitivity, hosting constraints, and budget.

## Proposed environments

- **Staging:** protected preview URL, non-production analytics, test-only mail sink, synthetic data only, separate secrets/storage.
- **Production:** owned domain deployment, production secrets, approved analytics/consent, monitored forms, backup/retention policy, rollback to previous artifact.
- **CI:** install locked dependencies → format/lint → typecheck → unit/integration tests → build → accessibility/SEO checks → dependency/security audit.

## Core boundaries

```text
Browser
  → Astro pages/components
    → validated form/API contracts
      → owned service layer
        → approved email/CRM/storage adapters

Content files/CMS → content validation/build → generated pages
```

The frontend must not directly call storage, mail, CRM, or upload vendors. Patient/clinical data must be isolated from ordinary marketing analytics and logs.

## Open decisions requiring approval

- Astro versus another static/SSR framework.
- Markdown/MDX versus managed CMS and editor roles.
- Hosting/provider and data-region constraints.
- Form/email/CRM provider and ownership.
- Case upload storage, malware scanning, retention, access, deletion, and audit requirements.
- Analytics, consent, cookie policy, and account ownership.
- Legal approval for content, partner logos, testimonials, privacy policy, terms, and claims.
- Domain cutover strategy; no DNS change is part of discovery or implementation without explicit owner authorization.

## Foundation implementation note

The approved foundation currently uses Astro `7.5.8` and TypeScript `5.9.3` based on the package registry check performed during setup. `npm run check` and `npm run build` pass. `npm audit --omit=dev` reports unresolved transitive `css-what`/`domutils` findings; this is an open release risk, not an accepted security posture. Do not force-downgrade or suppress the findings without an ADR/update and verification.

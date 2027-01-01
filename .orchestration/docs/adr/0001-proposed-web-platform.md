# ADR-0001 — Proposed Web Platform

- **Status:** Proposed
- **Date:** 2027-01-01
- **Owners/approvers:** `{{OWNER}}` / pending
- **Evidence status:** Proposed

## Context

The replacement is a content-heavy, SEO-sensitive public site with interactive forms and a future sensitive case-upload workflow. It must be independently maintainable and minimize recurring cost and runtime attack surface.

## Requirements and constraints

REQ-001 through REQ-006 and REQ-010; no Webflow runtime dependency; separate staging/production; maintainable TypeScript-capable stack.

## Options considered

1. **Astro + TypeScript** — static/server-rendered pages by default, islands for interaction, strong SEO/performance fit, low runtime footprint.
2. **Next.js + TypeScript** — broad ecosystem and SSR capabilities, but more runtime/deployment complexity than needed for primarily content pages.
3. **Traditional SPA** — flexible interaction, but weaker default SEO/performance and more client-side runtime for this site shape.

## Decision

Recommend Astro + TypeScript as the initial platform, subject to owner approval and a small proof-of-concept benchmark. Use adapter boundaries for forms, uploads, analytics, and any future CMS.

## Consequences

Positive: low client JavaScript, static generation, simple hosting, good URL/metadata control. Trade-off: complex authenticated workflows may need a separate service; content editors may later require a CMS integration.

## Security/data/licensing

The frontend must not directly access clinical storage or third-party SDKs. Dependencies require licensing/security review. Case uploads require a separate approved design.

## Verification and rollback

Benchmark representative pages, build output, accessibility, SEO metadata, and staged deployment. This ADR remains Proposed until evidence and owner approval exist; choose the previously accepted platform only if the ADR is rejected.

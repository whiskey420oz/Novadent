# ADR-0002 — Proposed Content Model

- **Status:** Proposed
- **Date:** 2027-01-01
- **Owners/approvers:** `{{OWNER}}` / pending
- **Evidence status:** Proposed

## Context

The public site has repeated service/product templates and a large blog inventory. Webflow CMS access is unavailable. The replacement needs versioned, reviewable content and a low-cost initial operating model.

## Options considered

1. **Version-controlled Markdown/MDX** — transparent review, no CMS runtime, low cost, suitable until editor needs are proven.
2. **Managed headless CMS** — better editor experience but recurring cost, account dependency, and additional data/security surface.
3. **Custom database CMS** — maximum control but unjustified operational complexity at this stage.

## Decision

Recommend version-controlled Markdown/MDX with typed frontmatter and reusable content schemas for launch. Re-evaluate a managed CMS only after named editor workflows and permissions are approved.

## Consequences

Content changes go through Git review and deployment. Non-technical editors may need a later CMS, but this avoids recreating inaccessible Webflow administration prematurely.

## Verification and rollback

Validate frontmatter/schema, required SEO fields, links, and generated routes in CI. Roll back by reverting the content commit/artifact.

# Requirements Baseline — NovaDent Labs Philippines Replacement

**Status:** Proposed — owner review required  
**Source:** Public discovery report, project brief, and owner constraints

## Product requirements

| ID | Requirement | Priority | Acceptance direction |
|---|---|---:|---|
| REQ-001 | Reconstruct all approved public routes and preserve approved URL slugs. | P0 | Route inventory mapped to owned content; redirects documented. |
| REQ-002 | Preserve approved branding, content, SEO metadata, structured data, and internal linking. | P0 | Owner/SEO review passes; unauthorized assets excluded. |
| REQ-003 | Match approved responsive layout, typography, colors, imagery, interactions, and accessibility behavior. | P0 | Visual and responsive comparison passes at agreed viewports. |
| REQ-004 | Remove runtime dependency on Webflow wherever feasible. | P0 | No Webflow runtime requests in production unless explicitly accepted. |
| REQ-005 | Provide separately deployable staging and production environments. | P0 | Separate projects/secrets/data; staging cannot affect production. |
| REQ-006 | Establish Philippine-branch ownership of repository, deployment, secrets, analytics, and form integrations. | P0 | Named owners and access records approved. |
| REQ-007 | Preserve contact, newsletter, pickup, scanner-offer, support, and case-submission intent. | P1 | Each workflow has an approved contract and test path. |
| REQ-008 | Protect patient/clinical data and uploaded case files. | P0 | Threat model, access controls, storage, retention, deletion, audit, and privacy approval exist before implementation. |
| REQ-009 | Support maintainable content updates without depending on Webflow access. | P1 | Approved content workflow and ownership documented. |
| REQ-010 | Optimize performance, accessibility, security, and recurring operating cost. | P1 | CI and staging evidence recorded against agreed thresholds. |
| REQ-011 | Do not modify the current live site, domain, DNS, or restricted resources during discovery/build. | P0 | Change log demonstrates isolation until authorized launch. |
| REQ-012 | Do not submit production forms or use real patient data during testing. | P0 | Synthetic test data and mail/upload sinks only. |

## Explicit non-requirements / boundaries

- Recovering private Webflow source, CMS history, backend credentials, CRM access, or inaccessible automation is not assumed.
- Domain/DNS cutover is a separate owner-controlled release activity.
- Existing analytics and external account identifiers are not copied without ownership and privacy approval.

## Open approval questions

1. Which content, imagery, partner logos, testimonials, and legal documents may be republished?
2. Who owns content approval, privacy/legal approval, repository administration, hosting, and form operations?
3. Which form workflows are required for launch, and where may data be stored or sent?
4. Are blogs part of launch scope or a later migration phase?
5. What are the approved hosting budget, data-region, retention, and uptime expectations?

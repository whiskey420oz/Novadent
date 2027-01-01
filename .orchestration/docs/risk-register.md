# Risk Register

| ID | Risk/assumption | Impact | Likelihood/rationale | Mitigation | Owner | Trigger | Status |
|---|---|---|---|---|---|---|---|
| R-001 | Content/assets may not be licensed for independent reuse. | Legal/reputational | Unknown ownership | Authorization register and owner/legal approval | PM | Missing permission | Open |
| R-002 | Public forms may depend on inaccessible Webflow/third-party automation. | Lost leads or unsafe workflow | High; backend not observable | Define owned contracts; test sinks; provider decision | ARCHITECT | Form routing unknown | Open |
| R-003 | Case uploads contain sensitive clinical/patient data. | Privacy/security harm | High by field design | Threat model, isolation, encryption, access, retention, deletion | ARCHITECT/QA | Upload implementation proposed | Open |
| R-004 | Sitemap includes legacy/seasonal routes that should not be migrated unchanged. | SEO/content confusion | Medium; 140 URLs | Classify current/legacy/redirect after owner review | PM | Route approval | Open |
| R-005 | Apex/www canonical behavior is inconsistent. | Duplicate content/SEO loss | Observed publicly | Decide canonical/redirect policy before launch | ARCHITECT | Domain owner decision | Open |
| R-006 | External analytics/pixel accounts are not controlled by Philippine branch. | Privacy/operational dependency | Unknown ownership | Do not copy identifiers without approval; use owned accounts | PM | Analytics approval | Open |
| R-007 | Provider costs/data-region/retention may conflict with budget or law. | Rework/operating cost | Unknown | Compare hosting/form/storage options before ADR acceptance | ARCHITECT | Provider selection | Open |
| R-008 | Visual behavior differs at uninspected viewport widths. | Brand/UX regression | Medium; current session 484px | Approved responsive matrix and visual review | QA | Visual baseline begins | Open |
| R-009 | Current Astro dependency tree reports unresolved moderate/high npm audit findings. | Release/security risk | Observed in local audit; remediation may require version decision | Track advisory fixes; do not use `npm audit fix --force` blindly; reassess before release | ARCHITECT/DEVELOPER | Dependency update or release | Open |

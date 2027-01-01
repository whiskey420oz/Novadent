# T-104 — Frontend composition remediation

- **Objective:** Replace the raw captured-text homepage rendering with a complete, section-based NovaDent corporate experience while preserving approved content and assets.
- **Root cause:** `ReferenceText.astro` rendered every captured line as a `<p>`. The coverage correction was technically complete but made the homepage a long unstructured text stream. CSS was loading; the failure was component composition, not Tailwind/PostCSS or hydration.
- **Scope in:** Homepage section composition, shared inner-route editorial layout, local reference imagery, product/category presentation, operational details, pricing CTA, FAQ accordion, partner logos, final CTA, responsive viewport checks, and browser evidence.
- **Scope out:** Forms, clinical uploads, newsletter persistence, analytics/consent, custom-domain activation, and production DNS.
- **Acceptance criteria:** No raw `ReferenceText` stream on the homepage; all major reference sections represented by intentional components; nested routes use a structured editorial layout with visual support; local assets used; FAQ interaction accessible; no viewport overflow at required sizes; build, route, validator, and browser tests pass.
- **Status:** Implemented / Lab-verified. Real-device QA, production-domain validation, and private form integrations remain NOT RUN.

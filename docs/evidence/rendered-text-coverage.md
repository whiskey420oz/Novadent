# Rendered Text Coverage Verification

- **Date:** 2027-01-01
- **Scope:** Compare every non-empty line in each captured page's `main_text` against the generated static HTML.
- **Result:** 23,717 source lines across 140 routes; 23,717 rendered lines; **100.00% line coverage**; 0 missing lines.
- **Checks:** `npm run check`, `npm run build`, `npm run links:check`, and `python scripts/validate.py` passed.
- **Correction:** The renderer was changed from semantic-block-only output to render every captured `main_text` line, preventing text inside non-heading reference elements from being omitted.
- **Evidence status:** Lab-verified against the local generated build. A new Cloudflare deployment is required for this correction to appear on the public Worker URL.

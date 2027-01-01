# Local QA and Dependency Evidence

- **Date:** 2027-01-01
- **Commands:** `npm run links:check`; `python -m py_compile scripts/extract_public_text.py scripts/extract_public_assets.py scripts/check_internal_links.py`; `npm run format:check`; `npm run check`; `npm run build`; `python scripts/validate.py`.
- **Actual:** All local commands passed. Build generated 141 pages. Internal link audit found 0 missing targets across 39 internal route targets.
- **Dependency audit:** `npm audit --omit=dev` exited 1 with 5 findings (2 high, 3 moderate). Full output is retained in `npm-audit-omit-dev.txt`. The only proposed automatic remediation is a breaking Astro downgrade, so it was not applied.
- **Evidence status:** Lab-verified for local QA; dependency risk remains open.

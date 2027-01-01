# Website-wide design audit evidence

- **Date:** 2027-01-01
- **Scope:** Homepage, product detail, service detail, blog article, support FAQ, contact, Products directory, Support directory, branded 404, and shared navigation/footer.
- **Reference:** Public `https://www.novadentlabs.ph/` inspected in Chromium for the homepage composition, section rhythm, imagery, navigation shell, and responsive behavior. No changes were made to the live reference site.
- **Finding:** CSS was loading correctly. The primary defect was presentation composition: the shared content renderer exposed captured text as a continuous paragraph stream, and the homepage had no section components below the hero.
- **Correction:** Homepage now uses designed sections in `src/components/HomeSections.astro`. Shared inner routes now use `route-editorial` with a content column, visual aside, and responsive layout. `ReferenceText.astro` renders structured blocks and keeps additional captured lines behind an accessible details disclosure.
- **Browser result:** Representative routes rendered with the shared editorial layout, visual aside, no horizontal overflow, and no console errors. The remediated Zirconia route screenshot is stored at `docs/evidence/zirconia-route-remediated-mobile.png`.
- **Automated result:** Playwright inspected the required 1920, 1440, 1280, 1024, 768, 430, 390, 375, and 320 widths. 22 tests passed; 5 desktop navigation checks were intentionally skipped because the mobile control is hidden at desktop widths.
- **Evidence status:** Lab-verified
- **Limitations:** Full-page screenshot artifacts for every one of the 140 routes are NOT RUN. The route family audit covered representative product, service, blog, support, contact, directory, and error routes; production-domain validation, real-device QA, Lighthouse, and staging UAT remain NOT RUN.

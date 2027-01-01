# NovaDent Labs Philippines Replacement — Discovery Report

**Status:** Proposed — requires owner review before architecture approval or implementation  
**Discovery date:** 2027-01-01  
**Reference:** https://www.novadentlabs.ph/  
**Method:** Read-only browser/Playwright inspection of publicly accessible pages, DOM/accessibility snapshots, computed styles, public resource URLs, forms, links, and screenshots. No form was submitted, no private resource was accessed, and no live site configuration was changed.

## 1. Executive summary

The public site is a multi-page dental-laboratory marketing and lead-generation website. It presents NovaDent Labs Philippines as a Quezon City laboratory opening in January 2027, with nationwide services for fixed and removable prosthetics, implants, appliances, digital workflows, pickup/delivery, support, and an intraoral-scanner offer.

The site is visually and technically consistent with a Webflow-published site: Webflow icon font, Webflow-style asset paths, bundled jQuery/site JavaScript, generated CSS, and same-origin form actions are publicly observable. This is evidence of the delivery platform, not evidence that the original CMS, form handlers, CRM, email routing, or administrative source can be recovered.

**Current conclusion:** The public presentation layer and content model are substantially recoverable. Backend behavior, CMS editing workflow, form destinations, email/CRM automation, analytics ownership, and operational case-processing systems are not recoverable with confidence through public inspection alone.

## 2. Public route inventory

### Primary and service routes

- `/` — homepage
- `/products` — product/service overview
- `/dental-lab-philippines` — national dental-lab landing page
- `/for-dentists` — dentist partner page
- `/services/fixed-prosthetics`
- `/services/removable-prosthetics`
- `/services/implants`
- `/services/dental-appliances`
- `/services/soma-appliance-flagship-product`
- `/intraoral-scanners` — scanner offer/application landing page

### Product routes

- `/products/zirconia`
- `/products/ips-emax`
- `/products/metal-restorations`
- `/products/porcelain-fused-to-zirconia-pfz`
- `/products/porcelain-fused-to-metal-pfm`
- `/products/acrylic-dentures`
- `/products/cobalt-chrome-framework-cocr`
- `/products/valplast-flexible-partial-denture`
- `/products/custom-trays`
- `/products/bar-with-locators`
- `/products/surgical-guide`
- `/products/all-on-x`
- `/products/implant-bundle`
- `/products/toronto-bridge`
- `/products/customised-abutments`

### Contact and operational routes

- `/contact`
- `/contact/pickup`
- `/contact/rx`
- `/support`
- `/support/faq`
- `/support/turnaround-times`
- `/support/delivery-shipping`
- `/scanner-connection`

### Company, resources, and legal routes

- `/about-us`
- `/testimonials-case-studies`
- `/certifications-compliance`
- `/blogs`
- `/warranty-product-policy`
- `/privacy-policy`
- `/intraoral-scanner-offer-terms`

## 3. Publicly observed content and functionality

### Homepage

- Hero statement: Philippine digital dental laboratory for crowns, implants, and prosthetics.
- Opening/operational notice: January 2027, Quezon City, Metro Manila.
- Phone/WhatsApp contact and stated weekday hours.
- Scanner promotion.
- Product categories: fixed prosthetics, appliances, implants, removable prosthetics.
- Benefits/partnering section, price-sheet CTA, FAQ, partner logos, newsletter subscription, social links, and footer legal/navigation.

### Services and products

The public content covers zirconia, e.max, metal/PFM/PFZ, dentures, cobalt chrome, Valplast, custom trays, implant bars/locators, surgical guides, All-on-X, implant bundles, Toronto bridges, custom abutments, appliances, and SOMA appliance. Product detail pages share a highly repeated template and have a common global footer/newsletter form.

### Forms observed — not submitted

1. **General lead/contact form** on many pages: first name, last name, email, phone, clinic, country, optional state/province. Some versions include UTM fields.
2. **Scanner offer form** at `/intraoral-scanners`: name, email, phone, practice, PRC license, address, monthly lab spend, dentist count, current lab, scanner ownership, and UTM fields.
3. **Pickup booking form** at `/contact/pickup`: name, clinic, email, phone, address components, closing time, readiness confirmation, and UTM fields.
4. **Case submission form** at `/contact/rx`: dentist/clinic details, patient name, Rx upload, bite registration, practice/PRC information, scan uploads (upper/lower/pre-op), case photos, notes, and attribution fields.
5. **Support/registration form** at `/support`: business registration, TIN, PRC details, practice addresses, technician/accounts contacts, invoiced dentists, signature, position, and date.
6. **Newsletter forms**: email plus hidden landing-page field.

All observed forms have same-origin `GET` actions in the public DOM. This does not establish whether Webflow processes them, forwards them, or whether a separate integration intercepts them. File upload field names are visible on the case form, but storage and processing are not publicly discoverable.

## 4. Branding and visual system

### Observed typography

- Body: IBM Plex Sans, with Arial fallback.
- Display headings: Recoleta, Georgia fallback.
- Other loaded font family: Kumbh Sans; DM Sans is referenced but not necessarily loaded on the inspected view.
- Headings use a large serif display treatment, green accent color, and tight tracking.

### Observed colors and mood

- Deep green/teal background sections.
- Bright mint/green accent, observed heading color approximately `rgb(47, 182, 163)`.
- White/light neutral surfaces and dark near-black body text.
- Strong contrast between dark green content bands and bright CTA buttons.

### Layout and interaction

- Repeated global header/navigation and footer.
- Hero sections with large display typography, product imagery, and CTA buttons.
- Product/service cards and repeated conversion bands.
- FAQ accordion/list behavior.
- Swiper CSS dependency is publicly loaded.
- Lazy-loaded imagery is observable on some pages; some image natural dimensions were zero before scrolling.
- Public inspection was performed in a 484×880 Chromium viewport. A full responsive matrix (mobile/tablet/desktop widths and interaction recordings) remains a discovery task before visual sign-off.

## 5. Public assets and integrations observed

### Same-origin assets

- `/css/novadent-labs.shared.5b05dc913.min.css`
- `/css/header-logo.css`
- `/js/jquery.js`
- `/js/novadent-labs.def2301a.541850ac3235e91d.js`
- `/images/*` WebP/SVG imagery and partner logos
- Webflow icon font embedded in the public stylesheet

### Third-party/public resources

- Google Tag Manager container observed: `GTM-5MKQLLGD`
- Ryze pixel observed
- Cloudflare challenge and Cloudflare Insights resources observed
- Swiper 12.2.0 stylesheet from jsDelivr
- Social links: Facebook, Instagram, LinkedIn, TikTok
- External Australian branch link: `https://novadentlabs.com.au/`

These identifiers must not be copied into the replacement without owner confirmation, privacy review, and confirmation that the Philippine branch controls the accounts.

## 6. Recoverability classification

| Area | Publicly recoverable | Not established publicly | Action |
|---|---|---|---|
| Route structure, visible copy, headings, CTAs | Yes | — | Capture into approved content inventory |
| Public images and logos | Usually downloadable | License/ownership and source originals | Confirm authorization/licensing before reuse |
| Typography and visible colors | Yes | Design token source | Recreate as owned tokens after visual approval |
| Responsive CSS behavior | Partially | Full breakpoint/interaction coverage | Run approved responsive Playwright matrix |
| Animations and transitions | Partially observable | Complete interaction state inventory | Inspect without altering state/data |
| Form fields and visible validation | Yes | Submission destination/automation | Obtain owner requirements; build new backend contract |
| Uploaded case-file handling | Field exists | Storage, malware scan, retention, notifications, access controls | Treat as new sensitive workflow; threat model required |
| CMS collections/blog editing | Public output only | Original CMS schema/editor history | Create owned content model from observed pages |
| Analytics/tag ownership | Script IDs visible | Account ownership/consent configuration | Owner confirmation and privacy review |
| CRM/email/workflow integrations | Not recoverable from markup alone | Providers, credentials, routing, templates | New integration decision; do not infer |
| Webflow admin/source/CMS | No | Private credentials and source | Explicitly out of scope |
| DNS/domain configuration | No | Registrar/DNS ownership and current records | Owner-managed migration plan only |

## 7. Safety and privacy findings

- The case form accepts patient name and clinical files. The replacement must not send those fields to an unapproved third party.
- Discovery did not submit any form and used no real patient information.
- The existing public privacy policy references the Philippines Data Privacy Act of 2012 and patient-data protection; the replacement requires owner/legal review rather than blind copying.
- Form actions, upload handling, notification routing, retention, access, audit logging, and deletion are unresolved requirements.
- Existing analytics/pixel resources should be treated as optional and subject to consent, ownership, and privacy approval.

## 8. Discovery gaps and next read-only tasks

- Run a complete route-by-route responsive matrix at approved viewport sizes.
- Capture screenshots for representative home, service, product, form, support, and legal pages.
- Inspect hover/focus/menu/accordion/modal states without submitting forms.
- Record CSS breakpoints, animation names/timing, image dimensions, and alt-text inventory.
- Inspect public `robots.txt`, sitemap(s), canonical/meta/OG/Twitter metadata, structured data, and HTTP cache/security headers.
- Determine whether public blog/article routes are linked from `/blogs` and inventory them without crawling beyond public access.
- Obtain written authorization for content, logos, testimonials, partner marks, legal copy, and offer terms before republication.

## 9. Approval gate

This report is **Proposed**, not approved. No application implementation, production form wiring, domain/DNS change, or external account creation should begin until the owner approves:

1. Discovery scope and content/branding reuse rights.
2. The architecture proposal in `architecture-proposal.md`.
3. The roadmap and phase gates in `development-roadmap.md`.
4. Data/privacy requirements for forms and clinical uploads.
5. The repository/deployment ownership model.

## 10. SEO, robots, sitemap, and additional public inventory

- `robots.txt` is publicly available and allows `/`, disallows `/api/` and `/thank-you`, and points to `https://novadentlabs.ph/sitemap.xml`.
- `sitemap.xml` is publicly available and exposes a larger inventory than the primary navigation, including approximately 60+ blog URLs, legacy/seasonal routes, and additional product/service routes.
- Sitemap host is the apex domain (`novadentlabs.ph`) while inspected navigation uses `www.novadentlabs.ph`; canonical metadata on the homepage points to the apex domain. This host/canonical policy must be deliberately preserved or corrected in the replacement.
- Homepage metadata includes a description, Open Graph title/description/type, Twitter title/description/card, viewport, canonical link, favicon, and Apple touch icon.
- Additional sitemap-only routes include `/black-friday-deals`, `/for-dental-specialists`, `/intraoral-scanner-comparison`, `/products/bleaching-trays`, `/products/expansion-device`, `/products/hard-soft-night-guard`, `/products/orthodontic-retainer`, and `/products/pmma-snap-on-smile`, plus many blog articles. These are discovery candidates and must be checked read-only before being classified as current, legacy, or redirect content.

The sitemap is a source for route discovery, not authorization to copy content or claims. Article content, promotional terms, product claims, partner marks, and legal text require the authorization register and owner/legal approval.

## Additional completed findings

- Sitemap contains 140 public URLs at discovery time: company, service, product, legal/support, seasonal promotion, and a large blog/article inventory.
- Every sitemap URL sampled through read-only browser fetch returned HTTP 200 with a title and H1; this is not an authorization or content-reuse decision.
- Sitemap-only product routes include bleaching trays, expansion devices, hard/soft night guards, orthodontic retainers, PMMA Snap-On Smile, and space maintainers.
- Sitemap-only service/content routes include `/for-dental-specialists`, `/intraoral-scanner-comparison`, and `/black-friday-deals`.
- Sitemap-only blog URLs add a substantial editorial inventory beyond the navigation. Blog content should be treated as a separate migration/authorization workstream.
- Detected responsive media-query breakpoints: max-width 991px, 767px, 479px; min-width 768px, 992px, 1280px, 1440px, and 1920px. Actual visual validation at each width remains pending because this browser session exposed a 484×880 viewport.
- Mobile menu exposes grouped navigation for Services, About Us, and Resources, with keyboard/accessibility state via `aria-expanded`.

## 11. Visual and interaction evidence

- Captured `docs/evidence/homepage-mobile-menu.png` from the public site at the available 484×880 Chromium viewport with the mobile menu open.
- The mobile navigation uses a rounded light panel over a deep green page, with grouped Services/About Us/Resources controls, and prominent rounded Submit a Case and Contact CTAs.
- Observed transitions include menu transform, button color/background transitions, and a scrolling marquee animation. The homepage has lazy-loaded content imagery and a mix of eager/lazy partner imagery.
- Console inspection showed repeated HTTP 404 responses from the Ryze pixel endpoints (`px.get-ryze.ai`). This is recorded as an observation of the current public page, not a defect to repair in the existing site and not a dependency to copy automatically.

## 12. Complete public text extraction

A read-only source snapshot now captures **140/140 sitemap pages** with approximately **2.2 million characters** of visible text, page metadata, headings, canonical URLs, and form field descriptors. The snapshot is stored in `docs/public-text-snapshot.json` and can be regenerated with `python scripts/extract_public_text.py`.

This establishes 100% text-source coverage for the captured sitemap at the snapshot time. It does **not** establish authorization to republish the text, legal accuracy, backend recovery, or production readiness. Publication remains governed by `docs/authorization-register.md`.

# Public Text Snapshot

A complete read-only text snapshot is stored in `public-text-snapshot.json`.

- Source: `https://www.novadentlabs.ph/sitemap.xml`
- Pages captured: 140/140
- Capture method: public HTTP GET, HTML visible-text parsing, and browser/Playwright discovery cross-check
- Total captured visible text: approximately 2.2 million characters
- Form structures captured: 183 form instances (field names/types only; no values submitted or collected)
- Includes: URL/path, title, canonical, metadata, H1/H2/H3 headings, form field descriptors, and visible body text
- Excludes: scripts/styles as content, private CMS data, backend records, submissions, uploads, credentials, and inaccessible resources

This is a source snapshot, not an approval that the content, claims, images, trademarks, testimonials, privacy text, or legal terms may be republished. Use the authorization register before publishing migrated text.

Regenerate with:

```bash
python scripts/extract_public_text.py
```

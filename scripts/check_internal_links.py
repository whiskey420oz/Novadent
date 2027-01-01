#!/usr/bin/env python3
"""Check generated HTML for broken same-site route links."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
HREF = re.compile(r'href="([^"]+)"')
STATIC_EXTENSIONS = (".css", ".js", ".svg", ".png", ".webp", ".jpg", ".jpeg", ".ico", ".woff", ".woff2")


def target_for(href: str) -> Path | None:
    parsed = urlsplit(href)
    if parsed.scheme or parsed.netloc or not parsed.path.startswith("/"):
        return None
    if parsed.path.lower().endswith(STATIC_EXTENSIONS):
        return None
    route = parsed.path.rstrip("/")
    return DIST / ("index.html" if not route else route.lstrip("/") + "/index.html")


def main() -> int:
    files = list(DIST.rglob("*.html"))
    targets = set()
    for document in files:
        for href in HREF.findall(document.read_text(encoding="utf-8", errors="replace")):
            target = target_for(href)
            if target:
                targets.add(target)
    missing = sorted(target for target in targets if not target.exists())
    print(f"HTML files: {len(files)}")
    print(f"Internal route targets: {len(targets)}")
    print(f"Missing targets: {len(missing)}")
    for target in missing:
        print(target.relative_to(DIST))
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())

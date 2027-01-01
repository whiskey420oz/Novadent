#!/usr/bin/env python3
"""Capture public, visible text and metadata from the reference sitemap.

Read-only: never submits forms, uploads files, or sends non-GET requests.
"""
from __future__ import annotations

import html
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SOURCE = "https://www.novadentlabs.ph/sitemap.xml"
OUT = ROOT / "docs" / "public-text-snapshot.json"
SKIP = {"script", "style", "noscript", "svg", "template"}
WS = re.compile(r"\s+")


def get(url: str) -> str:
    request = Request(url, headers={"User-Agent": "UniversalDev-public-discovery/1.0"})
    with urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8", errors="replace")


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.title: list[str] = []
        self.headings: dict[str, list[str]] = {"h1": [], "h2": [], "h3": []}
        self.body: list[str] = []
        self.main_body: list[str] = []
        self.in_main = 0
        self.main_blocks: list[dict[str, str]] = []
        self.block_tag: str | None = None
        self.block_parts: list[str] = []
        self.current_heading: str | None = None
        self.forms: list[dict] = []
        self.form: dict | None = None
        self.meta: dict[str, str] = {}
        self.canonical = ""

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr = dict(attrs)
        if tag in SKIP:
            self.skip += 1
            return
        if tag == "title":
            self.current_heading = "title"
        elif tag in self.headings:
            self.current_heading = tag
        elif tag == "body":
            self.current_heading = None
        elif tag == "main":
            self.in_main += 1
        elif tag in {"h1", "h2", "h3", "p", "li"} and self.in_main:
            self.block_tag = tag
            self.block_parts = []
        elif tag == "form":
            self.form = {"action": attr.get("action", ""), "method": attr.get("method", "get"), "fields": []}
        elif tag in {"input", "select", "textarea", "button"} and self.form is not None:
            field = {k: attr.get(k, "") for k in ("name", "type", "id", "aria-label", "placeholder", "required") if attr.get(k) is not None}
            if field or tag == "button":
                field["tag"] = tag
                self.form["fields"].append(field)
        elif tag == "meta":
            key = attr.get("name") or attr.get("property")
            if key and attr.get("content"):
                self.meta[key] = attr["content"] or ""
        elif tag == "link" and attr.get("rel") == "canonical":
            self.canonical = attr.get("href", "") or ""

    def handle_endtag(self, tag: str) -> None:
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if tag == "main":
            self.in_main = max(0, self.in_main - 1)
            return
        if tag in {"h1", "h2", "h3", "p", "li"} and self.block_tag == tag:
            text = WS.sub(" ", " ".join(self.block_parts)).strip()
            if text:
                self.main_blocks.append({"tag": tag, "text": text})
            self.block_tag = None
            self.block_parts = []
            return
        if tag == "title" or tag in self.headings:
            self.current_heading = None
        elif tag == "form" and self.form is not None:
            self.forms.append(self.form)
            self.form = None

    def handle_data(self, data: str) -> None:
        if self.skip:
            return
        text = WS.sub(" ", html.unescape(data)).strip()
        if not text:
            return
        if self.current_heading == "title":
            self.title.append(text)
        elif self.current_heading in self.headings:
            self.headings[self.current_heading].append(text)
        self.body.append(text)
        if self.in_main:
            self.main_body.append(text)
            if self.block_tag:
                self.block_parts.append(text)


def parse(url: str) -> dict:
    try:
        parser = PageParser()
        parser.feed(get(url))
        return {
            "url": url,
            "path": urlparse(url).path or "/",
            "status": "ok",
            "title": " ".join(parser.title),
            "canonical": parser.canonical,
            "meta": parser.meta,
            "headings": {k: list(dict.fromkeys(v)) for k, v in parser.headings.items()},
            "forms": parser.forms,
            "visible_text": "\n".join(parser.body),
            "main_text": "\n".join(parser.main_body),
            "main_blocks": parser.main_blocks,
        }
    except Exception as exc:  # keep one unavailable URL from losing the snapshot
        return {"url": url, "path": urlparse(url).path or "/", "status": "error", "error": str(exc)}


def main() -> int:
    sitemap = get(SOURCE)
    urls = re.findall(r"<loc>(.*?)</loc>", sitemap, flags=re.I | re.S)
    urls = [html.unescape(WS.sub("", url)) for url in urls]
    pages: list[dict] = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = [pool.submit(parse, url) for url in urls]
        for future in as_completed(futures):
            pages.append(future.result())
    pages.sort(key=lambda p: p["url"])
    payload = {
        "snapshot_at": datetime.now(timezone.utc).isoformat(),
        "source": SOURCE,
        "method": "Public GET only; visible text/metadata parsed; no forms submitted; no uploads; no private resources.",
        "count": len(pages),
        "successes": sum(p.get("status") == "ok" for p in pages),
        "errors": sum(p.get("status") == "error" for p in pages),
        "pages": pages,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {payload['successes']}/{payload['count']} pages to {OUT}")
    return 0 if payload["errors"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())



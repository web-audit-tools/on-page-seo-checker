#!/usr/bin/env python3
"""Zero-dependency local HTML on-page SEO auditor using Python's stdlib html.parser."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path


class SEOParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self._in_title = False
        self.meta_desc = ""
        self.canonical = ""
        self.og_title = ""
        self.html_lang = ""
        self.h1_count = 0
        self.h2_count = 0
        self.img_total = 0
        self.img_missing_alt = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.html_lang = a.get("lang", "")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            if a.get("name", "").lower() == "description":
                self.meta_desc = a.get("content", "")
            if a.get("property", "").lower() == "og:title":
                self.og_title = a.get("content", "")
        elif tag == "link" and a.get("rel", "").lower() == "canonical":
            self.canonical = a.get("href", "")
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "h2":
            self.h2_count += 1
        elif tag == "img":
            self.img_total += 1
            if not a.get("alt", "").strip():
                self.img_missing_alt += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a local HTML file for core on-page SEO tags.")
    parser.add_argument("html_file", type=Path)
    args = parser.parse_args()

    p = SEOParser()
    p.feed(args.html_file.read_text(encoding="utf-8"))

    print(f"On-Page SEO Audit: {args.html_file}")
    print("-" * 52)
    print(f"<html lang>:      {p.html_lang or 'MISSING'}")
    print(f"<title> ({len(p.title)} ch): {p.title or 'MISSING'}")
    print(f"Meta description: {len(p.meta_desc)} chars {'(OK)' if 70 <= len(p.meta_desc) <= 160 else '(CHECK)'}")
    print(f"Canonical:        {p.canonical or 'MISSING'}")
    print(f"OG Title:         {p.og_title or 'MISSING'}")
    print(f"Headings:         H1={p.h1_count} {'(OK)' if p.h1_count == 1 else '(CHECK)'} | H2={p.h2_count}")
    print(f"Images:           total={p.img_total} | missing_alt={p.img_missing_alt}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

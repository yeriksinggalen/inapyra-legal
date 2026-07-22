#!/usr/bin/env python3
"""Dependency-free structural validation for the INAPYRA static site."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import re
import sys

ROOT = Path(__file__).resolve().parent
PAGES = ["index.html", "privacy-policy.html", "terms-and-conditions.html", "account-deletion.html", "support.html"]
REQUIRED = PAGES + ["assets/style.css", "README.md"]

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.title = False; self.in_title = False; self.lang = None; self.links = []; self.styles = []
    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "html": self.lang = data.get("lang")
        if tag == "title": self.in_title = True
        if tag == "a" and data.get("href"): self.links.append(data["href"])
        if tag == "link" and data.get("rel") == "stylesheet": self.styles.append(data.get("href", ""))
    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
    def handle_data(self, data):
        if self.in_title and data.strip(): self.title = True

errors = []
for relative in REQUIRED:
    path = ROOT / relative
    if not path.is_file() or path.stat().st_size == 0: errors.append(f"missing or empty: {relative}")
for page in PAGES:
    path = ROOT / page
    if not path.exists(): continue
    text = path.read_text(encoding="utf-8")
    parser = PageParser(); parser.feed(text)
    if not parser.title: errors.append(f"missing title: {page}")
    if not parser.lang: errors.append(f"missing language declaration: {page}")
    if "assets/style.css" not in parser.styles: errors.append(f"missing shared stylesheet: {page}")
    if 'id="id"' not in text or 'id="en"' not in text: errors.append(f"missing bilingual sections: {page}")
    if "/Users/" in text or "localhost" in text: errors.append(f"local absolute path: {page}")
    for link in parser.links + parser.styles:
        parsed = urlparse(link)
        if parsed.scheme or link.startswith("#"): continue
        target = (path.parent / parsed.path).resolve()
        if parsed.path and not target.exists(): errors.append(f"broken link in {page}: {link}")

public_text = "\n".join((ROOT / name).read_text(encoding="utf-8") for name in REQUIRED if (ROOT / name).exists())
secret_pattern = "-----" + r"BEGIN (?:RSA )?PRIVATE KEY-----|api[ _-]secret\s*[:=]|cloud" + r"inary://[^\s]+:[^\s]+@"
for label, pattern in {"placeholder": r"\[PUBLIC_SUPPORT_EMAIL\]|TODO|PLACEHOLDER", "secret-like value": secret_pattern}.items():
    if re.search(pattern, public_text, re.I): errors.append(label)

if errors:
    print("Validation failed:\n- " + "\n- ".join(sorted(set(errors)))); sys.exit(1)
print(f"Validated {len(PAGES)} HTML pages and {len(REQUIRED)} required files.")

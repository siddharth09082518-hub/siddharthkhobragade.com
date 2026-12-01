#!/usr/bin/env python3
"""Validate generated article JSON-LD for consistency with visible page content."""
import html
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
errors = []
checked = 0

def text_only(s):
    return html.unescape(html.unescape(re.sub(r"<[^>]+>", "", s))).strip()

for path in sorted(ROOT.glob("*.html")):
    source = path.read_text(encoding="utf-8")
    scripts = re.findall(r'<script type="application/ld\+json">(.*?)</script>', source, re.S)
    if not scripts:
        continue
    parsed = []
    for raw in scripts:
        try:
            obj = json.loads(raw)
            parsed.extend(obj if isinstance(obj, list) else [obj])
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}: malformed JSON-LD: {exc}")
    articles = [obj for obj in parsed if obj.get("@type") == "BlogPosting"]
    if not articles:
        continue
    checked += 1
    if len(articles) != 1:
        errors.append(f"{path.name}: expected exactly one BlogPosting; found {len(articles)}")
        continue
    article = articles[0]
    title_match = re.search(r'<h1[^>]*>(.*?)</h1>', source, re.S)
    visible_title = text_only(title_match.group(1)) if title_match else ""
    canonical_match = re.search(r'<link rel="canonical" href="([^"]+)"', source)
    canonical = html.unescape(canonical_match.group(1)) if canonical_match else ""
    og_match = re.search(r'<meta property="og:image" content="([^"]+)"', source)
    og_image = html.unescape(og_match.group(1)) if og_match else ""
    page_ref = article.get("mainEntityOfPage", {})
    page_url = page_ref.get("@id") if isinstance(page_ref, dict) else page_ref

    if article.get("headline") != visible_title:
        errors.append(f"{path.name}: schema headline does not match visible H1 ({article.get('headline')!r} vs {visible_title!r})")
    if not canonical or page_url != canonical:
        errors.append(f"{path.name}: canonical and mainEntityOfPage do not match")
    if not article.get("image") or article.get("image") != og_image:
        errors.append(f"{path.name}: schema image and og:image do not match")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(article.get("datePublished", ""))):
        errors.append(f"{path.name}: datePublished missing or not YYYY-MM-DD")
    if not article.get("author", {}).get("name"):
        errors.append(f"{path.name}: author name missing")
    if not article.get("description"):
        errors.append(f"{path.name}: description missing")

    faq_nodes = [obj for obj in parsed if obj.get("@type") == "FAQPage"]
    faq_section_match = re.search(r'<section id="faq".*?</section>', source, re.S)
    faq_section = faq_section_match.group(0) if faq_section_match else ""
    details = re.findall(r'<details>(.*?)</details>', faq_section, re.S)
    visible_questions = []
    for detail in details:
        q = re.search(r'<summary>(.*?)</summary>', detail, re.S)
        if q:
            visible_questions.append(text_only(q.group(1)))
    schema_questions = []
    for faq in faq_nodes:
        schema_questions.extend([q.get("name", "") for q in faq.get("mainEntity", [])])
    if visible_questions != schema_questions:
        errors.append(f"{path.name}: FAQ schema questions do not match visible FAQ (visible={len(visible_questions)}, schema={len(schema_questions)})")
    if len(faq_nodes) > 1:
        errors.append(f"{path.name}: duplicate FAQPage schema blocks")

if checked == 0:
    errors.append("No generated BlogPosting pages found; did the site build run?")
print(f"Structured data validation: {checked} article pages checked.")
if errors:
    print("\n".join("ERROR: " + e for e in errors))
    sys.exit(1)
print("PASS: JSON-LD is valid and matches article metadata/visible FAQ.")

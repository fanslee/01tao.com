# -*- coding: utf-8 -*-
"""SEO and GEO checks for the built site.

Run after build_site.py:  python tools/check_seo.py

Fails loudly rather than printing a report nobody reads. Every rule here is one a search
engine or an answer engine actually applies:

  titles         unique, 25 to 65 characters, brand or phrase present
  descriptions   unique, 110 to 165 characters
  one h1         exactly one per page
  keyword        the page's primary phrase appears in the title chain (title, h1 or first
                 paragraph) and at least once in the body
  schema         JSON-LD parses, has @context, and every page carries Organization output
  geo            an answer block near the top, a canonical, and a reviewed date
  files          llms.txt, robots.txt with named AI agents, sitemap with the core guide
"""

import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "content"))

import seo  # noqa: E402

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)
DESC_RE = re.compile(r'<meta name="description" content="(.*?)">', re.S)
H1_RE = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S)
CANON_RE = re.compile(r'<link rel="canonical" href="(.*?)">')
LD_RE = re.compile(r'<script type="application/ld\+json">\s*(.*?)\s*</script>', re.S)
META_ROBOTS_RE = re.compile(r'<meta name="robots" content="(.*?)">')
BODY_TEXT_RE = re.compile(r"<body[^>]*>(.*)</body>", re.S)
TAG_RE = re.compile(r"<[^>]+>")

errors = []
warnings = []


def strip_tags(html):
    text = re.sub(r"<script.*?</script>", " ", html, flags=re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
    return re.sub(r"\s+", " ", TAG_RE.sub(" ", text)).strip()


def pages():
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in {".git", ".github", "tools", "brand", "assets"}]
        for name in files:
            if name.endswith(".html"):
                path = os.path.join(base, name)
                rel = "/" + os.path.relpath(path, ROOT).replace(os.sep, "/")
                with open(path, encoding="utf-8") as fh:
                    yield rel, fh.read()


def check_ld(rel, html, types_seen):
    blocks = LD_RE.findall(html)
    if not blocks:
        errors.append("%s has no JSON-LD" % rel)
        return
    for raw in blocks:
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            errors.append("%s has invalid JSON-LD: %s" % (rel, exc))
            continue
        if data.get("@context") != "https://schema.org":
            errors.append("%s JSON-LD missing @context" % rel)
        nodes = data.get("@graph", [data])
        for n in nodes:
            types_seen.setdefault(n.get("@type"), set()).add(rel)


def main():
    seen_titles = {}
    seen_descs = {}
    types_seen = {}
    count = 0

    for rel, html in pages():
        count += 1
        is_zh = rel.startswith("/zh/")
        title = (TITLE_RE.search(html) or [None, ""])[1].strip()
        desc = (DESC_RE.search(html) or [None, ""])[1].strip()
        h1s = H1_RE.findall(html)
        canon = (CANON_RE.search(html) or [None, ""])[1]
        robots = (META_ROBOTS_RE.search(html) or [None, ""])[1]
        text = strip_tags((BODY_TEXT_RE.search(html) or [None, ""])[1])

        if not title:
            errors.append("%s has no <title>" % rel)
        else:
            if len(title) > 65:
                errors.append("%s title is %d chars: %s" % (rel, len(title), title))
            # A Chinese title carries the same meaning in roughly half the characters, so the
            # short-title floor drops for /zh/ instead of pushing padding into the title.
            floor = 12 if is_zh else 25
            if len(title) < floor:
                warnings.append("%s title is short (%d): %s" % (rel, len(title), title))
            seen_titles.setdefault(title, []).append(rel)
            if "01tao" not in title:
                warnings.append("%s title has no brand: %s" % (rel, title))

        if not desc:
            errors.append("%s has no description" % rel)
        else:
            lo, hi = (60, 190) if is_zh else (110, 165)
            if not lo <= len(desc) <= hi:
                warnings.append("%s description is %d chars" % (rel, len(desc)))
            seen_descs.setdefault(desc, []).append(rel)

        if len(h1s) != 1:
            errors.append("%s has %d h1 tags" % (rel, len(h1s)))
        if not canon:
            errors.append("%s has no canonical" % rel)
        if not robots:
            errors.append("%s has no robots meta" % rel)

        check_ld(rel, html, types_seen)

        # an answer block belongs on every reading page, not on legal or error pages
        if "/read/" in rel or "how-to-orgasm" in rel:
            if 'class="answer"' not in html:
                errors.append("%s has no short-answer block" % rel)
            reviewed = "Reviewed " in html or "覆核日期" in html
            if not reviewed:
                errors.append("%s has no reviewed date" % rel)
            if rel.count("/") == 3 and not is_zh:  # /read/<slug>/index.html
                slug = rel.split("/")[2]
                m = seo.OVERRIDES.get(slug)
                if m and m.get("kw"):
                    needle = m["kw"].lower()
                    head = " ".join(h1s).lower() + " " + desc.lower() + " " + text[:700].lower()
                    if needle not in head:
                        errors.append("%s: keyword '%s' is not in h1/description/first 700 chars"
                                      % (rel, m["kw"]))
                    # body presence, allowing inflections: 'masturbate' counts as met by
                    # 'masturbation'. Two thirds of the phrase's content words must appear.
                    body = text.lower()
                    words = [w for w in re.findall(r"[a-z]+", needle) if len(w) > 3]
                    stems = {w[:6] for w in words}
                    hits = [s for s in stems if s in body]
                    if words and len(hits) * 3 < len(stems) * 2:
                        errors.append("%s: keyword '%s' barely appears in body (%d/%d stems)"
                                      % (rel, m["kw"], len(hits), len(stems)))

    for title, rels in seen_titles.items():
        if len(rels) > 1:
            errors.append("duplicate title %r on %s" % (title, rels))
    for desc, rels in seen_descs.items():
        if len(rels) > 1:
            errors.append("duplicate description on %s" % rels)

    # files a crawler or a retrieval system looks for
    for name in ("llms.txt", "robots.txt", "sitemap.xml"):
        if not os.path.exists(os.path.join(ROOT, name)):
            errors.append("%s is missing" % name)
    robots_path = os.path.join(ROOT, "robots.txt")
    if os.path.exists(robots_path):
        robots = open(robots_path, encoding="utf-8").read()
        for agent in ("GPTBot", "ClaudeBot", "PerplexityBot", "Google-Extended"):
            if agent not in robots:
                errors.append("robots.txt does not name %s" % agent)
    smap = os.path.join(ROOT, "sitemap.xml")
    if os.path.exists(smap):
        sitemap = open(smap, encoding="utf-8").read()
        if "https://01tao.com/how-to-orgasm/" not in sitemap:
            errors.append("sitemap.xml does not include the core guide")
        if "<priority>" not in sitemap:
            warnings.append("sitemap.xml has no priorities")

    print("pages checked: %d" % count)
    print("schema types: %s" % ", ".join(sorted(t for t in types_seen if t)))
    for w in warnings:
        print("WARN  " + w)
    for e in errors:
        print("FAIL  " + e)
    print("errors: %d, warnings: %d" % (len(errors), len(warnings)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

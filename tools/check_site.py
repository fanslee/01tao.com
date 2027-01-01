# -*- coding: utf-8 -*-
"""Sanity checks: internal links resolve, no orphan assets, no accidental Chinese text.

Run: python tools/check_site.py
"""

import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
HREF = re.compile(r'(?:href|src|content)="(/[^"#?]*)"')
CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
# The language toggle is the one place English pages legitimately carry Chinese: it has to be
# labelled 廣東話 for the reader who wants it. Everything else on an English page stays English.
LANG_SWITCH = re.compile(r'<p class="lang-switch".*?</p>', re.S)


def target_for(url):
    path = os.path.join(ROOT, url.lstrip("/").replace("/", os.sep))
    if url.endswith("/"):
        return os.path.join(path, "index.html")
    return path


problems = []
html_files = []
for base, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in (".git", "tools")]
    for name in files:
        if name.endswith(".html"):
            html_files.append(os.path.join(base, name))

words = 0
for path in html_files:
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    words += len(re.findall(r"[A-Za-z']+", text))
    for url in set(HREF.findall(text)):
        if not os.path.exists(target_for(url)):
            problems.append("%s -> %s" % (os.path.relpath(path, ROOT), url))
    if CJK.search(LANG_SWITCH.sub("", text)) and not os.path.relpath(path, ROOT).startswith("zh" + os.sep):
        problems.append("%s contains CJK characters" % os.path.relpath(path, ROOT))

# every file in assets/img should be referenced somewhere
referenced = set()
ASSET = re.compile(r'assets/img/([\w.\-]+)')
for path in html_files:
    with open(path, encoding="utf-8") as fh:
        referenced.update(ASSET.findall(fh.read()))
for name in os.listdir(os.path.join(ROOT, "assets", "img")):
    if name not in referenced and name != "mark-1.svg":
        print("note: asset not referenced ->", name)

print("html pages: %d" % len(html_files))
print("approx words: %d" % words)
if problems:
    print("\nPROBLEMS (%d):" % len(problems))
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("all internal links resolve; no CJK outside zh/")

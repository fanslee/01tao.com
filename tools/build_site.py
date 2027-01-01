#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01tao.com static site generator.

Run:  python tools/build_site.py
Out:  index.html, channel pages, article pages, policy pages, sitemap.xml, robots.txt,
      assets/data/articles.json

Everything is plain HTML written to disk. No framework, no build dependencies.
"""

import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "content"))

import meta          # noqa: E402
import viz           # noqa: E402
import c0_ground     # noqa: E402
import c1_self       # noqa: E402
import c2_pair       # noqa: E402
import c3_third      # noqa: E402
import c4_world      # noqa: E402
import pages         # noqa: E402
import extra_movement    # noqa: E402
import extra_health      # noqa: E402
import extra_men         # noqa: E402
import extra_positions   # noqa: E402

# Extra guides are merged into the book they belong to, at a fixed reading position,
# so the channel lists, the index pages and the sitemap all stay in one order.
c1_self.CHANNEL["articles"].insert(0, extra_health.ARTICLE)
c1_self.CHANNEL["articles"].insert(4, extra_movement.ARTICLE)
c1_self.CHANNEL["articles"].insert(1, extra_men.ARTICLE)
c2_pair.CHANNEL["articles"].insert(3, extra_positions.ARTICLE)

SITE = meta.SITE
BASE = SITE["base"]
CHANNELS = [m.CHANNEL for m in (c0_ground, c1_self, c2_pair, c3_third, c4_world)]
ADS = SITE.get("ads", True)

BY_KEY = {c["key"]: c for c in CHANNELS}
ALL_ARTICLES = []
for ch in CHANNELS:
    for a in ch["articles"]:
        a["channel"] = ch["key"]
        ALL_ARTICLES.append(a)
BY_SLUG = {a["slug"]: a for a in ALL_ARTICLES}

# The three practical guides, surfaced on the homepage. Bullets are the four concrete things
# each guide actually delivers, so a reader can tell from the band whether it is what they want.
PRACTICE = [
    ("01", "positions", [
        "A pillow under the hips shifts the angle ten to fifteen degrees, off the cervix and onto "
        "the front wall.",
        "Coital alignment: shift up until the base presses the clitoris, then rock instead of "
        "thrust.",
        "Nine setups in one table: geometry, who each one favours, what to watch for.",
        "What to change when deep penetration hurts, or when hips and back will not cooperate.",
    ]),
    ("02", "movement", [
        "The ten-minute sequence: cat-cow, bridge 3 x 30s, happy baby, butterfly with a 4-in / "
        "6-out breath.",
        "Six Pilates moves that transfer: pelvic tilt, bridge with march, clamshell, dead bug, "
        "side-lying lift, breath.",
        "Pelvic floor in both directions: ten five-second holds, ten quick flicks, ten releases.",
        "Three lifts twice a week, cardio three times, and a twelve-week table.",
    ]),
    ("03", "foundation", [
        "Seven to nine hours of sleep with a fixed wake time: the largest lever, and free.",
        "Alcohol raises the expectation of sex and lowers the response; both halves matter.",
        "The Mediterranean pattern, plus the six nutrients worth testing rather than "
        "supplementing.",
        "A day plotted hour by hour: daylight, protein breakfast, caffeine cut-off, lights down.",
    ]),
]

def ad_unit(kind="display", label="Advertisement"):
    """One ad position.

    With a slot id configured this is a real AdSense unit; without one it degrades to a
    labelled placeholder, which keeps the rhythm of the page and never shows a blank frame.
    Positions are deliberately few: at most two per page, never above the first heading.
    """
    if not ADS:
        return ""
    slot = (SITE.get("ad_slots") or {}).get(kind, "")
    if slot:
        # Both units are responsive "auto" units, so every position uses the same
        # attributes. An in-article layout attribute would only work with a unit created
        # as In-article, and a mismatch renders nothing rather than a smaller ad.
        return (
            '<div class="ad-unit">\n'
            '  <p class="ad-label">%s</p>\n'
            '  <ins class="adsbygoogle" style="display:block" data-ad-client="%s" '
            'data-ad-slot="%s" data-ad-format="auto" data-full-width-responsive="true"></ins>\n'
            '  <script>(adsbygoogle=window.adsbygoogle||[]).push({});</script>\n'
            '</div>' % (label, SITE["adsense"], slot)
        )
    return '<div class="ad-slot"><span>%s</span></div>' % label


# --------------------------------------------------------------------------- utils
def esc(text):
    return html.escape(text, quote=True)


def article_url(a):
    return "/read/%s/" % a["slug"]


def write(rel_path, content):
    path = os.path.join(ROOT, rel_path.replace("/", os.sep))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)
    return path


def pretty_date(iso):
    months = ["January", "February", "March", "April", "May", "June", "July",
              "August", "September", "October", "November", "December"]
    y, m, d = iso.split("-")
    return "%s %d, %s" % (months[int(m) - 1], int(d), y)


# --------------------------------------------------------------------------- chrome
def head(title, description, path, schema="", body_class="", with_ads=True):
    canonical = BASE + path
    ad_loader = ""
    if ADS and with_ads:
        ad_loader = ('<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
                     '?client=%s" crossorigin="anonymous"></script>\n' % SITE["adsense"])
    return (
        '<!doctype html>\n<html lang="en">\n<head>\n'
        '%s'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        '<title>%s</title>\n'
        '<meta name="description" content="%s">\n'
        '<link rel="canonical" href="%s">\n'
        '<meta name="theme-color" content="#fdf9f5">\n'
        '<meta name="rating" content="adult">\n'
        '<meta name="rating" content="RTA-5042-1996-1400-1577-RTA">\n'
        '<meta name="content-rating" content="Adults only, 18+">\n'
        '<link rel="icon" href="/assets/img/mark-1.svg" type="image/svg+xml">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:site_name" content="01tao">\n'
        '<meta property="og:locale" content="en_US">\n'
        '<meta property="og:title" content="%s">\n'
        '<meta property="og:description" content="%s">\n'
        '<meta property="og:url" content="%s">\n'
        '<meta property="og:image" content="%s/assets/img/og.png">\n'
        '<meta property="og:image:width" content="1200">\n'
        '<meta property="og:image:height" content="630">\n'
        '<meta property="og:image:alt" content="01tao — a way of learning the body that starts at zero">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<meta name="twitter:image" content="%s/assets/img/og.png">\n'
        '<script>try{if(window.localStorage.getItem("01tao.age")==="1")'
        '{document.documentElement.className+=" age-ok"}else{'
        'document.documentElement.className+=" age-locked"}}catch(e){'
        'document.documentElement.className+=" age-locked"}</script>\n'
        '<link rel="stylesheet" href="/assets/css/site.css">\n'
        '%s'
        '</head>\n<body class="%s">\n'
        % (ad_loader, esc(title), esc(description), canonical, esc(title),
           esc(description), canonical, BASE, BASE, schema, body_class)
    )


def header(active=""):
    items = []
    for ch in CHANNELS:
        cls = ' class="is-active"' if ch["key"] == active else ""
        items.append('<a href="/%s/"%s><span class="n">%s</span>%s</a>'
                     % (ch["key"], cls, esc(ch["num"]), esc(ch["name"])))
    return (
        '<a class="skip" href="#main">Skip to content</a>\n'
        '<header class="site-head">\n'
        '  <div class="bar">\n'
        '    <a class="brand" href="/"><svg viewBox="0 0 32 32" aria-hidden="true" class="seal">'
        '<rect x="1" y="1" width="30" height="30" rx="2" fill="#a8342a"/>'
        '<text x="16" y="22" text-anchor="middle" font-size="15" fill="#f7f3ea" '
        'font-family="Georgia,serif" font-weight="700">01</text></svg>'
        '<span class="word">01tao</span></a>\n'
        '    <nav class="channels">%s</nav>\n'
        '  </div>\n'
        '</header>\n' % "".join(items)
    )


def footer():
    links = "".join('<a href="/%s/">%s %s</a>' % (c["key"], esc(c["num"]), esc(c["name"]))
                    for c in CHANNELS)
    return (
        '<footer class="site-foot">\n'
        '  <div class="bar">\n'
        '    <div class="col">\n'
        '      <p class="verse">Zero is the way.<br>One is the whole self.<br>'
        'Two is the meeting.<br>Three is what two make.<br>Ten thousand things is the world.</p>\n'
        '    </div>\n'
        '    <div class="col">\n'
        '      <p class="foot-label">The library</p>\n'
        '      <p class="foot-links">%s</p>\n'
        '      <p class="foot-label">About</p>\n'
        '      <p class="foot-links"><a href="/philosophy/">Philosophy</a>'
        '<a href="/about/">About</a><a href="/editorial/">How we write</a>'
        '<a href="/contact/">Contact</a></p>\n'
        '    </div>\n'
        '    <div class="col">\n'
        '      <p class="foot-label">Fine print</p>\n'
        '      <p class="foot-links"><a href="/adults-only/">Adults only</a>'
        '<a href="/privacy/">Privacy</a><a href="/terms/">Terms</a>'
        '<a href="/medical-disclaimer/">Medical disclaimer</a></p>\n'
        '      <p class="foot-note">Adults only: 18+, or the age of majority where you live. '
        'Not a substitute for care from a licensed clinician.</p>\n'
        '    </div>\n'
        '  </div>\n'
        '  <div class="bar bar-bottom"><p>&copy; 2027 01tao. Written independently.</p>'
        '<p>01tao.com</p></div>\n'
        '</footer>\n' % links
    )


def age_notice():
    """Slim bar on every page: the site announces what it is before anything else."""
    return ('<div class="age-strip"><strong>Adults only &middot; 18+</strong>'
            '<span>This site discusses sex and sexual health. Minors must not use it.</span>'
            '<a href="/adults-only/">Age policy</a></div>\n')


def age_gate():
    """Full page gate shown until the visitor confirms they are an adult."""
    return (
        '<div class="agegate" id="agegate" role="dialog" aria-modal="true" '
        'aria-labelledby="agegate-title">\n'
        '  <div class="agegate-inner">\n'
        '    <img class="agegate-mark" src="/assets/img/mark-1.svg" alt="" width="36" height="36">\n'
        '    <p class="kicker">Adults only &middot; 18+</p>\n'
        '    <p class="agegate-title" id="agegate-title">This library is about sex, '
        'and it is written for adults.</p>\n'
        '    <p class="agegate-body">01tao covers anatomy, contraception, STI testing, consent, '
        'pain, and pleasure without euphemism. It is for readers who are 18 or older, or the age '
        'of majority where they live if that is higher.</p>\n'
        '    <p class="agegate-body agegate-strong">If you are under 18, leave this site now.</p>\n'
        '    <div class="agegate-actions">\n'
        '      <button class="btn" id="agegate-enter" type="button">I am 18 or older &mdash; enter</button>\n'
        '      <a class="btn-quiet" href="https://www.google.com/" rel="nofollow noopener">Leave</a>\n'
        '    </div>\n'
        '    <p class="agegate-fine">Your answer is stored in this browser only. '
        'There is no account and no server record. '
        '<a href="/adults-only/">Read the age policy</a>.</p>\n'
        '    <noscript><p class="agegate-fine">This gate needs JavaScript. '
        'If it is switched off, close the tab.</p></noscript>\n'
        '  </div>\n'
        '</div>\n'
    )


def shell(title, description, path, body, active="", schema="", body_class="", before_footer=""):
    # the AdSense loader only goes on pages that actually carry a unit, so index,
    # legal and error pages never load it and never pick up stray auto ads
    with_ads = ('class="ad-slot"' in body) or ('class="adsbygoogle"' in body)
    return (head(title, description, path, schema, body_class, with_ads)
            + age_notice()
            + age_gate()
            + header(active)
            + '<main id="main">\n' + body + '</main>\n'
            + before_footer + footer()
            + '<script src="/assets/js/site.js" defer></script>\n</body>\n</html>\n')


# --------------------------------------------------------------------------- blocks
def seq_marks():
    rows = []
    for ch in CHANNELS:
        rows.append(
            '<a class="mark" href="/%s/">'
            '<img src="/assets/img/mark-%s.svg" alt="" width="64" height="64" loading="lazy">'
            '<span class="mark-n">%s</span><span class="mark-l">%s</span></a>'
            % (ch["key"], ch["idx"], esc(ch["num"]), esc(ch["name"])))
    return '<div class="sequence">%s</div>' % "".join(rows)


def key_points(items, label="Key points"):
    if not items:
        return ""
    lis = "".join("<li>%s</li>" % esc(i) for i in items)
    return ('<aside class="panel panel-key"><p class="panel-label">%s</p><ul>%s</ul></aside>'
            % (esc(label), lis))


def clinical(items):
    if not items:
        return ""
    lis = "".join("<li>%s</li>" % esc(i) for i in items)
    return ('<aside class="panel panel-care"><p class="panel-label">See a clinician if</p>'
            '<ul>%s</ul><p class="panel-note">This is a general guide, not a diagnosis. '
            'Local clinics, school health services, and teleheath options vary by country.</p></aside>'
            % lis)


def render_blocks(blocks):
    out = []
    for b in blocks:
        if isinstance(b, str):
            out.append("<p>%s</p>" % esc(b))
        elif isinstance(b, dict) and "list" in b:
            out.append("<ul class=\"body-list\">%s</ul>"
                       % "".join("<li>%s</li>" % esc(i) for i in b["list"]))
        elif isinstance(b, dict) and "table" in b:
            t = b["table"]
            head_row = "".join("<th>%s</th>" % esc(h) for h in t["head"])
            body_rows = "".join(
                "<tr>%s</tr>" % "".join("<td>%s</td>" % esc(c) for c in r) for r in t["rows"])
            out.append('<div class="table-wrap"><table><thead><tr>%s</tr></thead>'
                       '<tbody>%s</tbody></table></div>'
                       % (head_row, body_rows))
        elif isinstance(b, dict) and "svg" in b:
            # Hand-built inline figure. The markup is authored in tools/content/viz.py, never
            # user data, so it is inserted as-is; only the caption is escaped.
            out.append('<figure class="figure">%s<figcaption>%s</figcaption></figure>'
                       % (b["svg"], esc(b.get("caption", ""))))
        elif isinstance(b, dict) and "quote" in b:
            out.append('<blockquote>%s</blockquote>' % esc(b["quote"]))
        elif isinstance(b, dict) and b.get("note") == "EMAIL_IMAGE":
            out.append('<p class="email-holder">'
                       '<img src="/assets/img/contact-email.png" alt="Email address" '
                       'width="300" height="56" decoding="async"></p>')
        elif isinstance(b, dict) and "note" in b:
            out.append('<p class="inline-note">%s</p>' % esc(b["note"]))
    return "\n".join(out)


def render_section(s):
    parts = ['<h2 id="%s">%s</h2>' % (esc(s.get("anchor", "")), esc(s["h2"]))]
    if s.get("paras") or s.get("blocks"):
        parts.append(render_blocks(list(s.get("paras", [])) + list(s.get("blocks", []))))
    return "\n".join(parts)


def faq_block(faq):
    if not faq:
        return ""
    items = []
    for q in faq:
        items.append('<div class="faq-item"><h3>%s</h3><p>%s</p></div>' % (esc(q["q"]), esc(q["a"])))
    return '<section class="faq"><h2>Questions people actually ask</h2>%s</section>' % "".join(items)


# --------------------------------------------------------------------------- pages
def article_page(a):
    ch = BY_KEY[a["channel"]]
    schema = '<script type="application/ld+json">\n%s\n</script>' % json.dumps({
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": a["title"],
        "description": a["summary"],
        "datePublished": a["date"],
        "dateModified": a["date"],
        "author": {"@type": "Organization", "name": "01tao"},
        "publisher": {"@type": "Organization", "name": "01tao"},
        "mainEntityOfPage": BASE + article_url(a),
        "articleSection": ch["name"],
        "isAccessibleForFree": True,
    }, separators=(",", ":"))

    body = []
    body.append('<article class="post">')
    body.append(
        '<header class="post-head">\n'
        '  <p class="kicker"><a href="/%s/"><span class="n">%s</span> &middot; %s</a></p>\n'
        '  <h1>%s</h1>\n'
        '  <p class="dek">%s</p>\n'
        '  <p class="post-meta">%d min read &middot; Reviewed %s</p>\n'
        '</header>' % (ch["key"], esc(ch["num"]), esc(ch["name"]), esc(a["title"]),
                       esc(a["dek"]), a["minutes"], pretty_date(a["date"])))

    body.append('<div class="post-body">')
    body.append(key_points(a.get("key_points")))
    if a.get("lead"):
        body.append('<p class="lead">%s</p>' % esc(a["lead"]))
    sections = a["sections"]
    for i, s in enumerate(sections):
        body.append(render_section(s))
        # one in-article unit, after the second section: below the fold, never in the
        # middle of a sentence or a list
        if i == 1:
            body.append(ad_unit("in_article"))
    body.append(clinical(a.get("clinical")))
    body.append(faq_block(a.get("faq")))
    # second unit, at the end of the reading column: a natural stopping point
    body.append(ad_unit("display"))

    # related
    related = [BY_SLUG[s] for s in a.get("related", []) if s in BY_SLUG]
    if related:
        items = "".join(
            '<li><a href="%s"><span class="rel-ch">%s</span>%s</a></li>'
            % (article_url(r), esc(BY_KEY[r["channel"]]["num"]), esc(r["title"]))
            for r in related)
        body.append('<aside class="related"><p class="panel-label">Keep reading</p>'
                    '<ul>%s</ul></aside>' % items)
    body.append('</div>')

    # prev / next within channel
    arts = ch["articles"]
    idx = [x["slug"] for x in arts].index(a["slug"])
    nav = []
    if idx > 0:
        p = arts[idx - 1]
        nav.append('<a class="prev" href="%s"><span>Previous</span>%s</a>'
                   % (article_url(p), esc(p["title"])))
    if idx < len(arts) - 1:
        n = arts[idx + 1]
        nav.append('<a class="next" href="%s"><span>Next</span>%s</a>'
                   % (article_url(n), esc(n["title"])))
    if nav:
        body.append('<nav class="post-nav">%s</nav>' % "".join(nav))
    body.append('</article>')

    return shell(a["title"] + " | 01tao", a["summary"], article_url(a),
                 "\n".join(body), active=ch["key"], schema=schema, body_class="is-article")


def channel_page(ch):
    body = []
    body.append('<header class="channel-head">')
    body.append('<div class="channel-mark"><img src="/assets/img/mark-%s.svg" alt="" width="44" '
                'height="44"></div>' % ch["idx"])
    body.append('<p class="kicker">%s</p><h1>%s</h1><p class="dek">%s</p>'
                % (esc(ch["label"]), esc(ch["name"]), esc(ch["dek"])))
    body.append('</header>')
    body.append('<div class="channel-intro">%s</div>'
                % "".join("<p>%s</p>" % esc(p) for p in ch["intro"]))
    body.append('<p class="index-label">%d guides in this book</p>' % len(ch["articles"]))
    body.append('<ol class="article-index">')
    for i, a in enumerate(ch["articles"], 1):
        body.append(
            '<li><a href="%s"><span class="idx">%02d</span><span class="txt"><strong>%s</strong>'
            '<em>%s</em></span><span class="time">%d min</span></a></li>'
            % (article_url(a), i, esc(a["title"]), esc(a["dek"]), a["minutes"]))
    body.append('</ol>')
    body.append(ad_unit("display"))

    others = [c for c in CHANNELS if c["key"] != ch["key"]]
    body.append('<nav class="cross">%s</nav>'
                % "".join('<a href="/%s/"><span>%s</span>%s</a>' % (o["key"], esc(o["num"]), esc(o["name"]))
                          for o in others))
    return shell("%s — 01tao" % ch["name"], ch["dek"], "/%s/" % ch["key"],
                 "\n".join(body), active=ch["key"], body_class="is-channel")


def home_page():
    body = []
    body.append('<section class="hero">')
    body.append('<p class="kicker">Sex education from first principles</p>')
    body.append('<h1>A way of learning the body that starts at zero.</h1>')
    body.append('<p class="hero-dek">01tao takes its structure from the oldest sequence in Chinese thought: '
                'the Way gives rise to one, one gives rise to two, two gives rise to three, '
                'and three gives rise to the ten thousand things. Applied to sex and health, '
                'that sequence becomes a map: nothing is assumed, you start with your own body, '
                'then you meet someone, then you care for what the two of you create.</p>')
    body.append(seq_marks())
    body.append('<p class="hero-foot"><a class="btn" href="/ground/">Start at zero</a>'
                '<a class="btn-quiet" href="/philosophy/">Why the structure works</a></p>')
    body.append('</section>')

    body.append('<section class="statement">')
    body.append('<div class="statement-inner">')
    body.append('<p class="kicker">The position</p>')
    body.append('<h2>Written for two bodies, not one.</h2>')
    body.append('<p class="statement-lede">Most sexual health writing is a list of things to avoid, '
                'or a manual for one body&rsquo;s performance. This library starts from what each body '
                'is actually built to feel: a woman&rsquo;s orgasm as an expected result rather than a '
                'courtesy, a man&rsquo;s pleasure as something other than a scoreboard, and the two of '
                'them as equal parties rather than a giver and a receiver.</p>')
    body.append('<div class="statement-cols">')
    for head, text in meta.STATEMENT:
        body.append('<div><h3>%s</h3><p>%s</p></div>' % (esc(head), esc(text)))
    body.append('</div>')
    body.append('<p class="statement-quote">Ask for what you want. Name what you like. '
                'Expect to finish.</p>')
    body.append('</div></section>')

    # The practical trio: positions, movement, daily foundation. These are the three guides
    # people look for first, so they get their own band above the book list rather than
    # sitting three clicks deep inside a book.
    body.append('<section class="block block-practice"><div class="block-head">'
                '<p class="kicker">Practice</p><h2>Three guides you can use this week.</h2>'
                '<p class="block-dek">Positions, movement, and the daily foundation: the practical '
                'half of the library, with the numbers attached.</p></div>'
                '<div class="practice-grid">')
    for n, slug, items in PRACTICE:
        a = BY_SLUG[slug]
        lis = "".join("<li>%s</li>" % esc(i) for i in items)
        body.append(
            '<a class="practice" href="%s">\n'
            '  <span class="practice-n">%s</span>\n'
            '  <h3>%s</h3>\n'
            '  <p class="practice-dek">%s</p>\n'
            '  <ul>%s</ul>\n'
            '  <span class="practice-more">%d min read &rarr;</span>\n'
            '</a>' % (article_url(a), esc(n), esc(a["title"]), esc(a["dek"]), lis, a["minutes"]))
    body.append('</div></section>')

    body.append('<section class="block"><div class="block-head"><p class="kicker">The five books</p>'
                '<h2>The library, in order</h2></div>')
    for ch in CHANNELS:
        first = ch["articles"][0]
        body.append(
            '<a class="book" href="/%s/">\n'
            '  <div class="book-num">%s</div>\n'
            '  <div class="book-body">\n'
            '    <h3>%s</h3>\n'
            '    <p>%s</p>\n'
            '    <p class="book-links">%d guides &middot; begins with &ldquo;%s&rdquo;</p>\n'
            '  </div>\n'
            '</a>' % (ch["key"], esc(ch["num"]), esc(ch["name"]), esc(ch["dek"]),
                      len(ch["articles"]), esc(first["title"])))
    body.append('</section>')
    body.append('<div class="block-ad">%s</div>' % ad_unit("display"))

    body.append('<section class="block block-ethic"><div class="block-head"><p class="kicker">The five rules</p>'
                '<h2>What the sequence asks of you</h2></div><ol class="ethic">')
    for i, e in enumerate(meta.ETHIC, 1):
        body.append('<li><span class="ethic-n">%02d</span><strong>%s</strong><p>%s</p></li>'
                    % (i, esc(e["rule"]), esc(e["text"])))
    body.append('</ol></section>')

    body.append('<section class="block"><div class="block-head"><p class="kicker">Start here</p>'
                '<h2>One guide from each book</h2></div><div class="start-grid">')
    for ch in CHANNELS:
        a = ch["articles"][0]
        body.append('<a class="start" href="%s"><span class="start-n">%s</span>'
                    '<strong>%s</strong><em>%s</em></a>'
                    % (article_url(a), esc(ch["num"]), esc(a["title"]), esc(a["dek"])))
    body.append('</div>')
    body.append('<p class="all-link"><a href="/topics/">See all %d guides &rarr;</a></p></section>'
                % len(ALL_ARTICLES))

    return shell(
        "01tao — sex education and sexual health, from zero to ten thousand",
        "A plain-language sexual health library built on one idea: nothing is assumed (zero), "
        "you start with your own body (one), then meet someone (two), then care for what you make (three).",
        "/", "\n".join(body), body_class="is-home")


def topics_page():
    body = ['<header class="page-head page-head-wide"><p class="kicker">Index</p><h1>All guides</h1>'
            '<p class="dek">%d guides across five books. Filter by typing a word.</p></header>'
            % len(ALL_ARTICLES)]
    body.append('<p class="filter"><label for="q">Filter</label>'
                '<input id="q" type="search" placeholder="consent, cycle, condoms, menopause&hellip;" '
                'autocomplete="off"></p>')
    body.append('<div id="all-index">')
    for ch in CHANNELS:
        body.append('<section class="index-group" data-group="%s"><h2><a href="/%s/">'
                    '<span class="n">%s</span>%s</a></h2><ol class="article-index">'
                    % (ch["key"], ch["key"], esc(ch["num"]), esc(ch["name"])))
        for i, a in enumerate(ch["articles"], 1):
            body.append('<li data-k="%s"><a href="%s"><span class="idx">%02d</span>'
                        '<span class="txt"><strong>%s</strong><em>%s</em></span>'
                        '<span class="time">%d min</span></a></li>'
                        % (esc((a["title"] + " " + a["dek"] + " " + a["summary"]).lower()),
                           article_url(a), i, esc(a["title"]), esc(a["dek"]), a["minutes"]))
        body.append('</ol></section>')
    body.append('</div><p class="empty" id="empty" hidden>Nothing matches that word. '
                'Try a broader term.</p>')
    return shell("All guides — 01tao", "Every 01tao guide, grouped by book: ground, self, pair, third, world.",
                 "/topics/", "\n".join(body))


def simple_page(p):
    body = ['<article class="page">',
            '<header class="page-head"><p class="kicker">%s</p><h1>%s</h1>' % (esc(p["kicker"]), esc(p["title"]))]
    if p.get("dek"):
        body.append('<p class="dek">%s</p>' % esc(p["dek"]))
    if p.get("updated"):
        body.append('<p class="post-meta">Reviewed %s</p>' % pretty_date(p["updated"]))
    body.append('</header><div class="post-body">')
    for s in p["sections"]:
        body.append(render_section(s))
    body.append('</div></article>')
    return shell(p["title"] + " — 01tao", p["summary"], p["path"], "\n".join(body))


def not_found():
    body = ('<section class="page-head page-head-wide center"><p class="kicker">404</p>'
            '<h1>This page is not here.</h1>'
            '<p class="dek">Nothing at this address. The library is still at zero.</p>'
            '<p class="hero-foot"><a class="btn" href="/">Home</a>'
            '<a class="btn-quiet" href="/topics/">All guides</a></p></section>')
    return shell("Page not found — 01tao", "Page not found.", "/404.html", body)


# --------------------------------------------------------------------------- output
def build():
    write("index.html", home_page())
    write("topics/index.html", topics_page())
    write("404.html", not_found())

    for ch in CHANNELS:
        write("%s/index.html" % ch["key"], channel_page(ch))
        for a in ch["articles"]:
            write("read/%s/index.html" % a["slug"], article_page(a))

    for p in pages.PAGES:
        write("%s/index.html" % p["path"].strip("/"), simple_page(p))

    # data file for the filter and for anyone who wants the index as JSON
    payload = [{
        "title": a["title"], "slug": a["slug"], "url": article_url(a),
        "book": BY_KEY[a["channel"]]["name"], "number": BY_KEY[a["channel"]]["num"],
        "dek": a["dek"], "summary": a["summary"], "date": a["date"],
    } for a in ALL_ARTICLES]
    write("assets/data/articles.json", json.dumps(payload, indent=1, ensure_ascii=False))

    # sitemap
    urls = [("/", "2027-01-01"), ("/topics/", "2027-01-01")]
    for ch in CHANNELS:
        urls.append(("/%s/" % ch["key"], "2027-01-01"))
    for a in ALL_ARTICLES:
        urls.append((article_url(a), a["date"]))
    for p in pages.PAGES:
        urls.append((p["path"], p.get("updated", "2027-01-01")))
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, lastmod in urls:
        xml.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>" % (BASE, path, lastmod))
    xml.append("</urlset>")
    write("sitemap.xml", "\n".join(xml) + "\n")

    write("robots.txt",
          "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)
    write(".nojekyll", "")

    print("Built %d articles across %d books, plus %d standalone pages."
          % (len(ALL_ARTICLES), len(CHANNELS), len(pages.PAGES)))


if __name__ == "__main__":
    build()

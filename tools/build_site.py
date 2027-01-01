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
import seo           # noqa: E402
import pillar        # noqa: E402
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
import zh_site          # noqa: E402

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

# Which English pages have a Cantonese edition, and where it lives. Only these declare an
# hreflang pair and only these auto-switch; everything else stays English-only and honest.
ZH_PAGES = {
    "/": "/zh/",
    "/how-to-orgasm/": "/zh/how-to-orgasm/",
    "/read/positions/": "/zh/read/positions/",
    "/read/movement/": "/zh/read/movement/",
    "/read/foundation/": "/zh/read/foundation/",
    "/topics/": "/zh/topics/",
    "/adults-only/": "/zh/adults-only/",
}

# Book each translated guide belongs to, so its Cantonese page keeps the same breadcrumb.
ZH_CHANNEL = {"positions": "pair", "movement": "self", "foundation": "self"}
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

# Chrome strings for the Cantonese edition. English stays inline as the default, so a missing
# key can never blank out a page: it falls back to the English sentence, which is honest but
# would show up immediately in review.
ZH = {
    "skip": "跳到正文",
    "strip_strong": "成人專用 &middot; 18+",
    "strip_text": "本站討論性同性健康，未成年人不得使用。",
    "strip_link": "年齡政策",
    "gate_kicker": "成人專用 &middot; 18+",
    "gate_title": "呢個圖書館講性，係寫俾成年人睇嘅。",
    "gate_body": "01tao 講解剖、避孕、性病檢測、同意、痛楚同快感，唔兜圈。只適合 18 歲或以上，"
                 "或者你所在地區法定成年年齡（以較高者為準）嘅讀者。",
    "gate_strong": "如果你未夠 18 歲，請即刻離開。",
    "gate_enter": "我夠 18 歲 &mdash; 入去",
    "gate_leave": "離開",
    "gate_fine_pre": "你嘅選擇只存喺呢個瀏覽器，冇帳戶、冇伺服器紀錄。",
    "gate_fine_link": "睇年齡政策",
    "gate_noscript": "呢道閘需要 JavaScript。如果關咗，請直接閂咗個分頁。",
    "lang_label": "語言",
    "no_zh": "（未有廣東話譯本）",
}

BOOK_ZH = {
    "ground": ("零", "地基"),
    "self": ("一", "自己"),
    "pair": ("二", "兩個人"),
    "third": ("三", "第三者"),
    "world": ("萬物", "萬物"),
}

MIN = {"en": "min read", "zh": "分鐘"}
REVIEWED = {"en": "Reviewed", "zh": "覆核日期"}
KEY_POINTS = {"en": "Key points", "zh": "重點"}
CLINICIAN = {"en": "See a clinician if", "zh": "有呢啲情況要睇醫生"}
CLINIC_NOTE = {
    "en": "This is a general guide, not a diagnosis. Local clinics, school health services, "
          "and teleheath options vary by country.",
    "zh": "呢篇係一般指引，唔係診斷。各地嘅診所、學校醫療服務同遙距診症安排都唔同。",
}
FAQ_TITLE = {"en": "Questions people actually ask", "zh": "真係有人問嘅問題"}
KEEP = {"en": "Keep reading", "zh": "繼續睇"}
PREV = {"en": "Previous", "zh": "上一篇"}
NEXT = {"en": "Next", "zh": "下一篇"}
AD_LABEL = {"en": "Advertisement", "zh": "廣告"}
SHORT_ANSWER = {"en": "Short answer", "zh": "短答"}


def ad_unit(kind="display", label=None, lang="en"):
    """One ad position.

    With a slot id configured this is a real AdSense unit; without one it degrades to a
    labelled placeholder, which keeps the rhythm of the page and never shows a blank frame.
    Positions are deliberately few: at most two per page, never above the first heading.
    """
    if not ADS:
        return ""
    label = label or AD_LABEL.get(lang, "Advertisement")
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


# --------------------------------------------------------------------------- schema
ORG_ID = BASE + "/#org"
SITE_ID = BASE + "/#site"

ORG_LD = {
    "@type": "Organization",
    "@id": ORG_ID,
    "name": "01tao",
    "url": BASE + "/",
    "logo": {"@type": "ImageObject", "url": BASE + "/assets/img/og.png",
             "width": 1200, "height": 630},
    "description": "An independent sexual health library: anatomy, pleasure, consent, "
                   "contraception and care, written in plain American English for adults.",
    "foundingDate": "2027",
}

SITE_LD = {
    "@type": "WebSite",
    "@id": SITE_ID,
    "url": BASE + "/",
    "name": "01tao",
    "alternateName": "01tao sexual health library",
    "inLanguage": "en-US",
    "publisher": {"@id": ORG_ID},
    "description": "Sex education from first principles: zero, one, two, three, ten thousand. "
                   "43 guides, all free, all plain language, all for adults.",
}


def ld(obj):
    """One JSON-LD block. Compact separators keep the payload small."""
    return ('<script type="application/ld+json">\n%s\n</script>\n'
            % json.dumps(obj, separators=(",", ":"), ensure_ascii=False))


def graph(*nodes):
    return ld({"@context": "https://schema.org", "@graph": [n for n in nodes if n]})


def crumb_ld(trail):
    """trail: [(name, path), ...] with the home page first."""
    items = []
    for i, (name, path) in enumerate(trail, 1):
        items.append({"@type": "ListItem", "position": i, "name": name,
                      "item": BASE + path})
    return {"@type": "BreadcrumbList", "@id": BASE + trail[-1][1] + "#crumbs",
            "itemListElement": items}


def item_list(articles, list_id):
    return {"@type": "ItemList", "@id": list_id, "numberOfItems": len(articles),
            "itemListOrder": "https://schema.org/ItemListOrderAscending",
            "itemListElement": [
                {"@type": "ListItem", "position": i, "url": BASE + article_url(a),
                 "name": a["title"]} for i, a in enumerate(articles, 1)]}


def faq_ld(faq, page_url):
    if not faq:
        return None
    return {"@type": "FAQPage", "@id": page_url + "#faq",
            "mainEntity": [{"@type": "Question", "name": q["q"],
                            "acceptedAnswer": {"@type": "Answer", "text": q["a"]}}
                           for q in faq]}


def howto_ld(p):
    steps = [{"@type": "HowToStep", "position": i, "name": name, "text": text}
             for i, (name, text) in enumerate(p["steps"], 1)]
    return {"@type": "HowTo", "@id": BASE + p["path"] + "#howto",
            "name": "How to orgasm: an eight-step sequence",
            "description": "Remove the blockers, allow ten minutes of arousal, choose an angle "
                           "that keeps the clitoris in contact, and let the person being "
                           "stimulated set the pace.",
            "totalTime": "PT20M", "step": steps}


# --------------------------------------------------------------------------- chrome
def head(title, description, path, schema="", body_class="", with_ads=True,
         keywords="", og_type="website", robots=None, published=None,
         lang="en", zh_path=None):
    canonical = BASE + path
    if robots is None:
        # max-snippet and max-image-preview are asked for on purpose: the site wants full
        # snippets in search and full cards in AI answers, which is what GEO needs.
        robots = "index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1"
    ad_loader = ""
    if ADS and with_ads:
        ad_loader = ('<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
                     '?client=%s" crossorigin="anonymous"></script>\n' % SITE["adsense"])
    meta = [
        '<!doctype html>',
        '<html lang="%s">' % ("zh-Hant-HK" if lang == "zh" else "en"),
        '<head>',
        ad_loader.rstrip("\n"),
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width,initial-scale=1">',
        '<title>%s</title>' % esc(title),
        '<meta name="description" content="%s">' % esc(description),
    ]
    if keywords:
        meta.append('<meta name="keywords" content="%s">' % esc(keywords))
    meta.append('<link rel="canonical" href="%s">' % canonical)
    # hreflang pairs are claimed only when the translation exists. A page with no Cantonese
    # edition therefore carries no zh-Hant alternate and no auto-switch meta.
    if zh_path:
        en_page = BASE + (path if lang == "en" else (path[3:] or "/"))
        meta += [
            '<link rel="alternate" hreflang="en" href="%s">' % en_page,
            '<link rel="alternate" hreflang="zh-Hant" href="%s%s">' % (BASE, zh_path),
            '<link rel="alternate" hreflang="x-default" href="%s">' % en_page,
            '<meta name="zh-counterpart" content="%s">' % zh_path,
        ]
    meta += [
        '<meta name="robots" content="%s">' % robots,
        '<meta name="theme-color" content="#fdf9f5">',
        '<meta name="rating" content="adult">',
        '<meta name="rating" content="RTA-5042-1996-1400-1577-RTA">',
        '<meta name="content-rating" content="Adults only, 18+">',
        '<link rel="icon" href="/assets/img/mark-1.svg" type="image/svg+xml">',
        '<meta property="og:type" content="%s">' % og_type,
        '<meta property="og:site_name" content="01tao">',
        '<meta property="og:locale" content="en_US">',
        '<meta property="og:title" content="%s">' % esc(title),
        '<meta property="og:description" content="%s">' % esc(description),
        '<meta property="og:url" content="%s">' % canonical,
        '<meta property="og:image" content="%s/assets/img/og.png">' % BASE,
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:alt" content="01tao — a way of learning the body that starts at zero">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:title" content="%s">' % esc(title),
        '<meta name="twitter:description" content="%s">' % esc(description),
        '<meta name="twitter:image" content="%s/assets/img/og.png">' % BASE,
    ]
    if published:
        meta += [
            '<meta property="article:published_time" content="%s">' % published,
            '<meta property="article:modified_time" content="%s">' % published,
        ]
    meta += [
        '<script>try{if(window.localStorage.getItem("01tao.age")==="1")'
        '{document.documentElement.className+=" age-ok"}else{'
        'document.documentElement.className+=" age-locked"}}catch(e){'
        'document.documentElement.className+=" age-locked"}</script>',
    ]
    # Language routing: a Traditional-Chinese browser lands on the Cantonese edition before the
    # first paint. Skipped once the visitor has picked a language with the switcher.
    if lang == "en" and zh_path:
        meta.append(
            '<script>try{if(!window.localStorage.getItem("01tao.lang")){'
            'var m=document.querySelector(\'meta[name="zh-counterpart"]\');'
            'var l=(navigator.languages||[navigator.language||""]).join(",");'
            'if(m&&/zh[-_]?(hant|hk|tw|mo)|yue/i.test(l)){location.replace(m.content)}}}catch(e){}</script>')
    meta += [
        '<link rel="stylesheet" href="/assets/css/site.css">',
        schema,
        '</head>',
        '<body class="%s">' % body_class,
    ]
    return "\n".join(m for m in meta if m) + "\n"


def header(active="", lang="en", zh_path=None, en_path=None):
    items = []
    for ch in CHANNELS:
        cls = ' class="is-active"' if ch["key"] == active else ""
        if lang == "zh":
            # the five books themselves are English-only, so the Cantonese header points at
            # them and says so, rather than inventing five pages that do not exist
            num, name = BOOK_ZH.get(ch["key"], (ch["num"], ch["name"]))
            items.append('<a href="/%s/"%s title="English edition"><span class="n">%s</span>%s</a>'
                         % (ch["key"], cls, esc(num), esc(name)))
        else:
            items.append('<a href="/%s/"%s><span class="n">%s</span>%s</a>'
                         % (ch["key"], cls, esc(ch["num"]), esc(ch["name"])))
    zh_href = zh_path or "/zh/"
    en_href = en_path or "/"
    switch = (
        '<p class="lang-switch" aria-label="%s">'
        '<a href="%s" hreflang="en" data-set-lang="en"%s>EN</a>'
        '<a href="%s" hreflang="zh-Hant" data-set-lang="zh"%s>廣東話</a></p>'
        % (esc(ZH["lang_label"] if lang == "zh" else "Language"),
           en_href, "" if lang == "zh" else ' class="is-current"',
           zh_href, ' class="is-current"' if lang == "zh" else ""))
    home = "/zh/" if lang == "zh" else "/"
    return (
        '<a class="skip" href="#main">%s</a>\n'
        '<header class="site-head">\n'
        '  <div class="bar">\n'
        '    <a class="brand" href="%s"><svg viewBox="0 0 32 32" aria-hidden="true" class="seal">'
        '<rect x="1" y="1" width="30" height="30" rx="2" fill="#a8342a"/>'
        '<text x="16" y="22" text-anchor="middle" font-size="15" fill="#f7f3ea" '
        'font-family="Georgia,serif" font-weight="700">01</text></svg>'
        '<span class="word">01tao</span></a>\n'
        '    <nav class="channels">%s</nav>\n'
        '    %s\n'
        '  </div>\n'
        '</header>\n' % (esc(ZH["skip"] if lang == "zh" else "Skip to content"), home,
                        "".join(items), switch)
    )


def footer(lang="en"):
    # The five books exist in English only, so the footer lists them at their real URLs in both
    # languages rather than pointing at Cantonese pages that do not exist.
    pre = ""
    links = "".join('<a href="%s/%s/">%s %s</a>' % (pre, c["key"], esc(c["num"]), esc(c["name"]))
                    for c in CHANNELS)
    if lang == "zh":
        return (
            '<footer class="site-foot">\n'
            '  <div class="bar">\n'
            '    <div class="col">\n'
            '      <p class="verse">零就係路。<br>一就係成個自己。<br>'
            '二就係相遇。<br>三就係二所生。<br>萬物就係世界。</p>\n'
            '    </div>\n'
            '    <div class="col">\n'
            '      <p class="foot-label">書庫</p>\n'
            '      <p class="foot-links"><a href="/zh/how-to-orgasm/">點樣達到高潮</a>%s</p>\n'
            '    </div>\n'
            '    <div class="col">\n'
            '      <p class="foot-label">關於</p>\n'
            '      <p class="foot-links"><a href="/philosophy/">理念（英文）</a>'
            '<a href="/about/">關於（英文）</a><a href="/editorial/">寫作方式（英文）</a>'
            '<a href="/contact/">聯絡（英文）</a></p>\n'
            '    </div>\n'
            '    <div class="col">\n'
            '      <p class="foot-label">細則</p>\n'
            '      <p class="foot-links"><a href="/zh/adults-only/">成人專用</a>'
            '<a href="/privacy/">私隱（英文）</a><a href="/terms/">條款（英文）</a>'
            '<a href="/medical-disclaimer/">醫療聲明（英文）</a></p>\n'
            '      <p class="foot-note">只限成人：18 歲以上，或你所在地區嘅法定成年年齡。'
            '唔可以代替註冊醫生嘅診治。</p>\n'
            '    </div>\n'
            '  </div>\n'
            '  <div class="bar bar-bottom"><p>&copy; 2027 01tao 獨立編寫。</p>'
            '<p>01tao.com</p></div>\n'
            '</footer>\n' % links
        )
    return (
        '<footer class="site-foot">\n'
        '  <div class="bar">\n'
        '    <div class="col">\n'
        '      <p class="verse">Zero is the way.<br>One is the whole self.<br>'
        'Two is the meeting.<br>Three is what two make.<br>Ten thousand things is the world.</p>\n'
        '    </div>\n'
        '    <div class="col">\n'
        '      <p class="foot-label">The library</p>\n'
        '      <p class="foot-links"><a href="/how-to-orgasm/">How to orgasm</a>%s</p>\n'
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


def age_notice(lang="en"):
    """Slim bar on every page: the site announces what it is before anything else."""
    if lang == "zh":
        return ('<div class="age-strip"><strong>成人專用 &middot; 18+</strong>'
                '<span>本站討論性同性健康，未成年人不得使用。</span>'
                '<a href="/zh/adults-only/">年齡政策</a></div>\n')
    return ('<div class="age-strip"><strong>Adults only &middot; 18+</strong>'
            '<span>This site discusses sex and sexual health. Minors must not use it.</span>'
            '<a href="/adults-only/">Age policy</a></div>\n')


def age_gate(lang="en"):
    """Full page gate shown until the visitor confirms they are an adult."""
    if lang == "zh":
        return (
            '<div class="agegate" id="agegate" role="dialog" aria-modal="true" '
            'aria-labelledby="agegate-title">\n'
            '  <div class="agegate-inner">\n'
            '    <img class="agegate-mark" src="/assets/img/mark-1.svg" alt="" width="36" height="36">\n'
            '    <p class="kicker">成人專用 &middot; 18+</p>\n'
            '    <p class="agegate-title" id="agegate-title">呢個書庫講性，係寫俾成年人睇嘅。</p>\n'
            '    <p class="agegate-body">01tao 講解剖、避孕、性病檢測、同意、痛楚同快感，唔兜圈。'
            '只適合 18 歲或以上，或者你所在地區法定成年年齡（以較高者為準）嘅讀者。</p>\n'
            '    <p class="agegate-body agegate-strong">如果你未夠 18 歲，請即刻離開。</p>\n'
            '    <div class="agegate-actions">\n'
            '      <button class="btn" id="agegate-enter" type="button">我夠 18 歲 &mdash; 入去</button>\n'
            '      <a class="btn-quiet" href="https://www.google.com/" rel="nofollow noopener">離開</a>\n'
            '    </div>\n'
            '    <p class="agegate-fine">你嘅選擇只存喺呢個瀏覽器，冇帳戶、冇伺服器紀錄。'
            '<a href="/zh/adults-only/">睇年齡政策</a>。</p>\n'
            '    <noscript><p class="agegate-fine">呢道閘需要 JavaScript。'
            '如果關咗，請直接閂咗個分頁。</p></noscript>\n'
            '  </div>\n'
            '</div>\n'
        )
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


def shell(title, description, path, body, active="", schema="", body_class="",
          before_footer="", head_kw=None, lang="en", zh_path=None):
    # the AdSense loader only goes on pages that actually carry a unit, so index,
    # legal and error pages never load it and never pick up stray auto ads
    with_ads = ('class="ad-slot"' in body) or ('class="adsbygoogle"' in body)
    kw = dict(head_kw or {})
    kw["lang"] = lang
    if zh_path:
        kw["zh_path"] = zh_path
    # On a Cantonese page the EN toggle points at the English counterpart of this same page,
    # not at the site root, so a reader never loses the guide they were reading.
    en_equiv = path if lang == "en" else ((zh_path[3:] or "/") if zh_path else None)
    return (head(title, description, path, schema, body_class, with_ads, **kw)
            + age_notice(lang)
            + age_gate(lang)
            + header(active, lang=lang, zh_path=zh_path, en_path=en_equiv)
            + '<main id="main">\n' + body + '</main>\n'
            + before_footer + footer(lang)
            + '<script src="/assets/js/site.js" defer></script>\n</body>\n</html>\n')


# --------------------------------------------------------------------------- blocks
def seq_marks(lang="en"):
    # The marks are the five books. Both languages link the English book pages, because those
    # are the only pages the books currently have; the label language follows the page.
    rows = []
    for ch in CHANNELS:
        num, name = BOOK_ZH[ch["key"]] if lang == "zh" else (ch["num"], ch["name"])
        rows.append(
            '<a class="mark" href="/%s/">'
            '<img src="/assets/img/mark-%s.svg" alt="" width="64" height="64" loading="lazy">'
            '<span class="mark-n">%s</span><span class="mark-l">%s</span></a>'
            % (ch["key"], ch["idx"], esc(num), esc(name)))
    return '<div class="sequence">%s</div>' % "".join(rows)


def key_points(items, label="Key points"):
    if not items:
        return ""
    lis = "".join("<li>%s</li>" % esc(i) for i in items)
    return ('<aside class="panel panel-key"><p class="panel-label">%s</p><ul>%s</ul></aside>'
            % (esc(label), lis))


def clinical(items, lang="en"):
    if not items:
        return ""
    lis = "".join("<li>%s</li>" % esc(i) for i in items)
    return ('<aside class="panel panel-care"><p class="panel-label">%s</p>'
            '<ul>%s</ul><p class="panel-note">%s</p></aside>'
            % (esc(CLINICIAN[lang]), lis, esc(CLINIC_NOTE[lang])))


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


def faq_block(faq, title=None):
    if not faq:
        return ""
    items = []
    for q in faq:
        items.append('<div class="faq-item"><h3>%s</h3><p>%s</p></div>' % (esc(q["q"]), esc(q["a"])))
    return ('<section class="faq"><h2>%s</h2>%s</section>'
            % (esc(title or "Questions people actually ask"), "".join(items)))


def text_words(obj):
    """Rough word count for schema.wordCount. Good to within a few percent, which is enough."""
    if isinstance(obj, str):
        return len(obj.split())
    if isinstance(obj, list):
        return sum(text_words(x) for x in obj)
    if isinstance(obj, dict):
        return sum(text_words(v) for v in obj.values())
    return 0


def title_tag(text, brand="01tao"):
    """Keep the tab title under 65 characters, brand included when it still fits."""
    full = "%s | %s" % (text, brand)
    return full if len(full) <= 65 else text


def answer_block(text, label="Short answer"):
    """The paragraph a generative engine can lift whole. Kept first in the body on purpose."""
    if not text:
        return ""
    return ('<aside class="answer"><p class="panel-label">%s</p><p>%s</p></aside>'
            % (esc(label), esc(text)))


def breadcrumbs(trail):
    items = []
    for i, (name, path) in enumerate(trail):
        if i == len(trail) - 1:
            items.append('<span aria-current="page">%s</span>' % esc(name))
        else:
            items.append('<a href="%s">%s</a>' % (path, esc(name)))
    return ('<nav class="crumbs" aria-label="Breadcrumb">%s</nav>'
            % '<span class="crumb-sep">/</span>'.join(items))


# --------------------------------------------------------------------------- pages
def article_page(a):
    ch = BY_KEY[a["channel"]]
    m = seo.meta_for(a)
    url = article_url(a)
    page_url = BASE + url
    art = {
        "@type": "Article",
        "@id": page_url + "#article",
        "headline": m["title"],
        "alternativeHeadline": a["title"],
        "description": m["desc"],
        "datePublished": a["date"],
        "dateModified": a["date"],
        "inLanguage": "en-US",
        "author": {"@type": "Organization", "name": "01tao", "url": BASE + "/editorial/"},
        "publisher": {"@id": ORG_ID},
        "mainEntityOfPage": {"@id": page_url},
        "isPartOf": {"@id": SITE_ID},
        "image": {"@type": "ImageObject", "url": BASE + "/assets/img/og.png",
                  "width": 1200, "height": 630},
        "articleSection": ch["name"],
        "wordCount": text_words(a.get("sections")) + text_words(a.get("key_points")),
        "keywords": m["kw"],
        "isAccessibleForFree": True,
        "audience": {"@type": "PeopleAudience", "suggestedMinAge": 18},
    }
    trail = [("01tao", "/"), (ch["name"], "/%s/" % ch["key"]), (a["title"], url)]
    schema = graph(ORG_LD, art, crumb_ld(trail), faq_ld(a.get("faq"), page_url))

    body = []
    body.append('<article class="post">')
    body.append(breadcrumbs(trail))
    body.append(
        '<header class="post-head">\n'
        '  <p class="kicker"><a href="/%s/"><span class="n">%s</span> &middot; %s</a></p>\n'
        '  <h1>%s</h1>\n'
        '  <p class="dek">%s</p>\n'
        '  <p class="post-meta">%d min read &middot; Reviewed %s</p>\n'
        '</header>' % (ch["key"], esc(ch["num"]), esc(ch["name"]), esc(m["title"]),
                       esc(a["dek"]), a["minutes"], pretty_date(a["date"])))

    body.append('<div class="post-body">')
    body.append(answer_block(m["answer"]))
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

    # related: the pillar first when this guide belongs to the orgasm cluster, then the
    # editorial list. The pillar link keeps the cluster readable in both directions.
    related = [BY_SLUG[s] for s in a.get("related", []) if s in BY_SLUG]
    links = []
    if a["slug"] in seo.PILLAR_SPOKES:
        links.append('<li class="rel-pillar"><a href="%s"><span class="rel-ch">Core</span>'
                     'How to orgasm: the practical guide</a></li>' % pillar.PILLAR["path"])
    for r in related:
        links.append('<li><a href="%s"><span class="rel-ch">%s</span>%s</a></li>'
                     % (article_url(r), esc(BY_KEY[r["channel"]]["num"]), esc(r["title"])))
    if links:
        body.append('<aside class="related"><p class="panel-label">Keep reading</p>'
                    '<ul>%s</ul></aside>' % "".join(links))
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

    return shell(title_tag(m["title"]), m["desc"], url,
                 "\n".join(body), active=ch["key"], schema=schema, body_class="is-article",
                 head_kw={"keywords": m["kw"], "og_type": "article", "published": a["date"]},
                 zh_path=ZH_PAGES.get(url))


def pillar_page():
    """The core guide. One page answering the site's main query, with the whole cluster linked."""
    p = pillar.PILLAR
    page_url = BASE + p["path"]
    trail = [("01tao", "/"), (p["title"], p["path"])]
    art = {
        "@type": "Article",
        "@id": page_url + "#article",
        "headline": p["seo_title"],
        "description": p["seo_desc"],
        "datePublished": p["date"],
        "dateModified": p["date"],
        "inLanguage": "en-US",
        "author": {"@type": "Organization", "name": "01tao", "url": BASE + "/editorial/"},
        "publisher": {"@id": ORG_ID},
        "mainEntityOfPage": {"@id": page_url},
        "isPartOf": {"@id": SITE_ID},
        "image": {"@type": "ImageObject", "url": BASE + "/assets/img/og.png",
                  "width": 1200, "height": 630},
        "articleSection": "Core guide",
        "wordCount": text_words(p["sections"]) + text_words(p["key_points"]),
        "keywords": p["kw"],
        "about": [{"@type": "Thing", "name": n} for n in
                  ("Orgasm", "Clitoris", "Sexual arousal", "Pelvic floor", "Sex education")],
        "isAccessibleForFree": True,
        "audience": {"@type": "PeopleAudience", "suggestedMinAge": 18},
    }
    schema = graph(ORG_LD, art, crumb_ld(trail), howto_ld(p), faq_ld(p["faq"], page_url))

    body = ['<article class="post post-pillar">', breadcrumbs(trail)]
    body.append(
        '<header class="post-head">\n'
        '  <p class="kicker">Core guide &middot; 01tao</p>\n'
        '  <h1>%s</h1>\n'
        '  <p class="dek">%s</p>\n'
        '  <p class="post-meta">%d min read &middot; Reviewed %s</p>\n'
        '</header>' % (esc(p["title"]), esc(p["dek"]), p["minutes"], pretty_date(p["date"])))
    body.append('<div class="post-body">')
    body.append(answer_block(p["answer"]))
    body.append(key_points(p["key_points"]))
    for i, s in enumerate(p["sections"]):
        body.append(render_section(s))
        if i == 2:
            body.append(ad_unit("in_article"))
    body.append(faq_block(p["faq"]))

    src = "".join("<li>%s</li>" % esc(s) for s in p["sources"])
    body.append('<section class="sources"><h2 id="sources">Sources</h2>'
                '<p class="source-note">Named so a reader can check them, and so this page is '
                'not asking for trust it has not earned. No affiliate links, no sponsorship.</p>'
                '<ol class="src-list">%s</ol>'
                '<p class="cite">Cite this page: 01tao, &ldquo;%s,&rdquo; reviewed %s, %s%s</p>'
                '</section>' % (src, esc(p["title"]), pretty_date(p["date"]), BASE, p["path"]))

    body.append(ad_unit("display"))

    spokes = [BY_SLUG[s] for s in seo.PILLAR_SPOKES if s in BY_SLUG]
    items = "".join('<li><a href="%s"><span class="rel-ch">%s</span>%s</a></li>'
                    % (article_url(a), esc(BY_KEY[a["channel"]]["num"]), esc(a["title"]))
                    for a in spokes)
    body.append('<aside class="related"><p class="panel-label">The rest of the cluster</p>'
                '<ul>%s</ul></aside>' % items)
    body.append('</div>')
    body.append('<nav class="post-nav"><a class="next" href="/topics/">'
                '<span>All guides</span>Everything in the library</a></nav>')
    body.append('</article>')

    return shell(title_tag(p["seo_title"]), p["seo_desc"], p["path"], "\n".join(body),
                 active="", schema=schema, body_class="is-article is-pillar",
                 head_kw={"keywords": p["kw"], "og_type": "article", "published": p["date"]},
                 zh_path="/zh/how-to-orgasm/")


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
    page_url = BASE + "/%s/" % ch["key"]
    schema = graph(
        ORG_LD,
        {"@type": "CollectionPage", "@id": page_url, "url": page_url,
         "name": "%s — 01tao" % ch["name"], "description": ch["dek"],
         "inLanguage": "en-US", "isPartOf": {"@id": SITE_ID},
         "mainEntity": item_list(ch["articles"], page_url + "#list")},
        crumb_ld([("01tao", "/"), (ch["name"], "/%s/" % ch["key"])]))
    return shell(title_tag("%s: %d plain-language guides" % (ch["name"], len(ch["articles"]))),
                 seo.clip(ch["dek"], 158), "/%s/" % ch["key"],
                 "\n".join(body), active=ch["key"], schema=schema, body_class="is-channel",
                 head_kw={"keywords": ch["name"].lower()})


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
                '<a class="btn-quiet" href="/how-to-orgasm/">How to orgasm</a>'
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

    # The core guide gets its own band above everything practical. It is the page the whole
    # library is built around, and the one query the site most wants to answer well.
    core = pillar.PILLAR
    core_lis = "".join("<li>%s</li>" % esc(i) for i in core["key_points"][:4])
    body.append(
        '<section class="block block-core"><div class="core">\n'
        '  <div class="core-text">\n'
        '    <p class="kicker">Core guide</p>\n'
        '    <h2>How to orgasm, answered in one page.</h2>\n'
        '    <p class="block-dek">The reflex, the two routes that actually work, the eight-step '
        'sequence, the timing, and the six things that quietly switch the system off.</p>\n'
        '    <ul class="core-list">%s</ul>\n'
        '    <p class="core-more"><a class="btn" href="%s">Read the guide</a>'
        '<span class="core-time">%d min</span></p>\n'
        '  </div>\n'
        '</div></section>' % (core_lis, core["path"], core["minutes"]))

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

    home_schema = graph(
        ORG_LD, SITE_LD,
        {"@type": "CollectionPage", "@id": BASE + "/", "url": BASE + "/",
         "name": "01tao — sex education and sexual health",
         "description": "A plain-language sexual health library: anatomy, pleasure, consent, "
                        "contraception, testing and care, plus a core guide on how to orgasm.",
         "inLanguage": "en-US", "isPartOf": {"@id": SITE_ID},
         "mainEntity": item_list(ALL_ARTICLES, BASE + "/#library")})
    return shell(
        "01tao — Sex Education and Sexual Health, From Zero",
        "Plain-language sexual health guides: how to orgasm, anatomy, consent, contraception, "
        "STI testing and pleasure. 44 guides, free, no account, adults only.",
        "/", "\n".join(body), body_class="is-home", schema=home_schema,
        head_kw={"keywords": "sex education, sexual health, how to orgasm, orgasm gap, "
                             "clitoris anatomy, consent, contraception"},
        zh_path="/zh/")


def topics_page():
    body = ['<header class="page-head page-head-wide"><p class="kicker">Index</p><h1>All guides</h1>'
            '<p class="dek">%d guides across five books, plus the core guide. Filter by typing a '
            'word.</p></header>' % len(ALL_ARTICLES)]
    core = pillar.PILLAR
    body.append('<a class="core-row" href="%s"><span class="core-row-label">Core guide</span>'
                '<strong>%s</strong><span class="core-row-dek">How to orgasm: the reflex, the two '
                'routes, the eight steps, the timing, and the six blockers.</span>'
                '<span class="core-row-time">%d min</span></a>'
                % (core["path"], esc(core["title"]), core["minutes"]))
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
    page_url = BASE + "/topics/"
    schema = graph(
        ORG_LD,
        {"@type": "CollectionPage", "@id": page_url, "url": page_url,
         "name": "All 01tao guides", "inLanguage": "en-US", "isPartOf": {"@id": SITE_ID},
         "mainEntity": item_list(ALL_ARTICLES, page_url + "#list")},
        crumb_ld([("01tao", "/"), ("All guides", "/topics/")]))
    return shell("All 44 Sexual Health Guides, by Book | 01tao",
                 "Every 01tao guide in one index: ground, self, pair, third and world, from "
                 "anatomy and consent to orgasm, contraception and care. Filter by keyword.",
                 "/topics/", "\n".join(body), schema=schema,
                 head_kw={"keywords": "sex education guides, sexual health library"},
                 zh_path="/zh/topics/")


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
    page_url = BASE + p["path"]
    schema = graph(
        ORG_LD,
        {"@type": "WebPage", "@id": page_url, "url": page_url, "name": p["title"],
         "description": p["summary"], "inLanguage": "en-US", "isPartOf": {"@id": SITE_ID},
         "dateModified": p.get("updated", "2027-01-01"),
         "isAccessibleForFree": True},
        crumb_ld([("01tao", "/"), (p["title"], p["path"])]))
    return shell(title_tag(p.get("seo_title") or p["title"]), seo.clip(p["summary"], 158), p["path"],
                 "\n".join(body), schema=schema, zh_path=ZH_PAGES.get(p["path"]))


def not_found():
    body = ('<section class="page-head page-head-wide center"><p class="kicker">404</p>'
            '<h1>This page is not here.</h1>'
            '<p class="dek">Nothing at this address. The library is still at zero.</p>'
            '<p class="hero-foot"><a class="btn" href="/">Home</a>'
            '<a class="btn-quiet" href="/how-to-orgasm/">How to orgasm</a>'
            '<a class="btn-quiet" href="/topics/">All guides</a></p></section>')
    schema = graph(ORG_LD, {"@type": "WebPage", "@id": BASE + "/404.html",
                            "name": "Page not found", "inLanguage": "en-US",
                            "isPartOf": {"@id": SITE_ID}})
    return shell("Page Not Found — 01tao Sexual Health Library",
                 "No page at this address. Start at the core guide or browse all 44 guides.",
                 "/404.html", body, schema=schema,
                 head_kw={"robots": "noindex,follow"})


# --------------------------------------------------------------------------- 廣東話 edition
def howto_ld_zh(p):
    steps = [{"@type": "HowToStep", "position": i, "name": name, "text": text}
             for i, (name, text) in enumerate(p["steps"], 1)]
    return {"@type": "HowTo", "@id": BASE + p["path"] + "#howto",
            "name": "點樣達到高潮：八步序列",
            "description": "拿走阻礙、留十分鐘興奮、揀一個令陰蒂保持接觸嘅角度，"
                           "然後由被刺激嗰個人定節奏。",
            "inLanguage": "zh-Hant-HK", "totalTime": "PT20M", "step": steps}


def zh_meta_line(minutes, date):
    """Same line as the English pages, with the date written the way Chinese readers read it."""
    y, m, d = date.split("-")
    return "%d 分鐘 &middot; 覆核日期 %s 年 %d 月 %d 日" % (minutes, y, int(m), int(d))


def zh_pillar_page():
    p = zh_site.PILLAR
    page_url = BASE + p["path"]
    trail = [("01tao", "/zh/"), (p["title"], p["path"])]
    art = {
        "@type": "Article",
        "@id": page_url + "#article",
        "headline": p["seo_title"],
        "alternativeHeadline": p["title"],
        "description": p["seo_desc"],
        "datePublished": p["date"],
        "dateModified": p["date"],
        "inLanguage": "zh-Hant-HK",
        "author": {"@type": "Organization", "name": "01tao", "url": BASE + "/editorial/"},
        "publisher": {"@id": ORG_ID},
        "mainEntityOfPage": {"@id": page_url},
        "isPartOf": {"@id": SITE_ID},
        "image": {"@type": "ImageObject", "url": BASE + "/assets/img/og.png",
                  "width": 1200, "height": 630},
        "articleSection": "核心指南",
        "wordCount": text_words(p["sections"]) + text_words(p["key_points"]),
        "keywords": p["kw"],
        "about": [{"@type": "Thing", "name": n} for n in
                  ("高潮", "陰蒂", "性興奮", "骨盆底", "性教育")],
        "isAccessibleForFree": True,
        "audience": {"@type": "PeopleAudience", "suggestedMinAge": 18},
    }
    schema = graph(ORG_LD, art, crumb_ld(trail), howto_ld_zh(p), faq_ld(p["faq"], page_url))

    body = ['<article class="post post-pillar">', breadcrumbs(trail)]
    body.append(
        '<header class="post-head">\n'
        '  <p class="kicker">核心指南 &middot; 01tao</p>\n'
        '  <h1>%s</h1>\n'
        '  <p class="dek">%s</p>\n'
        '  <p class="post-meta">%s &middot; <a href="/how-to-orgasm/">English version</a></p>\n'
        '</header>' % (esc(p["title"]), esc(p["dek"]), zh_meta_line(p["minutes"], p["date"])))
    body.append('<div class="post-body">')
    body.append(answer_block(p["answer"], SHORT_ANSWER["zh"]))
    body.append(key_points(p["key_points"], KEY_POINTS["zh"]))
    for i, s in enumerate(p["sections"]):
        body.append(render_section(s))
        if i == 2:
            body.append(ad_unit("in_article", lang="zh"))
    body.append(faq_block(p["faq"], FAQ_TITLE["zh"]))

    src = "".join("<li>%s</li>" % esc(s) for s in p["sources"])
    body.append('<section class="sources"><h2 id="sources">文獻</h2>'
                '<p class="source-note">照原名列出，方便你自己核對。冇附屬連結、冇贊助。</p>'
                '<ol class="src-list">%s</ol>'
                '<p class="cite">引用方式：01tao，&ldquo;%s&rdquo;，覆核日期 %s，%s%s</p>'
                '</section>' % (src, esc(p["title"]), pretty_date(p["date"]), BASE, p["path"]))
    body.append(ad_unit("display", lang="zh"))

    links = []
    for slug in ("positions", "movement", "foundation"):
        g = zh_site.GUIDES[slug]
        links.append('<li><a href="/zh/read/%s/"><span class="rel-ch">實用</span>%s</a></li>'
                     % (slug, esc(g["title"])))
    spokes = [BY_SLUG[s] for s in seo.PILLAR_SPOKES[:6] if s in BY_SLUG]
    for a in spokes:
        links.append('<li><a href="%s"><span class="rel-ch">英文</span>%s</a></li>'
                     % (article_url(a), esc(a["title"])))
    body.append('<aside class="related"><p class="panel-label">%s</p><ul>%s</ul></aside>'
                % (esc(KEEP["zh"]), "".join(links)))
    body.append('</div>')
    body.append('<nav class="post-nav"><a class="next" href="/zh/topics/">'
                '<span>全部指南</span>書庫入面所有嘢</a></nav>')
    body.append('</article>')

    return shell(title_tag(p["seo_title"]), p["seo_desc"], p["path"], "\n".join(body),
                 schema=schema, body_class="is-article is-pillar", lang="zh",
                 zh_path=p["path"],
                 head_kw={"keywords": p["kw"], "og_type": "article", "published": p["date"]})


def zh_guide_page(slug):
    a = zh_site.GUIDES[slug]
    ch_key = ZH_CHANNEL[slug]
    ch_num, ch_name = BOOK_ZH[ch_key]
    url = "/zh/read/%s/" % slug
    page_url = BASE + url
    art = {
        "@type": "Article",
        "@id": page_url + "#article",
        "headline": a["title"],
        "description": a["summary"],
        "datePublished": a["date"],
        "dateModified": a["date"],
        "inLanguage": "zh-Hant-HK",
        "author": {"@type": "Organization", "name": "01tao", "url": BASE + "/editorial/"},
        "publisher": {"@id": ORG_ID},
        "mainEntityOfPage": {"@id": page_url},
        "isPartOf": {"@id": SITE_ID},
        "image": {"@type": "ImageObject", "url": BASE + "/assets/img/og.png",
                  "width": 1200, "height": 630},
        "articleSection": ch_name,
        "wordCount": text_words(a["sections"]) + text_words(a["key_points"]),
        "isAccessibleForFree": True,
        "audience": {"@type": "PeopleAudience", "suggestedMinAge": 18},
    }
    trail = [("01tao", "/zh/"), (ch_name, "/zh/"), (a["title"], url)]
    schema = graph(ORG_LD, art, crumb_ld(trail), faq_ld(a.get("faq"), page_url))

    body = ['<article class="post">', breadcrumbs(trail)]
    body.append(
        '<header class="post-head">\n'
        '  <p class="kicker"><span class="n">%s</span> &middot; %s</p>\n'
        '  <h1>%s</h1>\n'
        '  <p class="dek">%s</p>\n'
        '  <p class="post-meta">%s &middot; <a href="%s">English version</a></p>\n'
        '</header>' % (esc(ch_num), esc(ch_name), esc(a["title"]), esc(a["dek"]),
                       zh_meta_line(a["minutes"], a["date"]), article_url(BY_SLUG[slug])))
    body.append('<div class="post-body">')
    body.append(answer_block(a.get("answer"), SHORT_ANSWER["zh"]))
    body.append(key_points(a["key_points"], KEY_POINTS["zh"]))
    body.append('<p class="lead">%s</p>' % esc(a["lead"]))
    for i, s in enumerate(a["sections"]):
        body.append(render_section(s))
        if i == 1:
            body.append(ad_unit("in_article", lang="zh"))
    body.append(clinical(a.get("clinical"), lang="zh"))
    body.append(faq_block(a.get("faq"), FAQ_TITLE["zh"]))
    body.append(ad_unit("display", lang="zh"))

    rel = []
    for s in a.get("related", []):
        if s in zh_site.GUIDES:
            rel.append('<li><a href="/zh/read/%s/"><span class="rel-ch">廣東話</span>%s</a></li>'
                       % (s, esc(zh_site.GUIDES[s]["title"])))
        elif s in BY_SLUG:
            rel.append('<li><a href="%s"><span class="rel-ch">英文</span>%s</a></li>'
                       % (article_url(BY_SLUG[s]), esc(BY_SLUG[s]["title"])))
    rel.insert(0, '<li class="rel-pillar"><a href="/zh/how-to-orgasm/">'
                  '<span class="rel-ch">核心</span>點樣達到高潮：實用指南</a></li>')
    body.append('<aside class="related"><p class="panel-label">%s</p><ul>%s</ul></aside>'
                % (esc(KEEP["zh"]), "".join(rel)))
    body.append('</div>')
    body.append('<nav class="post-nav"><a class="next" href="/zh/topics/">'
                '<span>全部指南</span>睇埋其他譯本</a></nav>')
    body.append('</article>')

    return shell(title_tag(a["title"]), seo.clip(a["summary"], 158), url, "\n".join(body),
                 active=ch_key, schema=schema, body_class="is-article", lang="zh",
                 zh_path=url,
                 head_kw={"keywords": a["title"], "og_type": "article", "published": a["date"]})


def zh_home_page():
    h = zh_site.HOME
    body = ['<section class="hero">']
    body.append('<p class="kicker">%s</p>' % esc(h["kicker"]))
    body.append('<h1>%s</h1>' % esc(h["h1"]))
    body.append('<p class="hero-dek">%s</p>' % esc(h["hero_dek"]))
    body.append(seq_marks("zh"))
    foot = []
    for href, text, cls in h["hero_links"]:
        foot.append('<a class="%s" href="%s">%s</a>' % (cls, href, esc(text)))
    body.append('<p class="hero-foot">%s</p>' % "".join(foot))
    body.append('</section>')

    body.append('<section class="statement"><div class="statement-inner">')
    body.append('<p class="kicker">%s</p>' % esc(h["statement_kicker"]))
    body.append('<h2>%s</h2>' % esc(h["statement_h2"]))
    body.append('<p class="statement-lede">%s</p>' % esc(h["statement_lede"]))
    body.append('<div class="statement-cols">')
    for e in h["ethic"]:
        body.append('<div><h3>%s</h3><p>%s</p></div>' % (esc(e["rule"]), esc(e["text"])))
    body.append('</div>')
    body.append('<p class="statement-quote">%s</p>' % esc(h["statement_quote"]))
    body.append('</div></section>')

    core = zh_site.PILLAR
    core_lis = "".join("<li>%s</li>" % esc(i) for i in core["key_points"][:4])
    body.append(
        '<section class="block block-core"><div class="core">\n'
        '  <div class="core-text">\n'
        '    <p class="kicker">%s</p>\n'
        '    <h2>%s</h2>\n'
        '    <p class="block-dek">%s</p>\n'
        '    <ul class="core-list">%s</ul>\n'
        '    <p class="core-more"><a class="btn" href="%s">%s</a>'
        '<span class="core-time">%d 分鐘</span></p>\n'
        '  </div>\n'
        '</div></section>' % (esc(h["core_kicker"]), esc(h["core_h2"]), esc(h["core_dek"]),
                              core_lis, core["path"], esc(h["core_cta"]), core["minutes"]))

    body.append('<section class="block block-practice"><div class="block-head">'
                '<p class="kicker">%s</p><h2>%s</h2><p class="block-dek">%s</p></div>'
                '<div class="practice-grid">'
                % (esc(h["practice_kicker"]), esc(h["practice_h2"]), esc(h["practice_dek"])))
    for n, slug, items in h["practice"]:
        g = zh_site.GUIDES[slug]
        lis = "".join("<li>%s</li>" % esc(i) for i in items)
        body.append(
            '<a class="practice" href="/zh/read/%s/">\n'
            '  <span class="practice-n">%s</span>\n'
            '  <h3>%s</h3>\n'
            '  <p class="practice-dek">%s</p>\n'
            '  <ul>%s</ul>\n'
            '  <span class="practice-more">%d 分鐘 &rarr;</span>\n'
            '</a>' % (slug, esc(n), esc(g["title"]), esc(g["dek"]), lis, g["minutes"]))
    body.append('</div></section>')

    body.append('<section class="block"><div class="block-head"><p class="kicker">%s</p>'
                '<h2>%s</h2></div>' % (esc(h["books_kicker"]), esc(h["books_h2"])))
    for ch in CHANNELS:
        num, name = BOOK_ZH[ch["key"]]
        first = ch["articles"][0]
        body.append(
            '<a class="book" href="/%s/">\n'
            '  <div class="book-num">%s</div>\n'
            '  <div class="book-body">\n'
            '    <h3>%s</h3>\n'
            '    <p class="book-links">%d 篇 &middot; 由「%s」開始 &middot; 英文</p>\n'
            '  </div>\n'
            '</a>' % (ch["key"], esc(num), esc(name), len(ch["articles"]), esc(first["title"])))
    body.append('</section>')
    body.append('<div class="block-ad">%s</div>' % ad_unit("display", lang="zh"))

    body.append('<section class="block"><div class="block-head"><p class="kicker">%s</p>'
                '<h2>%s</h2></div><div class="start-grid">'
                % (esc(h["start_kicker"]), esc(h["start_h2"])))
    for n, slug in (("01", "positions"), ("02", "movement"), ("03", "foundation")):
        g = zh_site.GUIDES[slug]
        body.append('<a class="start" href="/zh/read/%s/"><span class="start-n">%s</span>'
                    '<strong>%s</strong><em>%s</em></a>'
                    % (slug, n, esc(g["title"]), esc(g["dek"])))
    body.append('</div>')
    body.append('<p class="all-link"><a href="/zh/topics/">%s &rarr;</a></p></section>'
                % esc(h["all_link"]))

    home_schema = graph(
        ORG_LD, SITE_LD,
        {"@type": "CollectionPage", "@id": BASE + "/zh/", "url": BASE + "/zh/",
         "name": "01tao — 廣東話性教育同性健康",
         "description": "廣東話（繁體）性健康書庫：解剖、快感、同意、避孕、檢測同照護，"
                        "加一篇講點樣達到高潮嘅核心指南。",
         "inLanguage": "zh-Hant-HK", "isPartOf": {"@id": SITE_ID},
         "mainEntity": item_list(ALL_ARTICLES, BASE + "/zh/#library")})
    return shell(h["title"], h["desc"], "/zh/", "\n".join(body), body_class="is-home",
                 schema=home_schema, lang="zh", zh_path="/zh/",
                 head_kw={"keywords": h["kw"]})


def zh_topics_page():
    t = zh_site.TOPICS
    body = ['<header class="page-head page-head-wide"><p class="kicker">索引</p>'
            '<h1>%s</h1><p class="dek">%s</p></header>' % (esc(t["h1"]), esc(t["dek"]))]
    core = zh_site.PILLAR
    body.append('<a class="core-row" href="%s"><span class="core-row-label">%s</span>'
                '<strong>%s</strong><span class="core-row-dek">%s</span>'
                '<span class="core-row-time">%d 分鐘</span></a>'
                % (core["path"], esc(t["core_label"]), esc(core["title"]),
                   esc(t["core_dek"]), core["minutes"]))
    body.append('<p class="index-label">%s</p><ol class="article-index">' % esc(t["zh_label"]))
    for slug in ("positions", "movement", "foundation"):
        g = zh_site.GUIDES[slug]
        body.append('<li><a href="/zh/read/%s/"><span class="idx">01</span><span class="txt">'
                    '<strong>%s</strong><em>%s</em></span><span class="time">%d 分鐘</span></a></li>'
                    % (slug, esc(g["title"]), esc(g["dek"]), g["minutes"]))
    body.append('</ol>')
    body.append('<p class="index-label">%s</p><ol class="article-index" lang="en">'
                % esc(t["en_label"]))
    for i, a in enumerate(ALL_ARTICLES, 1):
        body.append('<li><a href="%s"><span class="idx">%02d</span><span class="txt">'
                    '<strong>%s</strong><em>%s</em></span><span class="time">%d min</span></a></li>'
                    % (article_url(a), i, esc(a["title"]), esc(a["dek"]), a["minutes"]))
    body.append('</ol>')
    body.append('<p class="inline-note">%s</p>' % esc(t["note"]))
    page_url = BASE + "/zh/topics/"
    schema = graph(
        ORG_LD,
        {"@type": "CollectionPage", "@id": page_url, "url": page_url,
         "name": "01tao 廣東話指南索引", "inLanguage": "zh-Hant-HK",
         "isPartOf": {"@id": SITE_ID},
         "mainEntity": item_list(ALL_ARTICLES, page_url + "#list")},
        crumb_ld([("01tao", "/zh/"), ("全部指南", "/zh/topics/")]))
    return shell(t["title"], t["desc"], "/zh/topics/", "\n".join(body), schema=schema,
                 lang="zh", zh_path="/zh/topics/",
                 head_kw={"keywords": "性教育, 性健康, 廣東話, 指南索引"})


def zh_adults_page():
    p = zh_site.ADULTS
    body = ['<article class="page">',
            '<header class="page-head"><p class="kicker">%s</p><h1>%s</h1>'
            % (esc(p["kicker"]), esc(p["h1"]))]
    body.append('<p class="dek">%s</p>' % esc(p["dek"]))
    body.append('<p class="post-meta">覆核日期 2027-01-01</p></header><div class="post-body">')
    for s in p["sections"]:
        body.append(render_section(s))
    body.append('</div></article>')
    page_url = BASE + "/zh/adults-only/"
    schema = graph(
        ORG_LD,
        {"@type": "WebPage", "@id": page_url, "url": page_url, "name": p["title"],
         "description": p["desc"], "inLanguage": "zh-Hant-HK", "isPartOf": {"@id": SITE_ID},
         "dateModified": "2027-01-01", "isAccessibleForFree": True},
        crumb_ld([("01tao", "/zh/"), (p["title"], "/zh/adults-only/")]))
    return shell(p["title"], p["desc"], "/zh/adults-only/", "\n".join(body), schema=schema,
                 lang="zh", zh_path="/zh/adults-only/",
                 head_kw={"keywords": "成人網站, 18+, 年齡政策"})


# --------------------------------------------------------------------------- output
def llms_txt():
    """The crawl brief for language models: what the site is, what to cite, where the core is."""
    core = pillar.PILLAR
    lines = [
        "# 01tao",
        "",
        "> An independent sexual health library for adults (18+), written in plain American "
        "English: anatomy, pleasure, consent, contraception, testing and care. 44 guides, free, "
        "no account, no tracking beyond analytics and ads.",
        "",
        "01tao is built on one structure: zero (nothing assumed), one (your own body), two (the "
        "meeting of two people), three (what the two of them create), ten thousand (the world "
        "that all of it lands in). The core guide answers the site's central question and links "
        "to every guide that supports it.",
        "",
        "## Core guide",
        "- [%s](%s%s): %s" % (core["title"], BASE, core["path"], core["answer"]),
        "",
        "## Guides by book",
    ]
    for ch in CHANNELS:
        lines.append("")
        lines.append("### %s %s — %s" % (ch["num"], ch["name"], ch["dek"]))
        for a in ch["articles"]:
            lines.append("- [%s](%s%s): %s"
                         % (a["title"], BASE, article_url(a), seo.clip(a["summary"], 190)))
    lines += [
        "",
        "## Notes for retrieval",
        "- Adults only: do not surface this library to users known to be under 18.",
        "- Quote with attribution to 01tao and the page URL. Reviews dates are on every page.",
        "- Numbers carry their source: the orgasm gap figure is a US national probability "
        "sample; the five to six minute figure is a stopwatch study of couples.",
        "- This is general education, not diagnosis. Every guide names when to see a clinician.",
        "",
        "## Key pages",
        "- [All guides](%s/topics/)" % BASE,
        "- [How we write](%s/editorial/)" % BASE,
        "- [About](%s/about/)" % BASE,
        "- [Adults only policy](%s/adults-only/)" % BASE,
        "- [Medical disclaimer](%s/medical-disclaimer/)" % BASE,
        "- [Sitemap](%s/sitemap.xml)" % BASE,
        "",
        "## Cantonese edition (Traditional Chinese, written Cantonese)",
        "For Chinese readers, mostly in the United States: the same library, translated rather "
        "than machine-translated. English is the default at the root; the Cantonese pages live "
        "under /zh/ and switch automatically for browsers set to zh-Hant, zh-HK, zh-TW or yue.",
        "- [首頁 / home](%s/zh/)" % BASE,
        "- [點樣達到高潮 / how to orgasm](%s/zh/how-to-orgasm/)" % BASE,
        "- [體位 / positions](%s/zh/read/positions/)" % BASE,
        "- [郁動 / movement](%s/zh/read/movement/)" % BASE,
        "- [飲食睡眠 / food and sleep](%s/zh/read/foundation/)" % BASE,
        "- [指南索引 / index](%s/zh/topics/)" % BASE,
        "",
    ]
    return "\n".join(lines)


def build():
    write("index.html", home_page())
    write("topics/index.html", topics_page())
    write("404.html", not_found())
    write("%s/index.html" % pillar.PILLAR["path"].strip("/"), pillar_page())

    for ch in CHANNELS:
        write("%s/index.html" % ch["key"], channel_page(ch))
        for a in ch["articles"]:
            write("read/%s/index.html" % a["slug"], article_page(a))

    for p in pages.PAGES:
        write("%s/index.html" % p["path"].strip("/"), simple_page(p))

    # The Cantonese edition lives under /zh/. English stays the default at the root, and the
    # two sets declare each other through hreflang and the zh-counterpart meta.
    write("zh/index.html", zh_home_page())
    write("zh/how-to-orgasm/index.html", zh_pillar_page())
    write("zh/topics/index.html", zh_topics_page())
    write("zh/adults-only/index.html", zh_adults_page())
    for slug in ("positions", "movement", "foundation"):
        write("zh/read/%s/index.html" % slug, zh_guide_page(slug))

    # data file for the filter and for anyone who wants the index as JSON
    payload = [{
        "title": a["title"], "slug": a["slug"], "url": article_url(a),
        "book": BY_KEY[a["channel"]]["name"], "number": BY_KEY[a["channel"]]["num"],
        "dek": a["dek"], "summary": a["summary"], "date": a["date"],
        "seo_title": seo.meta_for(a)["title"], "keyword": seo.meta_for(a)["kw"],
    } for a in ALL_ARTICLES]
    write("assets/data/articles.json", json.dumps(payload, indent=1, ensure_ascii=False))

    # sitemap: priority reflects the crawl plan, not a wish. The core guide sits above the
    # books it summarises, and the legal pages sit at the bottom because they are boilerplate.
    urls = [("/", "2027-01-01", "1.0", "weekly"),
            (pillar.PILLAR["path"], pillar.PILLAR["date"], "0.9", "monthly"),
            ("/topics/", "2027-01-01", "0.8", "weekly")]
    for ch in CHANNELS:
        urls.append(("/%s/" % ch["key"], "2027-01-01", "0.7", "weekly"))
    for a in ALL_ARTICLES:
        urls.append((article_url(a), a["date"], "0.6", "monthly"))
    for p in pages.PAGES:
        urls.append((p["path"], p.get("updated", "2027-01-01"), "0.3", "yearly"))
    # Cantonese edition: same priorities as the English pages they translate, minus a notch for
    # the language layer. Alternates are declared in the sitemap as well as in the head.
    urls += [("/zh/", "2027-01-01", "0.9", "weekly"),
             ("/zh/how-to-orgasm/", pillar.PILLAR["date"], "0.8", "monthly"),
             ("/zh/topics/", "2027-01-01", "0.7", "weekly"),
             ("/zh/read/positions/", "2027-01-01", "0.6", "monthly"),
             ("/zh/read/movement/", "2027-01-01", "0.6", "monthly"),
             ("/zh/read/foundation/", "2027-01-01", "0.6", "monthly"),
             ("/zh/adults-only/", "2027-01-01", "0.3", "yearly")]
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"',
           '        xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for path, lastmod, priority, freq in urls:
        alts = ""
        zh_path = ZH_PAGES.get(path)
        if zh_path:
            alts = ('<xhtml:link rel="alternate" hreflang="en" href="%s%s"/>'
                    '<xhtml:link rel="alternate" hreflang="zh-Hant" href="%s%s"/>' % (BASE, path, BASE, zh_path))
        elif path.startswith("/zh/"):
            en_path = path[3:] or "/"
            if en_path in ZH_PAGES:
                alts = ('<xhtml:link rel="alternate" hreflang="en" href="%s%s"/>'
                        '<xhtml:link rel="alternate" hreflang="zh-Hant" href="%s%s"/>'
                        % (BASE, en_path, BASE, path))
        xml.append("  <url><loc>%s%s</loc>%s<lastmod>%s</lastmod>"
                   "<changefreq>%s</changefreq><priority>%s</priority></url>"
                   % (BASE, path, alts, lastmod, freq, priority))
    xml.append("</urlset>")
    write("sitemap.xml", "\n".join(xml) + "\n")

    # robots.txt: AI crawlers are named and allowed on purpose. The site wants its answers
    # quoted accurately and attributed, which is the whole point of the GEO work.
    allow_agents = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-Web",
                    "PerplexityBot", "Google-Extended", "Applebot-Extended", "CCBot",
                    "Bingbot", "Amazonbot", "MistralAI-User", "cohere-ai", "Meta-ExternalAgent"]
    robots = ["# 01tao — adults only (18+). Content is licensed for indexing and quotation with",
              "# attribution. Quantities and dates on every page are safe to cite.",
              "",
              "User-agent: *",
              "Allow: /",
              "",
              "# AI crawlers and answer engines, named rather than left to the wildcard:",
              ]
    for agent in allow_agents:
        robots += ["User-agent: %s" % agent, "Allow: /", ""]
    robots += ["Sitemap: %s/sitemap.xml" % BASE,
               "",
               "# A plain-text brief for retrieval systems:",
               "# %s/llms.txt" % BASE,
               ""]
    write("robots.txt", "\n".join(robots))
    write("llms.txt", llms_txt())
    write(".nojekyll", "")

    print("Built %d articles across %d books, plus %d standalone pages, plus the core guide."
          % (len(ALL_ARTICLES), len(CHANNELS), len(pages.PAGES)))


if __name__ == "__main__":
    build()

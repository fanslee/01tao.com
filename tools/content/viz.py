# -*- coding: utf-8 -*-
"""Small, hand-built SVG charts for the practical guides.

No chart library and no external asset: every figure is a function that returns an inline
<svg> string, so the labels stay selectable text and the whole thing scales with the column.
Palette matches assets/css/site.css.
"""

INK = "#1e1418"
INK2 = "#4d3f45"
MUTED = "#7d6f74"
RULE = "#e8ddd7"
ROSE = "#a34056"
GOLD = "#a98a5c"
PAPER = "#fdf9f5"

SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"


def _svg(width, height, body, title):
    return (
        '<svg viewBox="0 0 %d %d" width="100%%" role="img" aria-label="%s" '
        'xmlns="http://www.w3.org/2000/svg" class="fig">'
        '<title>%s</title>%s</svg>' % (width, height, title, title, body)
    )


# --------------------------------------------------------------- 1. dose bars (movement)
def sequence_minutes(lang="en"):
    zh = lang == "zh"
    rows = [
        ("貓牛式" if zh else "Cat-cow", 1.5),
        ("橋式" if zh else "Bridge", 1.5),
        ("快樂嬰兒式" if zh else "Happy baby", 1.0),
        ("躺蝴蝶式" if zh else "Reclined butterfly", 2.5),
        ("四字式／鴿式" if zh else "Figure-4 / pigeon", 3.0),
        ("深蹲" if zh else "Deep squat", 1.0),
        ("女神式" if zh else "Goddess pose", 0.5),
        ("腳靠牆" if zh else "Legs up the wall", 3.0),
    ]
    width, label_w, bar_h, gap, top = 640, 168, 16, 13, 34
    maxv = max(v for _, v in rows)
    height = top + len(rows) * (bar_h + gap) + 26
    scale = (width - label_w - 74) / maxv
    body = [
        '<text x="0" y="14" font-family="%s" font-size="10" letter-spacing="1.6" '
        'fill="%s">%s</text>' % (SANS, MUTED, "每個動作幾多分鐘" if zh else "MINUTES PER MOVE"),
    ]
    for i, (name, v) in enumerate(rows):
        y = top + i * (bar_h + gap)
        w = max(3, v * scale)
        body.append(
            '<text x="0" y="%d" font-family="%s" font-size="12.5" fill="%s">%s</text>'
            % (y + bar_h - 3, SERIF, INK2, name))
        body.append('<rect x="%d" y="%d" width="%.1f" height="%d" fill="%s"/>'
                    % (label_w, y, w, bar_h, ROSE))
        body.append('<text x="%.1f" y="%d" font-family="%s" font-size="11.5" fill="%s">%s</text>'
                    % (label_w + w + 8, y + bar_h - 3, SANS, MUTED,
                       ("%g 分鐘" % v) if zh else ("%g min" % v)))
    total = sum(v for _, v in rows)
    body.append('<line x1="0" y1="%d" x2="%d" y2="%d" stroke="%s"/>'
                % (height - 20, width, height - 20, RULE))
    body.append('<text x="0" y="%d" font-family="%s" font-size="11.5" fill="%s">%s</text>'
                % (height - 6, SANS, INK2,
                   ("每項都做到上限，加埋係 %g 分鐘，唔係十分鐘。短版就係十分鐘。" % total) if zh else
                   ("Added up at the top of every range: %g minutes. The short version is ten." % total)))
    return _svg(width, height, "".join(body),
                "每日序列每個動作嘅分鐘數" if zh else "Minutes per move in the daily sequence")


# ------------------------------------------------------- 2. clitoral contact dots (positions)
def contact_scale(lang="en"):
    zh = lang == "zh"
    rows = [
        ("恥骨對齊式" if zh else "Coital alignment", 5),
        ("女上式，身體前傾" if zh else "Cowgirl, leaning forward", 4),
        ("坐式，面對面" if zh else "Seated, face to face", 4),
        ("雙腿合攏" if zh else "Legs together, closed thighs", 4),
        ("平躺加枕頭" if zh else "Flat bridge", 3),
        ("床邊站立式" if zh else "Edge of the bed", 3),
        ("側躺，面對面" if zh else "Side-lying, facing", 2),
        ("側躺後進（湯匙式）" if zh else "Spooning, rear entry", 2),
        ("反向女上式" if zh else "Reverse cowgirl", 1),
    ]
    width, label_w, row_h, top, dot_r, dot_gap = 640, 250, 26, 52, 5.5, 54
    height = top + len(rows) * row_h + 14
    body = [
        '<text x="0" y="14" font-family="%s" font-size="10" letter-spacing="1.6" fill="%s">'
        '%s</text>' % (SANS, MUTED, "抽插時陰蒂有冇接觸" if zh else "CLITORAL CONTACT WHILE THRUSTING"),
    ]
    # scale ticks
    for k in range(6):
        x = label_w + k * dot_gap
        body.append('<text x="%.1f" y="%d" text-anchor="middle" font-family="%s" font-size="9.5" '
                    'fill="%s">%d</text>' % (x, top - 8, SANS, MUTED, k))
    for i, (name, score) in enumerate(rows):
        y = top + i * row_h
        body.append('<text x="0" y="%d" font-family="%s" font-size="12.5" fill="%s">%s</text>'
                    % (y + 4, SERIF, INK2, name))
        for k in range(6):
            cx = label_w + k * dot_gap
            fill = ROSE if k <= score else "none"
            stroke = ROSE if k <= score else RULE
            body.append('<circle cx="%.1f" cy="%d" r="%.1f" fill="%s" stroke="%s" '
                        'stroke-width="1"/>' % (cx, y, dot_r, fill, stroke))
    return _svg(width, height, "".join(body),
                "各體位嘅陰蒂接觸度，0 至 5" if zh else "Clitoral contact by position, 0 to 5")


# --------------------------------------------------------------- 3. lever weights (foundation)
def leverage_scale(lang="en"):
    zh = lang == "zh"
    rows = [
        ("睡眠 7 至 9 小時" if zh else "Sleep, 7 to 9 hours", 5, 1),
        ("酒精，超過兩杯" if zh else "Alcohol, above 2 drinks", 4, -1),
        ("長期壓力，冇休息" if zh else "Chronic stress, no recovery", 3, -1),
        ("整體飲食模式" if zh else "The overall food pattern", 2, 1),
        ("補返真正嘅缺乏" if zh else "Correcting a real deficiency", 2, 1),
        ("催情補充劑" if zh else "Aphrodisiac supplements", 0, 0),
    ]
    width, label_w, bar_h, gap, top = 640, 176, 16, 14, 52
    height = top + len(rows) * (bar_h + gap) + 6
    axis_x = label_w + 150
    scale = 30.0
    body = [
        '<text x="0" y="14" font-family="%s" font-size="10" letter-spacing="1.6" fill="%s">'
        '%s</text>' % (SANS, MUTED,
                       "影響有幾大（向好或向壞）" if zh else "SIZE OF EFFECT, IN ONE DIRECTION OR THE OTHER"),
        '<rect x="%d" y="%d" width="8" height="8" fill="%s"/>'
        % (axis_x - 148, top - 16, GOLD),
        '<text x="%d" y="%d" font-family="%s" font-size="10" fill="%s">%s</text>'
        % (axis_x - 136, top - 8, SANS, MUTED, "拉低" if zh else "lowers"),
        '<rect x="%d" y="%d" width="8" height="8" fill="%s"/>'
        % (axis_x + 8, top - 16, ROSE),
        '<text x="%d" y="%d" font-family="%s" font-size="10" fill="%s">%s</text>'
        % (axis_x + 20, top - 8, SANS, MUTED, "提升" if zh else "raises"),
    ]
    for i, (name, weight, sign) in enumerate(rows):
        y = top + i * (bar_h + gap)
        body.append('<text x="0" y="%d" font-family="%s" font-size="12.5" fill="%s">%s</text>'
                    % (y + bar_h - 3, SERIF, INK2, name))
        if sign == 0:
            body.append('<text x="%d" y="%d" font-family="%s" font-size="11" fill="%s">%s</text>'
                        % (axis_x + 6, y + bar_h - 3, SANS, MUTED,
                           "冇可靠效果" if zh else "no reliable effect"))
        else:
            w = weight * scale
            x = axis_x - w if sign < 0 else axis_x
            body.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s"/>'
                        % (x, y, w, bar_h, ROSE if sign > 0 else GOLD))
    body.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s"/>'
                % (axis_x, top - 8, axis_x, height, INK))
    return _svg(width, height, "".join(body),
                "每個生活因素嘅相對影響" if zh else "Relative weight of each lifestyle lever")


# ------------------------------------------------------------------ 4. day timeline (habits)
def day_clock(lang="en"):
    zh = lang == "zh"
    width, left, right = 700, 44, 22
    plot = width - left - right
    axis_y, hour_y = 116, 134

    def x(t):
        return left + plot * (t / 24.0)

    defs = (
        '<defs><pattern id="hatch" width="6" height="6" patternTransform="rotate(45)" '
        'patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="6" stroke="%s" '
        'stroke-width="1.4"/></pattern></defs>' % GOLD
    )
    body = [defs,
            '<text x="0" y="14" font-family="%s" font-size="10" letter-spacing="1.6" fill="%s">'
            '%s</text>' % (SANS, MUTED, "一日嘅時間表（本地時間）" if zh else "THE DAY, IN LOCAL TIME")]

    # sleep: two bands, because the night wraps midnight
    for a, b in ((0, 7), (23, 24)):
        body.append('<rect x="%.1f" y="38" width="%.1f" height="20" fill="#e9e2f0"/>'
                    % (x(a), x(b) - x(a)))
    body.append('<text x="%.1f" y="52" text-anchor="middle" font-family="%s" font-size="10.5" '
                'fill="%s">%s</text>' % (x(3.5), SANS, INK2, "睡眠" if zh else "sleep"))

    # axis and hour ticks
    body.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>'
                % (left, axis_y, left + plot, axis_y, INK))
    for t in range(0, 25, 3):
        body.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>'
                    % (x(t), axis_y, x(t), axis_y + 6, INK))
        body.append('<text x="%.1f" y="%d" text-anchor="middle" font-family="%s" font-size="10" '
                    'fill="%s">%02d</text>' % (x(t), hour_y, SANS, MUTED, t))

    # the three hours before bed, drawn under the hour labels
    body.append('<rect x="%.1f" y="%d" width="%.1f" height="10" fill="url(#hatch)"/>'
                % (x(20), hour_y + 12, x(23) - x(20)))
    body.append('<text x="%.1f" y="%d" text-anchor="middle" font-family="%s" font-size="9.5" '
                'fill="%s">%s</text>'
                % (x(21.5), hour_y + 36, SANS, MUTED,
                   "呢三個鐘飲酒最貴" if zh else "alcohol costs the most here"))

    # point events, staggered over two label rows so neighbouring times stay readable
    marks = [
        (7.0, "日照十分鐘" if zh else "daylight, 10 min", 0),
        (7.5, "有蛋白質嘅早餐" if zh else "protein breakfast", 1),
        (12.0, "最後一杯咖啡" if zh else "last caffeine", 0),
        (17.0, "郁動" if zh else "training", 1),
        (21.5, "熄螢幕、調暗燈" if zh else "screens off, lights down", 0),
    ]
    for t, label, row in marks:
        ty = axis_y - 46 if row == 0 else axis_y - 14
        body.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>'
                    % (x(t), axis_y, x(t), ty + 4, ROSE))
        body.append('<text x="%.1f" y="%d" text-anchor="middle" font-family="%s" font-size="10.5" '
                    'fill="%s">%s</text>' % (x(t), ty - 2, SANS, INK2, label))

    height = hour_y + 44
    return _svg(width, height, "".join(body),
                "一日作息時間軸" if zh else "The day as a timeline of habits")

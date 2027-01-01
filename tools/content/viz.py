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
def sequence_minutes():
    rows = [
        ("Cat-cow", 1.5),
        ("Bridge", 1.5),
        ("Happy baby", 1.0),
        ("Reclined butterfly", 2.5),
        ("Figure-4 / pigeon", 3.0),
        ("Deep squat", 1.0),
        ("Goddess pose", 0.5),
        ("Legs up the wall", 3.0),
    ]
    width, label_w, bar_h, gap, top = 640, 168, 16, 13, 34
    maxv = max(v for _, v in rows)
    height = top + len(rows) * (bar_h + gap) + 26
    scale = (width - label_w - 74) / maxv
    body = [
        '<text x="0" y="14" font-family="%s" font-size="10" letter-spacing="1.6" '
        'fill="%s">MINUTES PER MOVE</text>' % (SANS, MUTED),
    ]
    for i, (name, v) in enumerate(rows):
        y = top + i * (bar_h + gap)
        w = max(3, v * scale)
        body.append(
            '<text x="0" y="%d" font-family="%s" font-size="12.5" fill="%s">%s</text>'
            % (y + bar_h - 3, SERIF, INK2, name))
        body.append('<rect x="%d" y="%d" width="%.1f" height="%d" fill="%s"/>'
                    % (label_w, y, w, bar_h, ROSE))
        body.append('<text x="%.1f" y="%d" font-family="%s" font-size="11.5" fill="%s">%s min</text>'
                    % (label_w + w + 8, y + bar_h - 3, SANS, MUTED,
                       ("%g" % v)))
    total = sum(v for _, v in rows)
    body.append('<line x1="0" y1="%d" x2="%d" y2="%d" stroke="%s"/>'
                % (height - 20, width, height - 20, RULE))
    body.append('<text x="0" y="%d" font-family="%s" font-size="11.5" fill="%s">'
                'Added up at the top of every range: %g minutes. The short version is ten.</text>'
                % (height - 6, SANS, INK2, total))
    return _svg(width, height, "".join(body), "Minutes per move in the daily sequence")


# ------------------------------------------------------- 2. clitoral contact dots (positions)
def contact_scale():
    rows = [
        ("Coital alignment", 5),
        ("Cowgirl, leaning forward", 4),
        ("Seated, face to face", 4),
        ("Legs together, closed thighs", 4),
        ("Flat bridge", 3),
        ("Edge of the bed", 3),
        ("Side-lying, facing", 2),
        ("Spooning, rear entry", 2),
        ("Reverse cowgirl", 1),
    ]
    width, label_w, row_h, top, dot_r, dot_gap = 640, 250, 26, 52, 5.5, 54
    height = top + len(rows) * row_h + 14
    body = [
        '<text x="0" y="14" font-family="%s" font-size="10" letter-spacing="1.6" fill="%s">'
        'CLITORAL CONTACT WHILE THRUSTING</text>' % (SANS, MUTED),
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
    return _svg(width, height, "".join(body), "Clitoral contact by position, 0 to 5")


# --------------------------------------------------------------- 3. lever weights (foundation)
def leverage_scale():
    rows = [
        ("Sleep, 7 to 9 hours", 5, 1),
        ("Alcohol, above 2 drinks", 4, -1),
        ("Chronic stress, no recovery", 3, -1),
        ("The overall food pattern", 2, 1),
        ("Correcting a real deficiency", 2, 1),
        ("Aphrodisiac supplements", 0, 0),
    ]
    width, label_w, bar_h, gap, top = 640, 176, 16, 14, 52
    height = top + len(rows) * (bar_h + gap) + 6
    axis_x = label_w + 150
    scale = 30.0
    body = [
        '<text x="0" y="14" font-family="%s" font-size="10" letter-spacing="1.6" fill="%s">'
        'SIZE OF EFFECT, IN ONE DIRECTION OR THE OTHER</text>' % (SANS, MUTED),
        '<rect x="%d" y="%d" width="8" height="8" fill="%s"/>'
        % (axis_x - 148, top - 16, GOLD),
        '<text x="%d" y="%d" font-family="%s" font-size="10" fill="%s">lowers</text>'
        % (axis_x - 136, top - 8, SANS, MUTED),
        '<rect x="%d" y="%d" width="8" height="8" fill="%s"/>'
        % (axis_x + 8, top - 16, ROSE),
        '<text x="%d" y="%d" font-family="%s" font-size="10" fill="%s">raises</text>'
        % (axis_x + 20, top - 8, SANS, MUTED),
    ]
    for i, (name, weight, sign) in enumerate(rows):
        y = top + i * (bar_h + gap)
        body.append('<text x="0" y="%d" font-family="%s" font-size="12.5" fill="%s">%s</text>'
                    % (y + bar_h - 3, SERIF, INK2, name))
        if sign == 0:
            body.append('<text x="%d" y="%d" font-family="%s" font-size="11" fill="%s">no '
                        'reliable effect</text>' % (axis_x + 6, y + bar_h - 3, SANS, MUTED))
        else:
            w = weight * scale
            x = axis_x - w if sign < 0 else axis_x
            body.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="%s"/>'
                        % (x, y, w, bar_h, ROSE if sign > 0 else GOLD))
    body.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s"/>'
                % (axis_x, top - 8, axis_x, height, INK))
    return _svg(width, height, "".join(body), "Relative weight of each lifestyle lever")


# ------------------------------------------------------------------ 4. day timeline (habits)
def day_clock():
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
            'THE DAY, IN LOCAL TIME</text>' % (SANS, MUTED)]

    # sleep: two bands, because the night wraps midnight
    for a, b in ((0, 7), (23, 24)):
        body.append('<rect x="%.1f" y="38" width="%.1f" height="20" fill="#e9e2f0"/>'
                    % (x(a), x(b) - x(a)))
    body.append('<text x="%.1f" y="52" text-anchor="middle" font-family="%s" font-size="10.5" '
                'fill="%s">sleep</text>' % (x(3.5), SANS, INK2))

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
                'fill="%s">alcohol costs the most here</text>'
                % (x(21.5), hour_y + 36, SANS, MUTED))

    # point events, staggered over two label rows so neighbouring times stay readable
    marks = [
        (7.0, "daylight, 10 min", 0),
        (7.5, "protein breakfast", 1),
        (12.0, "last caffeine", 0),
        (17.0, "training", 1),
        (21.5, "screens off, lights down", 0),
    ]
    for t, label, row in marks:
        ty = axis_y - 46 if row == 0 else axis_y - 14
        body.append('<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="%s"/>'
                    % (x(t), axis_y, x(t), ty + 4, ROSE))
        body.append('<text x="%.1f" y="%d" text-anchor="middle" font-family="%s" font-size="10.5" '
                    'fill="%s">%s</text>' % (x(t), ty - 2, SANS, INK2, label))

    height = hour_y + 44
    return _svg(width, height, "".join(body), "The day as a timeline of habits")

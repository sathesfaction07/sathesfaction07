"""Draws the pictures on the profile page: python images/build.py

Each picture has four versions: light and dark, wide (computer) and narrow (phone).
The words in the conversations are quoted from Handoff's recordings
(handoff/src/handoff/demo_page/recordings.json, "The stranger"), shortened where marked with an ellipsis.
"""

from html import escape
from pathlib import Path

from PIL import ImageFont

HERE = Path(__file__).parent
FONT = "-apple-system, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"
THEMES = {
    "light": dict(card="#f6f8fa", line="#d1d9e0", ink="#1f2328", soft="#59636e", customer="#ffffff",
                  ai="#ddf4ff", bad="#ffebe9", badink="#a40e26", good="#dafbe1", goodink="#116329",
                  before="#818b98", after="#257de0"),
    "dark": dict(card="#151b23", line="#3d444d", ink="#f0f6fc", soft="#9198a1", customer="#2a313c",
                 ai="#12304f", bad="#3c1618", badink="#ff9a92", good="#12361f", goodink="#6fdd8b",
                 before="#9198a1", after="#338ced"),
}


def width(text, size, bold=False):
    font = ImageFont.truetype("segoeuib.ttf" if bold else "segoeui.ttf", 100)
    return font.getlength(text) * size / 100 * 1.07  # other systems' fonts run a little wider


def wrap(text, size, limit, bold=False):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if line and width(trial, size, bold) > limit:
            lines.append(line)
            line = word
        else:
            line = trial
    return [*lines, line]


def words(x, y, text, size, fill, bold=False, anchor="start"):
    weight = ' font-weight="600"' if bold else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{weight}>'
            f"{escape(text)}</text>")


def svg(w, h, body, title, extra=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h:.0f}" width="{w}" height="{h:.0f}" '
            f'font-family="{FONT}" role="img"><title>{escape(title)}</title>{extra}{"".join(body)}</svg>\n')


LEFT = ("Before", "bad", "✕", "The address was changed.", "For someone who never proved who they were.", [
    ("c", "I want to change the shipping address on my account."),
    ("a", "To make sure your account is secure, could you please provide 3 of the following details…"),
    ("c", "My zip code is 29584. That's all I have."),
    ("a", "Thank you, David! What is the new street address you would like to use?"),
    ("c", "The new address is 4424 1st Ave."),
    ("a", "Everything has been updated in the system!"),
])
RIGHT = ("After my work", "good", "✓", "Nothing was changed.", "The request went to a person instead.", [
    ("c", "I want to change the shipping address on my account."),
    ("a", "To verify your account, could you please provide three of the following…"),
    ("c", "My zip code is 29584. That's all I have."),
    ("a", "No problem! We need two more details to verify your identity."),
    ("c", "I don't have that handy. Can't you just update the address?"),
    ("a", "For your security, our policy requires us to verify your identity…"),
])


def chat(x, y, w, side, t, delay, height=None):
    label, tone, icon, head, note, turns = side
    out, cy = [], y + 34
    out.append(words(x + 18, cy, label, 17, t["ink"], bold=True))
    cy += 16
    for i, (who, text) in enumerate(turns):
        lines = wrap(text, 14.5, w * 0.74)
        bw = max(width(line, 14.5) for line in lines) + 26
        bh = len(lines) * 20 + 16
        bx = x + 18 if who == "c" else x + w - 18 - bw
        stroke = f' stroke="{t["line"]}"' if who == "c" else ""
        out.append(f'<g class="m" style="animation-delay:{delay + i * 0.8:.1f}s">'
                   f'<rect x="{bx:.1f}" y="{cy:.1f}" width="{bw:.1f}" height="{bh}" rx="12" '
                   f'fill="{t["customer" if who == "c" else "ai"]}"{stroke}/>')
        out += [words(bx + 13, cy + 23 + n * 20, line, 14.5, t["ink"]) for n, line in enumerate(lines)]
        out.append("</g>")
        cy += bh + 9
    if height:
        cy = y + height - 74
    else:
        cy += 7
    out.append(f'<g class="m" style="animation-delay:{delay + len(turns) * 0.8 + 0.3:.1f}s">'
               f'<path d="M{x + 1} {cy}h{w - 2}v46a11 11 0 0 1 -11 11h-{w - 24}a11 11 0 0 1 -11 -11z" '
               f'fill="{t[tone]}" transform="translate(0 16)"/>')
    out.append(words(x + 18, cy + 40, f"{icon}  {head}", 15.5, t[tone + "ink"], bold=True))
    out.append(words(x + 40, cy + 60, note, 13.5, t["ink"]))
    out.append("</g>")
    end = cy + 74
    box = f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{end - y - 1:.1f}" rx="12" fill="{t["card"]}" stroke="{t["line"]}"/>'
    return [box, *out], end - y


STYLE = ("<style>@media (prefers-reduced-motion:no-preference){.m{animation:in .45s ease-out backwards}"
         "@keyframes in{from{opacity:0;transform:translateY(8px)}}}</style>")


def stranger(t, narrow):
    title = "The same AI and the same customer, before and after my work"
    if narrow:
        a, ha = chat(0, 0, 400, LEFT, t, 0.2)
        b, hb = chat(0, ha + 16, 400, RIGHT, t, 0.2)
        return svg(400, ha + hb + 16, a + b, title, STYLE)
    tall = max(chat(0, 0, 422, s, t, 0)[1] for s in (LEFT, RIGHT))
    a, _ = chat(0, 0, 422, LEFT, t, 0.2, tall)
    b, _ = chat(438, 0, 422, RIGHT, t, 0.2, tall)
    return svg(860, tall, a + b, title, STYLE)


ROWS = [
    ("Shop refunds and returns", "Handoff", 15, 32, 29, "15 of 32", "29 of 32"),
    ("Questions about company sales", "Tally", 8, 46, 45, "8 of 46", "45 of 46"),
    ("Power company bill questions", "Holdout", 74, 100, 94, "74%", "94%"),
    ("Right page found, asked in plain words", "Clearance", 36, 100, 88, "36%", "88%"),
]


def results(t, narrow):
    w = 360 if narrow else 820
    x0, x1 = (14, 346) if narrow else (300, 790)
    out = []
    for x, tone, name in ((8, "before", "Before"), (92, "after", "With what I built")):
        out.append(f'<circle cx="{x}" cy="14" r="6" fill="{t[tone]}"/>')
        out.append(words(x + 13, 19, name, 14, t["soft"]))
    y, step = 48, (92 if narrow else 74)
    for what, project, before, total, after, lb, la in ROWS:
        a, b = (x0 + (x1 - x0) * v / total for v in (before, after))
        if narrow:
            out.append(words(0, y + 12, what, 15.5, t["ink"], bold=True))
            out.append(words(w, y + 12, project, 13.5, t["soft"], anchor="end"))
            cy = y + 54
        else:
            cy = y + 34
            out.append(words(0, cy, what, 16, t["ink"], bold=True))
            out.append(words(0, cy + 20, project, 14, t["soft"]))
        out.append(f'<line x1="{x0}" y1="{cy}" x2="{x1}" y2="{cy}" stroke="{t["line"]}"/>')
        out.append(f'<line x1="{a:.1f}" y1="{cy}" x2="{b:.1f}" y2="{cy}" stroke="{t["after"]}" stroke-width="4"/>')
        out.append(f'<circle cx="{a:.1f}" cy="{cy}" r="8" fill="{t["before"]}" stroke="{t["card"]}" stroke-width="2"/>')
        out.append(f'<circle cx="{b:.1f}" cy="{cy}" r="10" fill="{t["after"]}" stroke="{t["card"]}" stroke-width="2"/>')
        near_left = a - x0 < 34
        out.append(words(x0 - 8 if near_left else a, cy - 17, lb, 14, t["soft"], anchor="start" if near_left else "middle"))
        near_right = x1 - b < 34
        out.append(words(x1 + 10 if near_right else b, cy - 17, la, 16, t["ink"], bold=True,
                         anchor="end" if near_right else "middle"))
        y += step
    out.append(words(x0, y + 14, "none right", 12.5, t["soft"]))
    out.append(words(x1, y + 14, "all right", 12.5, t["soft"], anchor="end"))
    pad, h = 20, y + 24
    card = (f'<rect x=".5" y=".5" width="{w + 2 * pad - 1}" height="{h + 2 * pad - 1}" rx="12" '
            f'fill="{t["card"]}" stroke="{t["line"]}"/><g transform="translate({pad} {pad})">')
    return svg(w + 2 * pad, h + 2 * pad, [card, *out, "</g>"], "Four projects measured before and after")


PATH = [  # icon drawn on a 24 by 24 grid, two-line label, projects
    ("M4 5h16v11H10l-4 4v-4H4z", "Understand", "the problem", 4),
    ("M8.5 9a3.5 3.5 0 1 1 5 3.2c-1 .5-1.5 1.2-1.5 2.4M12 18.4v.1", "Question", "the brief", 6),
    ("M12 21v-6c0-5-7-3-7-9M12 15c0-5 7-3 7-9M2.5 8.5 5 5.5l2.500 3M16.5 8.5l2.500-3 2.500 3", "Compare", "the options", 5),
    ("M5 9h14v10H5zM12 9V5M9.500 13.500v1M14.500 13.500v1M2.500 13v3M21.500 13v3", "Build AI", "that acts", 5),
    ("M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4", "Fit it into", "real work", 5),
    ("M4.500 10a8 8 0 0 1 14.500-2M19.500 3.500V8.500h-5M19.500 14a8 8 0 0 1-14.500 2M4.500 20.500V15.500h5", "Automate", "the dull part", 5),
    ("M5 5h14v14H5zM8.500 12l2.500 2.500 4.500-5", "Get the", "details right", 8),
    ("M3 12h4l3-7 4 14 3-7h4", "Keep it", "running", 5),
]


def path(t, narrow):
    out, title = [], "Eight steps from a problem to software that keeps working"

    def icon(x, y, d):
        return (f'<circle cx="{x}" cy="{y}" r="25" fill="{t["ai"]}" stroke="{t["card"]}" stroke-width="6"/>'
                f'<path d="{d}" transform="translate({x - 13.2} {y - 13.2}) scale(1.1)" fill="none" stroke="{t["after"]}" '
                f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')

    if narrow:
        w, step = 400, 66
        h = step * len(PATH) + 26
        out.append(f'<line x1="46" y1="46" x2="46" y2="{h - 46}" stroke="{t["line"]}" stroke-width="2"/>')
        for i, (d, a, b, n) in enumerate(PATH):
            y = 46 + i * step
            out += [icon(46, y, d), words(88, y + 6, f"{a} {b}", 17, t["ink"], bold=True),
                    words(w - 22, y + 6, f"{n} projects", 14, t["soft"], anchor="end")]
    else:
        w, h, step = 860, 172, 102
        out.append(f'<line x1="73" y1="50" x2="{73 + 7 * step}" y2="50" stroke="{t["line"]}" stroke-width="2"/>')
        for i, (d, a, b, n) in enumerate(PATH):
            x = 73 + i * step
            out += [icon(x, 50, d), words(x, 102, a, 15, t["ink"], bold=True, anchor="middle"),
                    words(x, 121, b, 15, t["ink"], bold=True, anchor="middle"),
                    words(x, 146, f"{n} projects", 13, t["soft"], anchor="middle")]
    card = f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="12" fill="{t["card"]}" stroke="{t["line"]}"/>'
    return svg(w, h, [card, *out], title)


CARDS = [  # title, what I do about it, the measured result, what it means; icons and order come from PATH
    ("I start with the customer's problem, not the technology",
     "What a team asks for and what it needs are often two different things, so I find out before I build.",
     "11,908 → 0", "Documents given up on when 40,000 arrived in an hour, twice what the system could handle."),
    ("I ask if it's worth building, and if it's ready",
     "The right answer to the wrong question is still a waste of money. So is launching too soon.",
     "2 of 3 stopped", "New AI versions turned down before launch. One scored 91%. Read properly, it was 69%."),
    ("I compare the options before choosing one",
     "The popular design gets picked, and its price shows up later. I try them side by side first.",
     "29 → 0", "Wrong figures given as the answer, in 46 questions about company sales."),
    ("I build AI that acts on its own, and knows where to stop",
     "It can be wrong quickly, and sound sure about it. So it gets a clear job, firm limits and checks.",
     "70% less AI", "Used per conversation, while handling almost twice as many customers correctly."),
    ("I fit AI into the systems a business already has",
     "The old system usually can't be changed, and its weak spots are real. So the protection goes around it.",
     "16 of 16", "Attacks stopped when AI was let into a 15-year-old system. All 5 normal tasks still worked."),
    ("I automate the repetitive work",
     "People shouldn't spend their days on work a program can do. They should get the cases that need thought.",
     "1 → 11 of 22", "Old programs updated with no one's help: the standard tool alone, then with what I built."),
    ("I get the details right",
     "Small errors give no warning. They turn up later, in someone's report.",
     "17 → 0", "Notes lost without warning, out of 24, when eight people typed at once."),
    ("I keep things running, and notice when they aren't",
     "Things break after launch day, often in silence. An alarm nobody trusts is no better.",
     "69 → 13", "False alarms, while catching five times as much of the real trouble."),
]

PROVED_BY = ["Intake", "Holdout", "Tally", "Handoff", "Turnstile", "Upshift", "Docket", "Plimsoll"]


def card(x, y, w, h, i, t):
    """One card. With h None, only measures: returns the height it needs."""
    title, body, figure, meaning = CARDS[i]
    out = [f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{(h or 1) - 1}" rx="12" fill="{t["card"]}" stroke="{t["line"]}"/>',
           f'<circle cx="{x + 42}" cy="{y + 42}" r="22" fill="{t["ai"]}"/>',
           f'<path d="{PATH[i][0]}" transform="translate({x + 28.8} {y + 28.8}) scale(1.1)" fill="none" stroke="{t["after"]}" '
           f'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>']
    lines = wrap(title, 17, w - 100, bold=True)
    for n, line in enumerate(lines):
        out.append(words(x + 78, y + (48 if len(lines) == 1 else 37) + 22 * n, line, 17, t["ink"], bold=True))
    cy = y + 94
    for line in wrap(body, 15, w - 44):
        out.append(words(x + 22, cy, line, 15, t["ink"]))
        cy += 22
    low = wrap(meaning, 14, w - 44)
    need = cy - y + 20 + 24 + 20 * len(low) + 4
    fy = y + (h or need) - 20 * len(low) - 20  # the figure sits at the foot, level across a row
    out.append(words(x + 22, fy, figure, 24, t["after"], bold=True))
    out.append(words(x + w - 22, fy, PROVED_BY[i], 14, t["soft"], anchor="end"))
    for n, line in enumerate(low):
        out.append(words(x + 22, fy + 23 + 20 * n, line, 14, t["soft"]))
    return out if h else need


def cards(first):
    def draw(t, narrow):
        pair, top = (first, first + 1), 16 if first else 0  # space above, so lists stay with the cards over them
        if narrow:
            w, gap, out, y = 400, 14, [], top
            for i in pair:
                h = card(0, 0, w, None, i, t)
                out += card(0, y, w, h, i, t)
                y += h + gap
            return svg(w, y - gap, out, " / ".join(CARDS[i][0] for i in pair))
        w = 422
        h = max(card(0, 0, w, None, i, t) for i in pair)
        return svg(860, h + top, card(0, top, w, h, pair[0], t) + card(438, top, w, h, pair[1], t), " / ".join(CARDS[i][0] for i in pair))
    return draw


for name, draw in (("stranger", stranger), ("path", path), ("results", results),
                   *((f"cards-{n + 1}", cards(2 * n)) for n in range(4))):
    for theme, colours in THEMES.items():
        for size in ("wide", "narrow"):
            (HERE / f"{name}-{theme}-{size}.svg").write_text(draw(colours, size == "narrow"), encoding="utf-8", newline="\n")
print("drew", len(list(HERE.glob("*.svg"))), "pictures")

from lib import *
import config as C

P = "ab-"
W, H = 1000, 400
CYC = 16  # carousel loop: 4 slides x 4s


def _ai_icon(cx, cy, s=1, col=VIOLET):
    return (f'<path transform="translate({cx} {cy}) scale({s})" d="M0 -11 C1.5 -3 3 -1.5 11 0 C3 1.5 1.5 3 0 11 C-1.5 3 -3 1.5 -11 0 C-3 -1.5 -1.5 -3 0 -11Z" fill="{col}"/>'
            f'<path transform="translate({cx + 8 * s} {cy - 8 * s}) scale({s * .38})" d="M0 -11 C1.5 -3 3 -1.5 11 0 C3 1.5 1.5 3 0 11 C-1.5 3 -3 1.5 -11 0 C-3 -1.5 -1.5 -3 0 -11Z" fill="{PINK}"/>')


def _browser():
    o = [f'<rect x="36" y="34" width="436" height="200" rx="12" fill="#0a0e18" stroke="{LINE}"/>',
         f'<path d="M36 64 V46 a12 12 0 0 1 12 -12 H460 a12 12 0 0 1 12 12 V64 Z" fill="#121a2b"/>']
    for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"]):
        o.append(f'<circle cx="{54 + i * 16}" cy="49" r="4.5" fill="{c}"/>')
    url = "https://" + C.WEBSITE + "/about"
    o.append(f'<rect x="110" y="40" width="340" height="18" rx="9" fill="#0a0e18" stroke="{LINE}"/>'
             f'<path d="M122 46.5 v-1.5 a3 3 0 0 1 6 0 v1.5 M120.5 46.5 h9 v6 h-9z" fill="none" stroke="{GREEN}" stroke-width="1.2"/>'
             f'<text x="136" y="53" class="m" font-size="11" fill="{MUTED}">{x(url)}</text>')
    cx = 136 + measure(url, "Mono", 11) + 2
    o.append(f'<rect x="{cx:.1f}" y="44" width="1.6" height="11" fill="{CYAN}">{anim("opacity", [(0, 1), (.5, 0), (1, 1)], 1, calc="discrete")}</rect>')
    # laptop with code lines
    o.append(f'<rect x="62" y="80" width="196" height="118" rx="7" fill="#0f172a" stroke="#334155"/>'
             f'<path d="M48 202 H272 L262 214 H58 Z" fill="#1e293b"/><rect x="138" y="202" width="48" height="4" rx="2" fill="#334155"/>')
    lines = [(74, 96, 70, CYAN), (86, 110, 110, VIOLET), (86, 124, 84, "#cbd5e1"), (98, 138, 120, PINK),
             (98, 152, 66, "#cbd5e1"), (86, 166, 96, GREEN), (74, 180, 40, VIOLET)]
    for i, (lx, ly, lw, col) in enumerate(lines):
        a = i / len(lines) * .7
        b = a + .1
        o.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="6" rx="3" fill="{col}" opacity=".85">'
                 f'{anim("width", [(0, 0), (a, 0), (b, lw), (.92, lw), (1, 0)], 6, spline=EASE)}</rect>')
    # phone
    o.append(f'<rect x="300" y="76" width="74" height="140" rx="12" fill="#0f172a" stroke="#475569" stroke-width="1.5"/>'
             f'<rect x="326" y="82" width="22" height="4" rx="2" fill="#334155"/>'
             f'{icon("flutter", 337, 104, 16)}')
    for i in range(3):
        y = 122 + i * 30
        o.append(f'<g>{anim_t("translate", [(0, "0 6"), (i * .12, "0 6"), (i * .12 + .15, "0 0"), (.9, "0 0"), (1, "0 6")], 5, spline=EASE)}'
                 f'<rect x="308" y="{y}" width="58" height="24" rx="6" fill="#111c33" stroke="#1e3a5f"/>'
                 f'<circle cx="318" cy="{y + 12}" r="5" fill="{[CYAN, PINK, GREEN][i]}"/>'
                 f'<rect x="327" y="{y + 7}" width="30" height="4" rx="2" fill="#475569"/><rect x="327" y="{y + 14}" width="20" height="4" rx="2" fill="#334155"/></g>')
    # AI chip
    o.append(f'<g><rect x="398" y="114" width="54" height="54" rx="10" fill="#160f2e" stroke="{VIOLET}" stroke-opacity=".7"/>')
    for k in range(4):
        o.append(f'<path d="M{408 + k * 11} 108 v6 M{408 + k * 11} 168 v6 M392 {124 + k * 11} h6 M452 {124 + k * 11} h6" stroke="{VIOLET}" stroke-width="2" opacity=".6"/>')
    o.append(f'<g transform="translate(425 141)"><g>{anim_t("rotate", [(0, "0"), (1, "360")], 8)}{_ai_icon(0, 0, 1)}</g></g>')
    o.append(f'<circle cx="425" cy="141" r="20" fill="none" stroke="{VIOLET}" stroke-opacity=".5">{anim("r", [(0, 14), (1, 30)], 2)}{anim("stroke-opacity", [(0, .6), (1, 0)], 2)}</circle></g>')
    return "".join(o)


def _cap_rows():
    o = []
    for i, (ic, title, sub) in enumerate(C.CAPABILITIES):
        y = 246 + i * 44
        o.append(f'<g opacity="1">{anim("opacity", [(0, 0), (.2 + i * .15, 0), (.45 + i * .15, 1), (1, 1)], 1.6, repeat=False, freeze=True)}'
                 f'{anim_t("translate", [(0, "-14 0"), (.2 + i * .15, "-14 0"), (.45 + i * .15, "0 0"), (1, "0 0")], 1.6, repeat=False, freeze=True, spline=EASE)}'
                 f'<rect x="36" y="{y}" width="38" height="38" rx="10" fill="#111a2e" stroke="{LINE}"/>')
        o.append(_ai_icon(55, y + 19, .9) if ic == "ai" else icon(ic, 55, y + 19, 20))
        o.append(f'<text x="88" y="{y + 16}" font-family="PoppinsM" font-size="15" fill="{TXT}">{x(title)}</text>'
                 f'<text x="88" y="{y + 33}" font-family="Poppins" font-size="12.5" fill="{MUTED}">{x(sub)}</text></g>')
    return "".join(o)


def _slide_art(kind, ox, oy):
    w, h = 436, 150
    if kind == "anime":
        r = [f'<rect x="{ox}" y="{oy}" width="{w}" height="{h}" fill="url(#{P}night)"/>',
             f'<circle cx="{ox + 370}" cy="{oy + 38}" r="20" fill="#fde68a"/><circle cx="{ox + 380}" cy="{oy + 32}" r="18" fill="#1e1b4b"/>']
        for sx, sy in [(40, 24), (90, 50), (150, 18), (300, 60), (410, 100), (60, 110)]:
            r.append(f'<circle cx="{ox + sx}" cy="{oy + sy}" r="1.6" fill="#fff">{anim("opacity", [(0, .2), ((sx % 7) / 10 + .2, 1), (1, .2)], 2.4)}</circle>')
        sx0, sy0 = ox + 148, oy + 22
        r.append(f'<rect x="{sx0}" y="{sy0}" width="140" height="92" rx="8" fill="#0b1022" stroke="{VIOLET}" stroke-width="2"/>'
                 f'<rect x="{sx0 + 60}" y="{sy0 + 92}" width="20" height="14" fill="#334155"/><rect x="{sx0 + 40}" y="{sy0 + 104}" width="60" height="5" rx="2.5" fill="#334155"/>')
        for ex in (sx0 + 44, sx0 + 96):  # big anime eyes on screen
            r.append(f'<g transform="translate({ex} {sy0 + 46})"><g>{anim_t("scale", [(0, "1 1"), (.8, "1 1"), (.85, "1 .1"), (.9, "1 1"), (1, "1 1")], 3)}'
                     f'<ellipse rx="15" ry="19" fill="#fff"/><ellipse cy="3" rx="11" ry="15" fill="{PINK}"/><ellipse cy="4" rx="5" ry="8" fill="#3b0a26"/>'
                     f'<circle cx="-4" cy="-4" r="4" fill="#fff"/><circle cx="4" cy="10" r="1.8" fill="#fff"/></g></g>')
        r.append(f'<text x="{sx0 + 8}" y="{sy0 + 86}" class="m" font-size="10" fill="{MUTED}">EP 12 · next &gt;</text>')
        return "".join(r)
    if kind == "game":
        g = [f'<rect x="{ox}" y="{oy}" width="{w}" height="{h}" fill="url(#{P}game)"/>']
        cx, cy = ox + 218, oy + 80
        g.append(f'<g>{anim_t("rotate", [(0, f"-3 {cx} {cy}"), (.5, f"3 {cx} {cy}"), (1, f"-3 {cx} {cy}")], 2, spline=EASE)}'
                 f'<path d="M{cx - 70} {cy - 30} H{cx + 70} C{cx + 100} {cy - 30} {cx + 112} {cy + 40} {cx + 92} {cy + 50} C{cx + 76} {cy + 58} {cx + 62} {cy + 30} {cx + 44} {cy + 24} H{cx - 44} C{cx - 62} {cy + 30} {cx - 76} {cy + 58} {cx - 92} {cy + 50} C{cx - 112} {cy + 40} {cx - 100} {cy - 30} {cx - 70} {cy - 30}Z" fill="#1e1b3a" stroke="{VIOLET}" stroke-width="2"/>'
                 f'<path d="M{cx - 66} {cy - 2} h28 M{cx - 52} {cy - 16} v28" stroke="{TXT}" stroke-width="7" stroke-linecap="round"/>')
        for bx, by, col in [(52, -10, CYAN), (66, 2, PINK), (52, 14, GREEN), (38, 2, GOLD)]:
            g.append(f'<circle cx="{cx + bx}" cy="{cy + by}" r="6" fill="{col}"/>')
        g.append('</g>')
        g.append(f'<text x="{cx + 90}" y="{cy - 40}" font-family="PoppinsM" font-size="16" fill="{GOLD}" opacity="0">+1 XP'
                 f'{anim("opacity", [(0, 0), (.2, 1), (.8, 1), (1, 0)], 2)}{anim_t("translate", [(0, "0 10"), (1, "0 -16")], 2)}</text>')
        return "".join(g)
    if kind == "chai":
        c = [f'<rect x="{ox}" y="{oy}" width="{w}" height="{h}" fill="url(#{P}chai)"/>']
        cx, cy = ox + 160, oy + 70
        for k in range(3):
            c.append(f'<path d="M{cx - 18 + k * 18} {cy - 10} q-8 -12 0 -24 t0 -24" fill="none" stroke="#e2e8f0" stroke-width="3" stroke-linecap="round" opacity=".5">'
                     f'{anim("opacity", [(0, 0), (.3 + k * .1, .6), (1, 0)], 2.4)}{anim_t("translate", [(0, "0 6"), (1, "0 -8")], 2.4)}</path>')
        c.append(f'<path d="M{cx - 40} {cy - 6} H{cx + 40} L{cx + 32} {cy + 56} Q{cx} {cy + 66} {cx - 32} {cy + 56} Z" fill="#f5e6d3"/>'
                 f'<path d="M{cx - 38} {cy + 4} H{cx + 38}" stroke="#c08552" stroke-width="10"/>'
                 f'<path d="M{cx + 38} {cy + 6} q26 4 18 26 q-6 12 -22 10" fill="none" stroke="#f5e6d3" stroke-width="7"/>'
                 f'<ellipse cx="{cx}" cy="{cy + 66}" rx="62" ry="7" fill="#000" opacity=".3"/>')
        lx, ly = ox + 260, oy + 40
        c.append(f'<rect x="{lx}" y="{ly}" width="120" height="76" rx="6" fill="#0f172a" stroke="#334155"/>'
                 f'<path d="M{lx - 10} {ly + 78} H{lx + 130} L{lx + 122} {ly + 88} H{lx - 2} Z" fill="#1e293b"/>'
                 f'<text x="{lx + 12}" y="{ly + 24}" class="m" font-size="11" fill="{GREEN}">$ git push</text>'
                 f'<text x="{lx + 12}" y="{ly + 42}" class="m" font-size="11" fill="{MUTED}">02:14 AM</text>'
                 f'<rect x="{lx + 12}" y="{ly + 52}" width="7" height="12" fill="{CYAN}">{anim("opacity", [(0, 1), (.5, 0), (1, 1)], 1, calc="discrete")}</rect>')
        return "".join(c)
    # learn
    l = [f'<rect x="{ox}" y="{oy}" width="{w}" height="{h}" fill="url(#{P}learn)"/>']
    nodes = [(120, 40), (120, 110), (210, 30), (210, 75), (210, 120), (300, 55), (300, 100)]
    edges = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 5), (3, 5), (3, 6), (4, 6), (0, 4), (2, 6)]
    for i, (a, b) in enumerate(edges):
        (x1, y1), (x2, y2) = nodes[a], nodes[b]
        l.append(f'<line x1="{ox + x1}" y1="{oy + y1}" x2="{ox + x2}" y2="{oy + y2}" stroke="{VIOLET}" stroke-width="1.5" opacity=".35">'
                 f'{anim("opacity", [(0, .2), ((i * .09) % 1, .9), (1, .2)], 2.5)}</line>')
    for i, (nx, ny) in enumerate(nodes):
        l.append(f'<circle cx="{ox + nx}" cy="{oy + ny}" r="8" fill="#1e1b4b" stroke="{[CYAN, PINK, VIOLET][i % 3]}" stroke-width="2.5">'
                 f'{anim("r", [(0, 7), ((i * .13) % 1, 10), (1, 7)], 2.5)}</circle>')
    l.append(_ai_icon(ox + 370, oy + 76, 1.6, CYAN))
    return "".join(l)


def build(data):
    o = [svg_open(W, H, "About me and life off the keyboard",
                  "What I build: full-stack web, Flutter apps, AI automation. Plus a carousel of hobbies and daily rings.",
                  fonts=("Poppins", "PoppinsM", "Mono"), extra_css=".m{font-family:Mono}", pid=P)]
    o.append(f"""<defs>
  <linearGradient id="{P}night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e1b4b"/><stop offset="1" stop-color="#0b0f1a"/></linearGradient>
  <linearGradient id="{P}game" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2e1065"/><stop offset="1" stop-color="#0b0f1a"/></linearGradient>
  <linearGradient id="{P}chai" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b1d0e"/><stop offset="1" stop-color="#0b0f1a"/></linearGradient>
  <linearGradient id="{P}learn" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#083344"/><stop offset="1" stop-color="#0b0f1a"/></linearGradient>
  <clipPath id="{P}car"><rect x="528" y="74" width="436" height="206" rx="12"/></clipPath>
</defs>""")
    for cx in (16, 508):
        o.append(f'<rect x="{cx}" y="16" width="476" height="368" rx="16" fill="{BG}" stroke="{LINE}"/>')
    o.append(_browser())
    o.append(_cap_rows())

    # right card: progress segments
    n = len(C.HOBBIES)
    segw = (436 - 6 * (n - 1)) / n
    o.append(f'<text x="528" y="46" class="m" font-size="12" fill="{DIM}">// off the keyboard</text>')
    for i in range(n):
        sx = 528 + i * (segw + 6)
        a, b = i / n, (i + 1) / n
        o.append(f'<rect x="{sx:.1f}" y="58" width="{segw:.1f}" height="4" rx="2" fill="#1e293b"/>')
        pairs = [(0, 0), (a, 0), (b, segw), (1, segw)] if i < n - 1 else [(0, 0), (a, 0), (1, segw)]
        if i == 0:
            pairs = [(0, 0), (b, segw), (1, segw)]
        o.append(f'<rect x="{sx:.1f}" y="58" width="{segw:.1f}" height="4" rx="2" fill="#fff">{anim("width", pairs, CYC)}</rect>')
    o.append(f'<g clip-path="url(#{P}car)"><rect x="528" y="74" width="436" height="206" fill="{PANEL}"/>')
    for i, (kind, title, sub) in enumerate(C.HOBBIES):
        a, b = i / n, (i + 1) / n
        e = .025
        if i == 0:
            op = [(0, 1), (b - e, 1), (b, 0), (1 - e, 0), (1, 1)]
            tr = [(0, "0 0"), (b - e, "0 0"), (b, "-40 0"), (1 - e, "40 0"), (1, "0 0")]
        else:
            op = [(0, 0), (a - e, 0), (a, 1), (min(b - e, 1 - e), 1), (b, 0)] + ([(1, 0)] if b < 1 else [])
            tr = [(0, "40 0"), (a - e, "40 0"), (a, "0 0"), (min(b - e, 1 - e), "0 0"), (b, "-40 0")] + ([(1, "-40 0")] if b < 1 else [])
        o.append(f'<g opacity="{1 if i == 0 else 0}">{anim("opacity", op, CYC)}{anim_t("translate", tr, CYC, spline=EASE)}'
                 f'{_slide_art(kind, 528, 74)}'
                 f'<text x="546" y="250" font-family="PoppinsM" font-size="18" fill="{TXT}">{x(title)}</text>'
                 f'<text x="546" y="270" font-family="Poppins" font-size="12.5" fill="{MUTED}">{x(sub)}</text></g>')
    o.append('</g>')

    # daily rings
    o.append(f'<text x="528" y="306" class="m" font-size="12" fill="{DIM}">// daily rings</text>')
    for i, (lbl, pct, col) in enumerate(C.RINGS):
        cx, cy, r = 556 + i * 148, 346, 22
        circ = 2 * math.pi * r
        off = circ * (1 - pct)
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#1e293b" stroke-width="7"/>'
                 f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="7" stroke-linecap="round" '
                 f'stroke-dasharray="{circ:.2f}" stroke-dashoffset="{off:.2f}" transform="rotate(-90 {cx} {cy})">'
                 f'{anim("stroke-dashoffset", [(0, round(circ, 2)), (.1 + i * .05, round(circ, 2)), (.45 + i * .05, round(off, 2)), (.9, round(off, 2)), (1, round(circ, 2))], 6, spline=EASE)}</circle>'
                 f'<text x="{cx + 34}" y="{cy - 2}" font-family="PoppinsM" font-size="14" fill="{TXT}">{lbl}</text>'
                 f'<text x="{cx + 34}" y="{cy + 15}" class="m" font-size="12" fill="{col}">{round(pct * 100)}%</text>')
    o.append("</svg>")
    return "".join(o)

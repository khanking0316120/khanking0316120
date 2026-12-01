from lib import *
import config as C

P = "st-"
W, H = 1000, 520
CX, CY = 280, 248
CORE_R = 34
GROUP_COL = [CYAN, PINK, VIOLET, GREEN]


def _orbit_icon(name, rx, ry, tilt, phase, lap, moons=(), tile=17, ico=19, pid=""):
    pts = ellipse_points(0, 0, rx, ry, tilt, phase)
    x0, y0 = pts[0]
    path = "M" + " L".join(f"{px - x0:.1f} {py - y0:.1f}" for px, py in pts)
    t = math.radians(tilt)
    ymax = math.sqrt((rx * math.sin(t)) ** 2 + (ry * math.cos(t)) ** 2)
    ops, scs = [], []
    for i in range(9):
        a = phase + 2 * math.pi * i / 8
        yy = rx * math.cos(a) * math.sin(t) + ry * math.sin(a) * math.cos(t)
        k = (yy / ymax + 1) / 2  # 0 back .. 1 front
        ops.append((i / 8, round(.5 + .5 * k, 2)))
        s = round(.8 + .26 * k, 3)
        scs.append((i / 8, f"{s} {s}"))
    moon_svg = ""
    for j, m in enumerate(moons):
        mph = j * math.pi
        mp = ellipse_points(0, 0, 40, 20, -22, mph, 48)
        mx0, my0 = mp[0]
        mpath = "M" + " L".join(f"{px - mx0:.1f} {py - my0:.1f}" for px, py in mp)
        mops = []
        for i in range(9):
            a = mph + 2 * math.pi * i / 8
            yy = 40 * math.cos(a) * math.sin(math.radians(-22)) + 20 * math.sin(a) * math.cos(math.radians(-22))
            mops.append((i / 8, round(.55 + .45 * (yy / 20 + 1) / 2, 2)))
        moon_svg += (f'<g transform="translate({mx0:.1f} {my0:.1f})"><g>'
                     f'<animateMotion dur="7s" repeatCount="indefinite" path="{mpath}"/>{anim("opacity", mops, 7)}'
                     f'<circle r="10" fill="#0c1222" stroke="{BRAND[m]}" stroke-opacity=".6"/>{icon(m, 0, 0, 11)}</g></g>')
    ring = ""
    if moons:
        e = ellipse_points(0, 0, 40, 20, -22, 0, 60)
        ring = f'<path d="M{" L".join(f"{a:.1f} {b:.1f}" for a, b in e)}Z" fill="none" stroke="#94a3b8" stroke-opacity=".25" stroke-dasharray="2 4"/>'
    return (f'<g transform="translate({CX + x0:.1f} {CY + y0:.1f})"><g>'
            f'<animateMotion dur="{lap}s" repeatCount="indefinite" path="{path}"/>'
            f'<g>{anim("opacity", ops, lap)}{anim_t("scale", scs, lap)}{ring}'
            f'<circle r="{tile}" fill="#0c1222" stroke="{BRAND[name]}" stroke-opacity=".55" stroke-width="1.4"/>'
            f'{icon(name, 0, 0, ico)}</g>{moon_svg}</g></g>')


def _chips():
    o = []
    x0, x1 = 566, 962
    y = 84
    chips = []
    for gi, (g, items) in enumerate(C.CHIP_GROUPS):
        col = GROUP_COL[gi % 4]
        o.append(f'<circle cx="{x0 + 4}" cy="{y - 5}" r="4" fill="{col}"/>'
                 f'<text x="{x0 + 14}" y="{y}" font-family="PoppinsM" font-size="14" fill="{TXT}">{x(g)}</text>')
        y += 12
        cx = x0
        for it in items:
            w = measure(it, "Poppins", 12.5) + 26
            if cx + w > x1:
                cx = x0
                y += 36
            chips.append((cx, y, w, it, col))
            cx += w + 8
        y += 36 + 30
    n = len(chips)
    step = 0.32
    dur = round(n * step + 1.2, 2)
    for i, (cx, cy, w, it, col) in enumerate(chips):
        a = i * step / dur
        b = a + .9 / dur
        pk = (a + b) / 2
        o.append(f'<rect x="{cx - 1:.1f}" y="{cy - 1}" width="{w + 2:.1f}" height="30" rx="15" fill="none" stroke="{col}" stroke-width="3" filter="url(#{P}glow)" opacity="0">'
                 f'{anim("opacity", [(0, 0), (a, 0), (pk, .9), (b, 0), (1, 0)], dur)}</rect>'
                 f'<rect x="{cx:.1f}" y="{cy}" width="{w:.1f}" height="28" rx="14" fill="#0f1729" stroke="#26324a">'
                 f'{anim("stroke", [(0, "#26324a"), (a, "#26324a"), (pk, col), (b, "#26324a"), (1, "#26324a")], dur)}</rect>'
                 f'<text x="{cx + w / 2:.1f}" y="{cy + 18.5}" font-family="Poppins" font-size="12.5" fill="#cbd5e1" text-anchor="middle">{x(it)}</text>')
    return "".join(o), chips[-1][1] + 28


def build(data):
    chips, ybottom = _chips()
    h = max(460, int(ybottom) + 40)
    o = [svg_open(W, h, "Tech stack orbit",
                  "Tech icons orbiting a glowing core on three tilted orbits, plus grouped skill chips.",
                  fonts=("Poppins", "PoppinsM", "MonoB", "Mono"), extra_css=".m{font-family:Mono}", pid=P)]
    o.append(f"""<defs>
  <radialGradient id="{P}core" cx="40%" cy="35%"><stop offset="0" stop-color="#67e8f9"/><stop offset=".5" stop-color="#0891b2"/><stop offset="1" stop-color="#164e63"/></radialGradient>
  <radialGradient id="{P}halo"><stop offset="0" stop-color="{CYAN}" stop-opacity=".55"/><stop offset=".5" stop-color="{VIOLET}" stop-opacity=".18"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
  <filter id="{P}glow" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="3"/></filter>
</defs>""")
    o.append(f'<rect x="16" y="16" width="528" height="{h - 32}" rx="16" fill="{BG}" stroke="{LINE}"/>'
             f'<rect x="548" y="16" width="436" height="{h - 32}" rx="16" fill="{BG}" stroke="{LINE}"/>')
    o.append(f'<text x="36" y="46" class="m" font-size="12" fill="{DIM}">// orbiting stack</text>'
             f'<text x="566" y="46" class="m" font-size="12" fill="{DIM}">// tools I ship with</text>')
    # orbits (paths)
    for i, (rx, ry, tilt, lap, names) in enumerate(C.ORBITS):
        e = ellipse_points(CX, CY, rx, ry, tilt, 0, 120)
        d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in e) + "Z"
        o.append(f'<path d="{d}" fill="none" stroke="{[CYAN, VIOLET, PINK][i]}" stroke-opacity=".28" stroke-width="1.2" stroke-dasharray="4 7">'
                 f'{anim("stroke-dashoffset", [(0, 0), (1, -110)], 6 + i * 2)}</path>')
    # core
    o.append(f'<circle cx="{CX}" cy="{CY}" r="80" fill="url(#{P}halo)">{anim("r", [(0, 70), (.5, 86), (1, 70)], 3, spline=EASE)}</circle>'
             f'<circle cx="{CX}" cy="{CY}" r="{CORE_R}" fill="url(#{P}core)"/>'
             f'<circle cx="{CX}" cy="{CY}" r="41" fill="none" stroke="{CYAN}" stroke-opacity=".6" stroke-dasharray="3 6">'
             f'{anim_t("rotate", [(0, f"0 {CX} {CY}"), (1, f"360 {CX} {CY}")], 12)}</circle>'
             f'<text x="{CX}" y="{CY + 6}" font-family="MonoB" font-size="18" fill="#ecfeff" text-anchor="middle">&lt;/&gt;</text>')
    for oi, (rx, ry, tilt, lap, names) in enumerate(C.ORBITS):
        for k, n in enumerate(names):
            ph = 2 * math.pi * k / len(names) + [0.3, 1.1, 2.2][oi]
            o.append(_orbit_icon(n, rx, ry, tilt, ph, lap, C.MOONS.get(n, ())))
    o.append(chips)
    o.append("</svg>")
    return "".join(o)

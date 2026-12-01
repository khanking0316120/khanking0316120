from lib import *
import config as C
from character import character
import random

P = "id-"
W, H = 1000, 470
PX, PY = 178, -6  # lanyard pivot


def _wrap(text, fam, size, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if measure(t, fam, size) > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    return lines


def _odometer(value, x0, y, size, col, pid, delay):
    s = f"{value:,}"
    L = size * 1.18
    dw = measure("0", "Anton", size)
    o, cx = [], x0
    for i, ch in enumerate(s):
        if not ch.isdigit():
            o.append(f'<text x="{cx:.1f}" y="{y}" font-family="Anton" font-size="{size}" fill="{col}">{ch}</text>')
            cx += measure(ch, "Anton", size)
            continue
        d = int(ch)
        cid = f"{P}{pid}{i}"
        o.append(f'<clipPath id="{cid}"><rect x="{cx - 1:.1f}" y="{y - size * .95:.1f}" width="{dw + 2:.1f}" height="{size * 1.1:.1f}"/></clipPath>')
        col_txt = "".join(f'<text x="{cx + dw / 2:.1f}" y="{y + k * L:.1f}" font-family="Anton" font-size="{size}" fill="{col}" text-anchor="middle">{k}</text>' for k in range(10))
        a = delay + i * .04
        o.append(f'<g clip-path="url(#{cid})"><g transform="translate(0 {-d * L:.1f})">'
                 f'{anim_t("translate", [(0, "0 0"), (a, "0 0"), (min(a + .5, 1), f"0 {-d * L:.1f}"), (1, f"0 {-d * L:.1f}")], 2.6, repeat=False, freeze=True, spline=EASE)}'
                 f'{col_txt}</g></g>')
        cx += dw
    return "".join(o)


def _badge():
    defs, body = character(P + "c-", "idle", talk=False, cycle=4)
    o = [f"<defs>{defs}</defs>"]
    # straps with printed text
    strap_txt = (" " + C.COMPANY + "  •  ") * 3
    for i, (x1, x2) in enumerate([(150, 170), (206, 186)]):
        pid = f"{P}strap{i}"
        o.append(f'<path id="{pid}" d="M{x1} {PY} L{x2} 128" fill="none"/>'
                 f'<path d="M{x1} {PY} L{x2} 128" stroke="#1e1b4b" stroke-width="20" stroke-linecap="butt"/>'
                 f'<path d="M{x1} {PY} L{x2} 128" stroke="{VIOLET}" stroke-width="20" stroke-opacity=".25" stroke-dasharray="1 3"/>'
                 f'<text font-family="MonoB" font-size="8.5" fill="#c4b5fd" dy="3"><textPath href="#{pid}" xlink:href="#{pid}">{x(strap_txt)}</textPath></text>')
    # clasp
    o.append(f'<path d="M168 120 h20 v14 a10 10 0 0 1 -20 0 z" fill="url(#{P}metal)" stroke="#475569"/>'
             f'<rect x="174" y="138" width="8" height="18" rx="3" fill="url(#{P}metal)" stroke="#475569"/>'
             f'<ellipse cx="178" cy="158" rx="12" ry="6" fill="none" stroke="url(#{P}metal)" stroke-width="3.5"/>')
    # card
    o.append(f'<g><rect x="58" y="150" width="240" height="304" rx="16" fill="url(#{P}card)" stroke="url(#{P}edge)" stroke-width="2"/>'
             f'<rect x="158" y="160" width="40" height="8" rx="4" fill="{BG}" stroke="#334155"/>'
             f'<text x="178" y="190" font-family="PoppinsB" font-size="11" fill="{TXT}" text-anchor="middle" letter-spacing="2.5">{x(C.COMPANY)}</text>'
             f'<text x="178" y="204" class="m" font-size="9" fill="{CYAN}" text-anchor="middle" letter-spacing="2">DEVELOPER ID</text>')
    # portrait
    o.append(f'<rect x="120" y="212" width="116" height="116" rx="12" fill="url(#{P}pbg)"/>'
             f'<g clip-path="url(#{P}portrait)"><g transform="translate(85 216) scale(.46)">{body}</g></g>'
             f'<rect x="120" y="212" width="116" height="116" rx="12" fill="none" stroke="#334155"/>'
             f'<rect x="120" y="212" width="116" height="116" rx="12" fill="none" stroke="{CYAN}" stroke-width="2.6" stroke-linecap="round" '
             f'stroke-dasharray="54 390" filter="url(#{P}glow)">{anim("stroke-dashoffset", [(0, 0), (1, -444)], 3)}</rect>')
    o.append(f'<text x="178" y="358" font-family="Anton" font-size="23" fill="{TXT}" text-anchor="middle" letter-spacing=".5">{x(C.NAME)}</text>'
             f'<text x="178" y="376" font-family="Poppins" font-size="11.5" fill="{MUTED}" text-anchor="middle">{x(C.ROLES[0])}</text>')
    # gold chip + id
    o.append(f'<rect x="78" y="388" width="34" height="26" rx="5" fill="url(#{P}gold)" stroke="#a16207" stroke-width=".8"/>'
             f'<path d="M78 397 h11 v8 h-11 M112 397 h-11 v8 h11 M95 388 v26" stroke="#a16207" stroke-width=".9" fill="none"/>'
             f'<text x="122" y="398" class="m" font-size="9" fill="{DIM}">ID</text>'
             f'<text x="122" y="411" class="m" font-size="11" fill="{TXT}">MDS-0075-FS</text>')
    rnd = random.Random(75)
    bx = 78
    bars = []
    while bx < 276:
        w = rnd.choice([1, 1, 2, 3])
        bars.append(f'<rect x="{bx}" y="422" width="{w}" height="22" fill="#cbd5e1"/>')
        bx += w + rnd.choice([1, 2, 2, 3])
    o.append("".join(bars))
    o.append(f'<g clip-path="url(#{P}cardclip)"><rect x="-60" y="130" width="90" height="340" fill="url(#{P}holo)" transform="skewX(-20)" opacity=".45">'
             f'{anim_t("translate", [(0, "0 0"), (.55, "420 0"), (1, "420 0")], 5)}</rect></g></g>')
    return "".join(o)


def build(data):
    o = [svg_open(W, H, f"{C.NAME} - ID badge and dashboard",
                  "A lanyard ID badge with an anime portrait swings in beside a GitHub stats dashboard.",
                  fonts=("Anton", "Poppins", "PoppinsM", "PoppinsB", "Mono", "MonoB"), extra_css=".m{font-family:Mono}", pid=P)]
    o.append(f"""<defs>
  <linearGradient id="{P}card" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#151b33"/><stop offset="1" stop-color="#090c18"/></linearGradient>
  <linearGradient id="{P}edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset=".5" stop-color="{VIOLET}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
  <linearGradient id="{P}metal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f8fafc"/><stop offset=".45" stop-color="#94a3b8"/><stop offset=".7" stop-color="#e2e8f0"/><stop offset="1" stop-color="#64748b"/></linearGradient>
  <linearGradient id="{P}gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fde68a"/><stop offset=".5" stop-color="#f59e0b"/><stop offset="1" stop-color="#fcd34d"/></linearGradient>
  <linearGradient id="{P}pbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e7490"/><stop offset="1" stop-color="#1e1b4b"/></linearGradient>
  <linearGradient id="{P}holo" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".3" stop-color="{CYAN}" stop-opacity=".5"/><stop offset=".5" stop-color="#f0abfc" stop-opacity=".7"/>
    <stop offset=".7" stop-color="#fde68a" stop-opacity=".5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <linearGradient id="{P}bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0e7490"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
  <clipPath id="{P}portrait"><rect x="120" y="212" width="116" height="116" rx="12"/></clipPath>
  <clipPath id="{P}cardclip"><rect x="58" y="150" width="240" height="304" rx="16"/></clipPath>
  <filter id="{P}glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
</defs>""")
    o.append(f'<rect x="16" y="16" width="{W - 32}" height="{H - 32}" rx="16" fill="{BG}" stroke="{LINE}"/>')

    # badge: drop-in, then damped swing, then idle sway
    damp = [(0, f"0 {PX} {PY}"), (.22, f"0 {PX} {PY}"), (.33, f"9 {PX} {PY}"), (.44, f"-6.5 {PX} {PY}"), (.55, f"4.4 {PX} {PY}"),
            (.65, f"-2.8 {PX} {PY}"), (.74, f"1.6 {PX} {PY}"), (.83, f"-.8 {PX} {PY}"), (.91, f".3 {PX} {PY}"), (1, f"0 {PX} {PY}")]
    o.append(f'<g>{anim_t("translate", [(0, "0 -480"), (.06, "0 -480"), (.3, "0 10"), (.4, "0 0"), (1, "0 0")], 1.8, repeat=False, freeze=True, spline=EASE)}'
             f'<g>{anim_t("rotate", damp, 4.6, repeat=False, freeze=True, spline=".45 0 .55 1")}'
             f'{anim_t("rotate", [(0, f"0 {PX} {PY}"), (.25, f"1.2 {PX} {PY}"), (.75, f"-1.2 {PX} {PY}"), (1, f"0 {PX} {PY}")], 6, spline=".45 0 .55 1", extra=" additive=\"sum\"")}'
             f'{_badge()}</g></g>')

    # dashboard --------------------------------------------------------------
    upd = data.get("updated")
    o.append(f'<text x="340" y="46" class="m" font-size="12" fill="{DIM}">// dev dashboard</text>'
             f'<circle cx="{W - 160}" cy="42" r="4" fill="{GREEN}">{anim("opacity", [(0, 1), (.5, .3), (1, 1)], 1.6)}</circle>'
             f'<text x="{W - 150}" y="46" class="m" font-size="11" fill="{MUTED}">{x("synced " + upd if upd else "awaiting first sync")}</text>')
    kpis = [("Public repos", data.get("public_repos"), CYAN), ("Total stars", data.get("stars"), GOLD),
            ("Followers", data.get("followers"), VIOLET), ("Contributions", data.get("contributions"), PINK)]
    for i, (lbl, val, col) in enumerate(kpis):
        tx = 340 + i * 156
        o.append(f'<rect x="{tx}" y="60" width="144" height="84" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
                 f'<rect x="{tx}" y="60" width="4" height="84" rx="2" fill="{col}"/>'
                 f'<text x="{tx + 18}" y="84" font-family="Poppins" font-size="12" fill="{MUTED}">{lbl}</text>')
        if val is None:
            o.append(f'<text x="{tx + 18}" y="128" font-family="Anton" font-size="34" fill="{DIM}">—</text>')
        else:
            o.append(_odometer(int(val), tx + 18, 128, 34, col, f"k{i}", .15 + i * .08))
    # bar chart
    o.append(f'<rect x="340" y="158" width="420" height="282" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
             f'<text x="358" y="184" font-family="PoppinsM" font-size="14" fill="{TXT}">Most-starred repos</text>')
    top = (data.get("top_repos") or [])[:6]
    if top:
        mx = max(max(r["stars"] for r in top), 1)
        for i, r in enumerate(top):
            y = 206 + i * 37
            name = r["name"] if len(r["name"]) <= 20 else r["name"][:18] + "..."
            bw = max(6, 190 * r["stars"] / mx)
            a = .1 + i * .07
            o.append(f'<text x="358" y="{y + 15}" font-family="Poppins" font-size="12" fill="#cbd5e1">{x(name)}</text>'
                     f'<rect x="512" y="{y + 3}" width="190" height="16" rx="5" fill="#131c30"/>'
                     f'<rect x="512" y="{y + 3}" width="{bw:.1f}" height="16" rx="5" fill="url(#{P}bar)">'
                     f'{anim("width", [(0, 0), (a, 0), (min(a + .45, 1), round(bw, 1)), (1, round(bw, 1))], 2.2, repeat=False, freeze=True, spline=EASE)}</rect>'
                     f'<g>{anim("opacity", [(0, 0), (min(a + .45, 1), 0), (1, 1)], 2.2, repeat=False, freeze=True)}'
                     f'<path transform="translate({522 + bw:.1f} {y + 11}) scale(.62)" d="M0 -9l2.6 5.6 6.1.6-4.6 4 1.3 6-5.4-3.2-5.4 3.2 1.3-6-4.6-4 6.1-.6z" fill="{GOLD}"/>'
                     f'<text x="{532 + bw:.1f}" y="{y + 15.5}" class="m" font-size="11.5" fill="{CYAN}">{r["stars"]}</text></g>')
    else:
        o.append(f'<text x="550" y="300" font-family="Poppins" font-size="13" fill="{MUTED}" text-anchor="middle">Repo chart fills in after the first daily sync</text>'
                 f'<text x="550" y="320" class="m" font-size="11" fill="{DIM}" text-anchor="middle">Actions &gt; profile &gt; Run workflow</text>')
    # now panel
    o.append(f'<rect x="774" y="158" width="194" height="282" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
             f'<text x="792" y="184" font-family="PoppinsM" font-size="14" fill="{TXT}">Now</text>')
    for k in range(4):
        o.append(f'<rect x="{930 + k * 6}" y="174" width="3.5" height="10" rx="1" fill="{GREEN}">'
                 f'{anim("height", [(0, 4), ((k * .23 + .2) % 1, 12), (1, 4)], .9 + k * .15)}'
                 f'{anim("y", [(0, 180), ((k * .23 + .2) % 1, 172), (1, 180)], .9 + k * .15)}</rect>')
    y = 210
    for lbl, val in C.NOW:
        o.append(f'<text x="792" y="{y}" class="m" font-size="10" fill="{CYAN}" letter-spacing="1">{x(lbl.upper())}</text>')
        for ln in _wrap(val, "Poppins", 12.5, 160):
            y += 17
            o.append(f'<text x="792" y="{y}" font-family="Poppins" font-size="12.5" fill="{TXT}">{x(ln)}</text>')
        y += 22
    o.append("</svg>")
    return "".join(o)

from lib import *
import config as C
from character import character

P = "hr-"
W, H = 1000, 420


def _typed(text, x0, y, fam, size, color, dur, t0, t1, hold_end=None, fade=None, pid="", loop=True):
    """Type text between t0..t1 (fractions of dur). Static fallback = fully typed."""
    w = measure(text, fam, size)
    n = len(text)
    pairs = [(0, 0)]
    for i in range(1, n + 1):
        pairs.append((t0 + (t1 - t0) * i / n, round(w * i / n + 1, 1)))
    pairs.append((1, round(w + 40, 1)))
    vals, keys = kt(*pairs)
    clip = (f'<clipPath id="{P}{pid}"><rect x="{x0 - 2}" y="{y - size}" width="{w + 40:.1f}" height="{size * 1.5}">'
            f'<animate attributeName="width" dur="{dur}s" values="{vals}" keyTimes="{keys}" calcMode="discrete" '
            f'{"repeatCount=\"indefinite\"" if loop else "fill=\"freeze\""}/></rect></clipPath>')
    txt = f'<text x="{x0}" y="{y}" font-family="{fam}" font-size="{size}" fill="{color}" clip-path="url(#{P}{pid})">{x(text)}</text>'
    return clip, txt, w


def build(data):
    stars, repos = data.get("stars", 0), data.get("public_repos", 0)
    defs, body = character(P + "c-", "wave", talk=True, cycle=4)
    o = [svg_open(W, H, f"{C.NAME} - animated intro",
                  f"Anime character waving and saying hi. {C.NAME}, {', '.join(C.ROLES)}.",
                  fonts=("Anton", "Poppins", "PoppinsM", "Mono"),
                  extra_css=f".m{{font-family:Mono}}", pid=P)]
    o.append("<defs>")
    o.append(defs)
    o.append(f"""
  <pattern id="{P}grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#7dd3fc" stroke-width=".5" opacity=".07"/></pattern>
  <radialGradient id="{P}glowC"><stop offset="0" stop-color="{CYAN}" stop-opacity=".28"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
  <radialGradient id="{P}glowP"><stop offset="0" stop-color="{PINK}" stop-opacity=".22"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>
  <linearGradient id="{P}name" gradientUnits="userSpaceOnUse" x1="48" y1="0" x2="560" y2="0" spreadMethod="repeat">
    <stop offset="0" stop-color="{CYAN}"/><stop offset=".33" stop-color="{VIOLET}"/><stop offset=".66" stop-color="{PINK}"/><stop offset="1" stop-color="{CYAN}"/>
    {anim_t("translate", [(0, "0 0"), (1, "512 0")], 6, extra=' attributeName="gradientTransform"').replace('attributeName="transform" ', '')}
  </linearGradient>
  <mask id="{P}rise" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
    <rect x="40" y="128" width="560" height="96" fill="#fff">{anim("y", [(0, 224), (.18, 224), (.62, 128), (1, 128)], 1.6, repeat=False, freeze=True, spline=EASE)}</rect>
  </mask>
  <linearGradient id="{P}fadeV" x1="0" y1="0" x2="0" y2="1"><stop offset=".7" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
  <linearGradient id="{P}fadeH" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000"/><stop offset=".14" stop-color="#fff"/><stop offset=".86" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
  <mask id="{P}mV" maskUnits="userSpaceOnUse" x="590" y="28" width="372" height="364"><rect x="590" y="28" width="372" height="364" fill="url(#{P}fadeV)"/></mask>
  <mask id="{P}mH" maskUnits="userSpaceOnUse" x="590" y="28" width="372" height="364"><rect x="590" y="28" width="372" height="364" fill="url(#{P}fadeH)"/></mask>
  <filter id="{P}blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
""")
    # typed lines (clipPaths) built now, text placed later
    hi_clip, hi_txt, hi_w = _typed("Hi there, I'm", 48, 124, "Mono", 22, "#cbd5e1", 1.6, .05, .75, pid="hi", loop=False)
    o.append(hi_clip)
    msgs = [f"Hi! I'm {C.GREETING_NAME}", C.ROLES[0]]
    bub = []
    for i, m in enumerate(msgs):
        mw = measure(m, "Mono", 15)
        # custom timing: message i lives in [i/2, (i+1)/2] of an 8s loop; types over 1.8s, holds, fades
        a, b = i / 2, (i + 1) / 2
        n = len(m)
        pairs = [(0, 0)] if i else []
        if i:
            pairs.append((a, 0))
        for k in range(1, n + 1):
            pairs.append((a + 0.22 * k / n, round(mw * k / n + 1, 1)))
        pairs.append((b, round(mw + 30, 1)))
        if not i:
            pairs = [(0, 0)] + pairs
        if b < 1:
            pairs.append((1, round(mw + 30, 1)))
        vals, keys = kt(*pairs)
        x0 = 785 - mw / 2
        o.append(f'<clipPath id="{P}b{i}"><rect x="{x0 - 2:.1f}" y="48" width="{mw + 30:.1f}" height="26">'
                 f'<animate attributeName="width" dur="8s" values="{vals}" keyTimes="{keys}" calcMode="discrete" repeatCount="indefinite"/></rect></clipPath>')
        op = [(0, 1 if i == 0 else 0), (a, 1 if i == 0 else 0), (a + .001, 1), (b - .06, 1), (b - .02, 0)]
        if b < 1:
            op.append((1, 0))
        else:
            op[-1] = (1, 0)
            op.insert(-1, (b - .06, 1))
        if i == 0:
            op = [(0, 1), (b - .06, 1), (b - .02, 0), (1, 0)]
        else:
            op = [(0, 0), (a, 0), (a + .001, 1), (.94, 1), (.98, 0), (1, 0)]
        base_op = 1 if i == 0 else 0
        bub.append(f'<text x="{x0:.1f}" y="67" class="m" font-size="15" fill="{TXT}" clip-path="url(#{P}b{i})" opacity="{base_op}">'
                   f'{x(m)}{anim("opacity", op, 8)}</text>')
    o.append("</defs>")

    # background ----------------------------------------------------------
    o.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{BG}" stroke="{LINE}"/>')
    o.append(f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="url(#{P}grid)"/>')
    o.append(f'<circle cx="780" cy="230" r="230" fill="url(#{P}glowC)"/><circle cx="120" cy="400" r="200" fill="url(#{P}glowP)"/>')
    import random
    rnd = random.Random(7)
    for i in range(18):
        cx, cy = rnd.randint(30, 970), rnd.randint(20, 400)
        ph = rnd.random()
        r = rnd.choice([1, 1.2, 1.6])
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#bae6fd" opacity=".5">'
                 f'{anim("opacity", [(0, .15), (ph * .8 + .1, .9), (1, .15)], 3 + rnd.random() * 2)}</circle>')

    # left column --------------------------------------------------------
    o.append(f"""
<g>
  <rect x="48" y="44" width="168" height="30" rx="15" fill="#0c2a1c" stroke="{GREEN}" stroke-opacity=".6"/>
  <circle cx="66" cy="59" r="4" fill="{GREEN}"/>
  <circle cx="66" cy="59" r="4" fill="none" stroke="{GREEN}" stroke-width="2">{anim("r", [(0, 4), (1, 11)], 1.6)}{anim("opacity", [(0, .9), (1, 0)], 1.6)}</circle>
  <text x="80" y="64" font-family="PoppinsM" font-size="13" fill="#86efac">open to collabs</text>
</g>
{hi_txt}
<rect x="{48 + hi_w + 4:.1f}" y="106" width="11" height="22" fill="{CYAN}">{anim("opacity", [(0, 1), (.5, 0), (1, 1)], 1, calc="discrete")}</rect>
<g mask="url(#{P}rise)">
  <text x="44" y="206" font-family="Anton" font-size="68" fill="url(#{P}name)" letter-spacing="1">{x(C.NAME)}</text>
</g>
<rect x="48" y="222" width="64" height="3" rx="1.5" fill="{CYAN}"/><rect x="118" y="222" width="18" height="3" rx="1.5" fill="{PINK}"/>
""")
    nR = len(C.ROLES)
    for i, r in enumerate(C.ROLES):
        a, b = i / nR, (i + 1) / nR
        if i == 0:
            op = [(0, 1), (b - .03, 1), (b, 0), (1 - .03, 0), (1, 1)]
            ty = [(0, "0 0"), (b - .03, "0 0"), (b, "0 -10"), (1 - .03, "0 10"), (1, "0 0")]
        else:
            op = [(0, 0), (a, 0), (a + .03, 1), (b - .03, 1), (b, 0), (1, 0)]
            ty = [(0, "0 10"), (a, "0 10"), (a + .03, "0 0"), (b - .03, "0 0"), (b, "0 -10"), (1, "0 -10")]
            if b >= 1:
                op = [(0, 0), (a, 0), (a + .03, 1), (.97, 1), (1, 0)]
                ty = [(0, "0 10"), (a, "0 10"), (a + .03, "0 0"), (.97, "0 0"), (1, "0 -10")]
        o.append(f'<g opacity="{1 if i == 0 else 0}">{anim("opacity", op, 9)}{anim_t("translate", ty, 9)}'
                 f'<text x="48" y="262" class="m" font-size="19" fill="{CYAN}">&gt;</text>'
                 f'<text x="68" y="262" font-family="PoppinsM" font-size="19" fill="{TXT}">{x(r)}</text></g>')
    o.append(f'<text x="48" y="300" font-family="Poppins" font-size="15" fill="{MUTED}">{x(C.PITCH)}</text>')

    # meta row with drawn icons
    meta = [("pin", C.LOCATION), ("org", C.COMPANY), ("star", f"{stars} stars · {repos} repos" if repos else f"{stars} stars")]
    mx = 48
    for kind, label in meta:
        if kind == "pin":
            ic = f'<path d="M{mx + 7} 361 C{mx + 7} 361 {mx + 1} 354 {mx + 1} 349 a6 6 0 0 1 12 0 C{mx + 13} 354 {mx + 7} 361 {mx + 7} 361Z" fill="none" stroke="{PINK}" stroke-width="1.6"/><circle cx="{mx + 7}" cy="349" r="2" fill="{PINK}"/>'
        elif kind == "org":
            ic = f'<rect x="{mx + 1}" y="345" width="12" height="15" rx="1.5" fill="none" stroke="{VIOLET}" stroke-width="1.6"/><path d="M{mx + 4} 349h2M{mx + 8} 349h2M{mx + 4} 353h2M{mx + 8} 353h2M{mx + 6} 360v-3h2v3" stroke="{VIOLET}" stroke-width="1.4"/>'
        else:
            ic = f'<path d="M{mx + 7} 343l2.1 4.6 5 .5-3.8 3.3 1.1 4.9-4.4-2.6-4.4 2.6 1.1-4.9-3.8-3.3 5-.5z" fill="none" stroke="{GOLD}" stroke-width="1.5" stroke-linejoin="round"/>'
        o.append(ic + f'<text x="{mx + 20}" y="358" font-family="Poppins" font-size="14" fill="{TXT}">{x(label)}</text>')
        mx += 20 + measure(label, "Poppins", 14) + 26

    # viewfinder ------------------------------------------------------------
    o.append(f'<g mask="url(#{P}mH)"><g mask="url(#{P}mV)"><g transform="translate(632 98) scale(.72)">{body}</g></g></g>')
    bl = 30
    corners = [(600, 36, 1, 1), (952, 36, -1, 1), (600, 384, 1, -1), (952, 384, -1, -1)]
    for i, (cx, cy, sx, sy) in enumerate(corners):
        d = f"M{cx} {cy + sy * bl} V{cy} H{cx + sx * bl}"
        o.append(f'<path d="{d}" fill="none" stroke="{TXT}" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="{2 * bl}" stroke-dashoffset="0">'
                 f'{anim("stroke-dashoffset", [(0, 2 * bl), (.1 + i * .08, 2 * bl), (.55 + i * .08, 0), (1, 0)], 1.4, repeat=False, freeze=True, spline=EASE)}</path>')
    # speech bubble
    o.append(f'<g><rect x="650" y="42" width="270" height="38" rx="12" fill="#0f172a" stroke="{CYAN}" stroke-opacity=".7"/>'
             f'<path d="M772 79 L784 94 L792 79 Z" fill="#0f172a"/><path d="M772 80 L784 94 L792 80" fill="none" stroke="{CYAN}" stroke-opacity=".7"/>'
             + "".join(bub) + "</g>")
    # REC, filename, scrubber, timecode
    o.append(f'<circle cx="612" cy="352" r="5" fill="#ef4444">{anim("opacity", [(0, 1), (.5, .15), (1, 1)], 1.2, calc="discrete")}</circle>'
             f'<text x="624" y="356" class="m" font-size="12" fill="#fca5a5">REC</text>'
             f'<text x="942" y="356" class="m" font-size="11" fill="{MUTED}" text-anchor="end">massab_intro.svg</text>'
             f'<rect x="612" y="368" width="330" height="3" rx="1.5" fill="#1e293b"/>'
             f'<rect x="612" y="368" width="330" height="3" rx="1.5" fill="{CYAN}">{anim("width", [(0, 0), (1, 330)], 4)}</rect>'
             f'<circle cx="942" cy="369.5" r="4.5" fill="#fff">{anim("cx", [(0, 612), (1, 942)], 4)}</circle>')
    for s in range(4):
        vals = ";".join("1" if j == s else "0" for j in range(4))
        o.append(f'<text x="680" y="356" class="m" font-size="11" fill="{MUTED}" opacity="{1 if s == 3 else 0}">00:0{s} / 00:04'
                 f'<animate attributeName="opacity" dur="4s" values="{vals}" keyTimes="0;.25;.5;.75" calcMode="discrete" repeatCount="indefinite"/></text>')
    o.append("</svg>")
    return "".join(o)

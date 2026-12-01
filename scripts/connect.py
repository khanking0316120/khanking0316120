from lib import *
import config as C
from character import character

P = "cn-"
W, H = 1000, 380


def _globe(cx, cy, col):
    return (f'<g fill="none" stroke="{col}" stroke-width="1.8"><circle cx="{cx}" cy="{cy}" r="10"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="4.5" ry="10"/><path d="M{cx - 10} {cy} h20 M{cx - 8.5} {cy - 5} h17 M{cx - 8.5} {cy + 5} h17"/></g>')


def _person(cx, cy, col):
    return (f'<rect x="{cx - 11}" y="{cy - 11}" width="22" height="22" rx="4" fill="{col}"/>'
            f'<circle cx="{cx}" cy="{cy - 3}" r="4" fill="#fff"/><path d="M{cx - 7} {cy + 8} q7 -9 14 0" fill="#fff"/>')


def build(data):
    user = data.get("user") or ""
    defs, body = character(P + "c-", "point", talk=True, cycle=4)
    o = [svg_open(W, H, "Connect with me",
                  "Anime character pointing at link cards: GitHub, LinkedIn, email and website.",
                  fonts=("Poppins", "PoppinsM", "Mono"), extra_css=".m{font-family:Mono}", pid=P)]
    o.append(f"""<defs>{defs}
  <linearGradient id="{P}fade" x1="0" y1="0" x2="0" y2="1"><stop offset=".78" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
  <mask id="{P}m" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect x="0" y="0" width="{W}" height="{H - 18}" fill="url(#{P}fade)"/></mask>
  <radialGradient id="{P}glow"><stop offset="0" stop-color="{CYAN}" stop-opacity=".25"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
  <filter id="{P}blur" x="-10%" y="-30%" width="120%" height="160%"><feGaussianBlur stdDeviation="4"/></filter>
</defs>""")
    o.append(f'<rect x="16" y="16" width="{W - 32}" height="{H - 32}" rx="16" fill="{BG}" stroke="{LINE}"/>'
             f'<circle cx="190" cy="220" r="190" fill="url(#{P}glow)"/>')
    o.append(f'<g mask="url(#{P}m)"><g transform="translate(16 40) scale(.72)">{body}</g></g>')
    # bubble
    o.append(f'<rect x="232" y="34" width="140" height="34" rx="12" fill="#0f172a" stroke="{PINK}" stroke-opacity=".8"/>'
             f'<path d="M246 67 L238 80 L258 67" fill="#0f172a" stroke="{PINK}" stroke-opacity=".8"/><rect x="244" y="62" width="16" height="5" fill="#0f172a"/>'
             f'<text x="302" y="56" font-family="PoppinsM" font-size="14" fill="{TXT}" text-anchor="middle">Let\'s connect!</text>')
    cards = [
        ("github", "GitHub", f"github.com/{user}" if user else "Follow my repos"),
        ("linkedin", "LinkedIn", C.LINKEDIN_LABEL),
        ("gmail", "Email", C.EMAIL),
        ("web", "Website", C.WEBSITE),
    ]
    n = len(cards)
    cyc = 8
    for i, (ic, title, handle) in enumerate(cards):
        y = 40 + i * 76
        col = {"github": "#f0f6fc", "linkedin": "#0A66C2", "gmail": "#EA4335", "web": CYAN}[ic]
        a = .1 + i * .1
        hl0, hl1 = i / n, (i + 1) / n
        glow = [(0, 0), (hl0, 0), ((hl0 + hl1) / 2, .8), (hl1, 0), (1, 0)] if i else [(0, 0), (.125, .8), (.25, 0), (1, 0)]
        o.append(f'<g>{anim("opacity", [(0, 0), (a, 0), (a + .25, 1), (1, 1)], 1.6, repeat=False, freeze=True)}'
                 f'{anim_t("translate", [(0, "40 0"), (a, "40 0"), (a + .3, "0 0"), (1, "0 0")], 1.6, repeat=False, freeze=True, spline=EASE)}'
                 f'<rect x="410" y="{y}" width="552" height="62" rx="14" fill="none" stroke="{CYAN}" stroke-width="3" filter="url(#{P}blur)" opacity="0">{anim("opacity", glow, cyc)}</rect>'
                 f'<rect x="410" y="{y}" width="552" height="62" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
                 f'<rect x="424" y="{y + 10}" width="42" height="42" rx="11" fill="#0b1020" stroke="#26324a"/>')
        if ic == "web":
            o.append(_globe(445, y + 31, col))
        elif ic == "linkedin":
            o.append(_person(445, y + 31, col))
        else:
            o.append(icon(ic, 445, y + 31, 22, col))
        o.append(f'<text x="482" y="{y + 27}" font-family="PoppinsM" font-size="16" fill="{TXT}">{title}</text>'
                 f'<text x="482" y="{y + 46}" class="m" font-size="12.5" fill="{MUTED}">{x(handle)}</text>'
                 f'<g>{anim_t("translate", [(0, "0 0"), (.1 + i * .2, "0 0"), (.2 + i * .2, "7 0"), (.3 + i * .2, "0 0"), (1, "0 0")], 3, spline=EASE)}'
                 f'<circle cx="930" cy="{y + 31}" r="15" fill="#111a2e"/>'
                 f'<path d="M923 {y + 31} h13 M931 {y + 25} l6 6 -6 6" stroke="{CYAN}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
    o.append("</svg>")
    return "".join(o)

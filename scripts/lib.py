"""Shared helpers: config, fonts (base64), text measuring, icons, SMIL snippets."""
import base64, json, math, os
from functools import lru_cache
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT_DIR = os.path.join(ROOT, "assets", "fonts")

FONTS = {  # family name -> file
    "Anton": "anton.woff",
    "Poppins": "poppins.woff",
    "PoppinsM": "poppins-medium.woff",
    "PoppinsB": "poppins-bold.woff",
    "Mono": "mono.woff",
    "MonoB": "mono-bold.woff",
}

BG, PANEL, LINE = "#0b0f1a", "#0f1524", "#1e2a3f"
CYAN, VIOLET, PINK, GREEN, GOLD = "#22d3ee", "#a78bfa", "#ec4899", "#22c55e", "#fbbf24"
TXT, MUTED, DIM = "#e2e8f0", "#94a3b8", "#64748b"


def x(s):
    return escape(str(s))


def font_css(*families):
    out = []
    for fam in families:
        with open(os.path.join(FONT_DIR, FONTS[fam]), "rb") as f:
            b = base64.b64encode(f.read()).decode()
        out.append(f"@font-face{{font-family:'{fam}';src:url(data:font/woff;base64,{b}) format('woff');}}")
    return "".join(out)


@lru_cache(None)
def _font(fam):
    from fontTools.ttLib import TTFont
    f = TTFont(os.path.join(FONT_DIR, FONTS[fam]))
    return f["head"].unitsPerEm, f.getBestCmap(), f["hmtx"].metrics


def measure(text, fam, size):
    upm, cmap, hmtx = _font(fam)
    w = 0
    for ch in text:
        g = cmap.get(ord(ch))
        w += hmtx[g][0] if g else upm * 0.5
    return w * size / upm


@lru_cache(None)
def _icons():
    with open(os.path.join(HERE, "icons.json")) as f:
        return json.load(f)


BRAND = {
    "react": "#61DAFB", "nodedotjs": "#5FA04E", "flutter": "#47C5FB", "dart": "#2CB7F6",
    "firebase": "#FFCA28", "mongodb": "#47A248", "mysql": "#5B9BD5", "javascript": "#F7DF1E",
    "typescript": "#3178C6", "html5": "#E34F26", "css": "#3d8be0", "tailwindcss": "#38BDF8",
    "dotnet": "#9b7cf0", "git": "#F05032", "github": "#f0f6fc", "android": "#3DDC84",
    "postman": "#FF6C37", "gmail": "#EA4335", "whatsapp": "#25D366", "googlegemini": "#8E75B2",
    "figma": "#F24E1E", "claude": "#D97757", "nextdotjs": "#ffffff", "supabase": "#3FCF8E",
    "express": "#ffffff", "kotlin": "#7F52FF", "cplusplus": "#00599C", "vercel": "#ffffff",
}


def icon(name, cx, cy, size, color=None):
    """Simple Icons glyph (24x24 grid) centred at cx,cy."""
    s = size / 24
    col = color or BRAND.get(name, "#fff")
    return (f'<path transform="translate({cx - size / 2:.2f} {cy - size / 2:.2f}) scale({s:.4f})" '
            f'd="{_icons()[name]}" fill="{col}"/>')


def svg_open(w, h, title, desc, fonts=(), extra_css="", pid="svg-"):
    css = font_css(*fonts) + extra_css
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="{pid}title {pid}desc">'
            f'<title id="{pid}title">{x(title)}</title><desc id="{pid}desc">{x(desc)}</desc>'
            f'<style>{css}</style>')


def kt(*pairs):
    """keyTimes/values helper: kt((0,'a'),(0.5,'b'),(1,'c')) -> (values, keyTimes)"""
    return ";".join(str(v) for _, v in pairs), ";".join(f"{t:.4f}".rstrip("0").rstrip(".") if t not in (0, 1) else str(int(t)) for t, _ in pairs)


def anim(attr, pairs, dur, repeat=True, calc=None, spline=None, freeze=False, tag="animate", extra=""):
    v, k = kt(*pairs)
    r = ' repeatCount="indefinite"' if repeat else ""
    f = ' fill="freeze"' if freeze else ""
    c = f' calcMode="{calc}"' if calc else ""
    sp = ""
    if spline:
        c = ' calcMode="spline"'
        sp = f' keySplines="{";".join([spline] * (len(pairs) - 1))}"'
    return f'<{tag} attributeName="{attr}" dur="{dur}s" values="{v}" keyTimes="{k}"{r}{f}{c}{sp}{extra}/>'


def anim_t(kind, pairs, dur, **kw):
    return anim("transform", pairs, dur, tag="animateTransform", extra=f' type="{kind}"' + kw.pop("extra", ""), **kw)


EASE = ".4 0 .2 1"


def ellipse_points(cx, cy, rx, ry, tilt_deg, phase, n=96):
    t = math.radians(tilt_deg)
    pts = []
    for i in range(n + 1):
        a = phase + 2 * math.pi * i / n
        ex, ey = rx * math.cos(a), ry * math.sin(a)
        pts.append((cx + ex * math.cos(t) - ey * math.sin(t), cy + ex * math.sin(t) + ey * math.cos(t)))
    return pts


def load_data():
    p = os.path.join(ROOT, "assets", "data.json")
    if os.path.exists(p):
        with open(p) as f:
            return json.load(f)
    return {}

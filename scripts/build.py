"""Generate every profile SVG into assets/.  Usage:
   python scripts/build.py           # uses assets/data.json if present, else config.FALLBACK
   python scripts/build.py --live    # first refreshes assets/data.json from the GitHub API
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import config as C
from lib import ROOT, load_data

OUT = os.path.join(ROOT, "assets")


def main():
    if "--live" in sys.argv:
        import fetch
        fetch.refresh(os.path.join(OUT, "data.json"))
    data = dict(C.FALLBACK)
    data.update(load_data())
    import hero, about, stack, dashboard, connect
    for name, mod in [("hero", hero), ("about-life", about), ("stack", stack),
                      ("id-dashboard", dashboard), ("connect", connect)]:
        if "--only" in sys.argv and name not in sys.argv:
            continue
        svg = mod.build(data)
        with open(os.path.join(OUT, f"{name}.svg"), "w") as f:
            f.write(svg)
        print(f"{name}.svg  {len(svg) / 1024:.0f} KB")


if __name__ == "__main__":
    main()

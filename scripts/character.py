"""Original anime character ("Massab", game-style hero) drawn as layered,
cel-shaded SVG. Coordinates live in a 400 x 460 box. All ids are prefixed so
several copies can sit in one file without clashing.

pose: "wave"  - right hand raised, waving (hero)
      "point" - left arm stretched out, index finger pointing right (connect)
      "idle"  - both arms down (portrait / badge)
"""

SKIN, SKIN_SH, SKIN_DEEP = "#f7d6bd", "#e9b096", "#d58f78"
HAIR, HAIR_SH, HAIR_HI = "#161b33", "#0b0e1e", "#3a4c8f"
CYAN, PINK = "#22d3ee", "#ec4899"
JACKET, JACKET_SH, JACKET_HI = "#141826", "#0b0d16", "#2a3150"
LINE = "#2a1a1f"


def _defs(p):
    return f"""
  <radialGradient id="{p}skin" cx="38%" cy="35%" r="75%">
    <stop offset="0" stop-color="#fde6d4"/><stop offset=".55" stop-color="{SKIN}"/><stop offset="1" stop-color="{SKIN_SH}"/>
  </radialGradient>
  <linearGradient id="{p}hair" x1="0" y1="0" x2=".9" y2="1">
    <stop offset="0" stop-color="#26305a"/><stop offset=".45" stop-color="{HAIR}"/><stop offset="1" stop-color="{HAIR_SH}"/>
  </linearGradient>
  <linearGradient id="{p}iris" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#083344"/><stop offset=".45" stop-color="#0e7490"/><stop offset=".85" stop-color="{CYAN}"/><stop offset="1" stop-color="#a5f3fc"/>
  </linearGradient>
  <linearGradient id="{p}jacket" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{JACKET_HI}"/><stop offset=".35" stop-color="{JACKET}"/><stop offset="1" stop-color="{JACKET_SH}"/>
  </linearGradient>
  <linearGradient id="{p}sleeve" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{JACKET_SH}"/><stop offset=".5" stop-color="#1d2338"/><stop offset="1" stop-color="{JACKET_SH}"/>
  </linearGradient>
  <filter id="{p}glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="{p}soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter>
  <clipPath id="{p}face"><path d="{FACE}"/></clipPath>
  <clipPath id="{p}eyeL"><path d="{EYE_WHITE}"/></clipPath>
"""


FACE = "M134 100 L134 158 C134 196 152 220 176 238 Q200 254 224 238 C248 220 266 196 266 158 L266 100 Z"
EYE_WHITE = "M151 170 Q166 152 193 161 L194 178 Q175 189 156 181 Z"

BACK_HAIR = ("M124 222 Q108 190 112 152 Q90 140 84 120 Q100 122 110 112 Q86 92 84 70 Q104 82 118 80 "
             "Q108 52 122 30 Q134 48 150 52 Q150 22 172 8 Q178 30 192 36 Q204 6 228 0 Q224 26 232 36 "
             "Q252 14 280 14 Q266 36 266 54 Q292 48 316 58 Q298 70 290 84 Q312 92 322 112 Q304 116 292 120 "
             "Q312 136 314 150 Q298 150 288 152 Q292 190 276 222 Q240 196 200 194 Q160 196 124 222 Z")

BANGS = ("M124 176 Q122 140 136 112 Q140 132 152 152 Q154 130 164 114 Q170 134 182 148 Q184 128 192 112 "
         "Q196 136 203 160 Q208 134 214 114 Q222 132 230 146 Q234 128 242 112 Q250 132 258 150 "
         "Q262 132 264 112 Q280 140 276 176 Q290 150 288 112 Q284 64 240 48 Q200 34 160 48 Q116 64 112 112 Q110 150 124 176 Z")


def _eye(p, cx_mirror=False):
    t = ' transform="translate(400 0) scale(-1 1)"' if cx_mirror else ""
    return f"""<g{t}>
      <path d="{EYE_WHITE}" fill="#fbfdff"/>
      <g clip-path="url(#{p}eyeL)">
        <path d="M151 160 Q170 150 194 160 L194 166 Q170 158 151 168 Z" fill="#c7d2e8" opacity=".8"/>
        <ellipse cx="175" cy="171" rx="11.5" ry="14.5" fill="url(#{p}iris)"/>
        <ellipse cx="175" cy="171" rx="11.5" ry="14.5" fill="none" stroke="#062a36" stroke-width="1.4"/>
        <ellipse cx="175" cy="170" rx="5" ry="7.5" fill="#04121c"/>
        <path d="M165 176 Q175 186 185 176" stroke="#67e8f9" stroke-width="1.6" fill="none" opacity=".8"/>
      </g>
      <path d="M148 168 Q166 146 196 156 L198 163 Q176 152 152 172 Z" fill="#10131f"/>
      <path d="M194 157 L203 153 L198 163 Z" fill="#10131f"/>
      <path d="M158 183 Q175 189 189 180" stroke="#8a4b45" stroke-width="1.3" fill="none" stroke-linecap="round"/>
    </g>"""


def _hand_open(p):
    # open palm facing viewer, wrist at (0,0), fingers pointing up (-y)
    return f"""
      <path d="M-15 -4 Q-18 -24 -14 -34 L14 -34 Q18 -22 15 -4 Q0 6 -15 -4 Z" fill="url(#{p}skin)"/>
      <rect x="-15" y="-60" width="8" height="30" rx="4" fill="{SKIN}" transform="rotate(-8 -11 -34)"/>
      <rect x="-6" y="-66" width="8" height="34" rx="4" fill="{SKIN}"/>
      <rect x="3" y="-63" width="8" height="31" rx="4" fill="{SKIN}" transform="rotate(5 7 -34)"/>
      <rect x="11" y="-53" width="7" height="24" rx="3.5" fill="{SKIN}" transform="rotate(14 14 -32)"/>
      <path d="M-14 -16 Q-30 -24 -32 -36 Q-26 -40 -20 -32 Q-16 -26 -10 -24" fill="{SKIN}" stroke="{SKIN_SH}" stroke-width="1"/>
      <path d="M-6 -30 L-6 -60 M3 -30 L4 -58 M11 -30 L13 -50" stroke="{SKIN_SH}" stroke-width="1" opacity=".7"/>
      <path d="M-12 -14 Q0 -8 12 -16" stroke="{SKIN_DEEP}" stroke-width="1.2" fill="none" opacity=".6"/>
      <rect x="-19" y="-6" width="38" height="12" rx="4" fill="{JACKET}"/>
      <rect x="-19" y="-6" width="38" height="3" rx="1.5" fill="{CYAN}" filter="url(#{p}glow)"/>"""


def _hand_point(p):
    # fist with index finger pointing +x, wrist at (0,0)
    return f"""
      <path d="M2 -14 Q22 -18 30 -10 Q34 2 28 12 Q14 18 2 12 Z" fill="url(#{p}skin)"/>
      <rect x="24" y="-14" width="34" height="9" rx="4.5" fill="{SKIN}"/>
      <path d="M30 -5 Q34 0 30 4 M28 4 Q32 8 27 12" stroke="{SKIN_SH}" stroke-width="1.4" fill="none"/>
      <path d="M12 -14 Q20 -24 30 -18" stroke="{SKIN}" stroke-width="7" stroke-linecap="round" fill="none"/>
      <rect x="-10" y="-17" width="14" height="34" rx="4" fill="{JACKET}"/>
      <rect x="1" y="-17" width="3" height="34" rx="1.5" fill="{CYAN}" filter="url(#{p}glow)"/>"""


BANGS_EDGE = BANGS.split(" Q290 150")[0]


def character(p="ch-", pose="wave", talk=True, cycle=4.0):
    """Return (defs, body) strings. body is a <g> in 400x460 space."""
    d = _defs(p).replace("{FACE}", FACE).replace("{EYE_WHITE}", EYE_WHITE)
    c = cycle
    # blink twice per cycle-ish, mouth talks on loop
    blink = (f'<animateTransform attributeName="transform" type="scale" dur="{c}s" repeatCount="indefinite" '
             f'values="1 1;1 1;1 .08;1 1;1 1" keyTimes="0;.62;.66;.70;1"/>')
    mouth_closed = "M186 221 Q200 228 214 220 Q200 228 186 221 Z"
    mouth_open = "M186 220 Q200 238 214 219 Q200 225 186 220 Z"
    mouth_anim = ""
    if talk:
        mouth_anim = (f'<animate attributeName="d" dur="{c}s" repeatCount="indefinite" '
                      f'values="{mouth_closed};{mouth_open};{mouth_closed};{mouth_open};{mouth_closed};{mouth_open};{mouth_closed};{mouth_closed}" '
                      f'keyTimes="0;.08;.16;.24;.32;.40;.48;1"/>')

    # arms -------------------------------------------------------------
    arm_back = arm_front = ""
    if pose == "wave":
        wave = (f'<animateTransform attributeName="transform" type="rotate" dur="{c}s" repeatCount="indefinite" '
                f'values="0 74 372;-14 74 372;6 74 372;-14 74 372;6 74 372;0 74 372;0 74 372" '
                f'keyTimes="0;.12;.24;.36;.48;.6;1" calcMode="spline" '
                f'keySplines=".4 0 .6 1;.4 0 .6 1;.4 0 .6 1;.4 0 .6 1;.4 0 .6 1;0 0 1 1"/>')
        arm_front = f"""
    <path d="M122 318 Q92 340 74 372" stroke="#151a2b" stroke-width="44" stroke-linecap="round" fill="none"/>
    <g>{wave}
      <path d="M74 372 Q64 320 62 272" stroke="#1b2136" stroke-width="38" stroke-linecap="round" fill="none"/>
      <path d="M58 360 Q50 318 48 280" stroke="{JACKET_HI}" stroke-width="4" stroke-linecap="round" fill="none" opacity=".7"/>
      <g transform="translate(62 262)">{_hand_open(p)}</g>
    </g>"""
        arm_back = f"""<path d="M280 318 Q300 360 302 470" stroke="url(#{p}sleeve)" stroke-width="44" stroke-linecap="round" fill="none"/>"""
    elif pose == "point":
        bob = (f'<animateTransform attributeName="transform" type="translate" dur="1.6s" repeatCount="indefinite" '
               f'values="0 0;6 -1;0 0" keyTimes="0;.5;1" calcMode="spline" keySplines=".4 0 .6 1;.4 0 .6 1"/>')
        arm_back = f"""<path d="M120 318 Q100 360 98 470" stroke="url(#{p}sleeve)" stroke-width="44" stroke-linecap="round" fill="none"/>"""
        arm_front = f"""
    <g>{bob}
      <path d="M280 316 Q318 330 340 316 L380 300" stroke="#181d30" stroke-width="40" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
      <path d="M300 306 L376 292" stroke="{JACKET_HI}" stroke-width="3" stroke-linecap="round" opacity=".7"/>
      <g transform="translate(392 300) rotate(-12)">{_hand_point(p)}</g>
    </g>"""
    else:
        arm_back = (f'<path d="M120 318 Q100 360 98 470" stroke="url(#{p}sleeve)" stroke-width="44" stroke-linecap="round" fill="none"/>'
                    f'<path d="M280 318 Q300 360 302 470" stroke="url(#{p}sleeve)" stroke-width="44" stroke-linecap="round" fill="none"/>')

    breathe = (f'<animateTransform attributeName="transform" type="translate" dur="{c}s" repeatCount="indefinite" '
               f'values="0 0;0 -3;0 0" keyTimes="0;.5;1" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1"/>')
    head_tilt = (f'<animateTransform attributeName="transform" type="rotate" dur="{c}s" repeatCount="indefinite" '
                 f'values="0 200 250;-2.5 200 250;0 200 250;1.5 200 250;0 200 250" keyTimes="0;.2;.5;.75;1" '
                 f'calcMode="spline" keySplines=".4 0 .6 1;.4 0 .6 1;.4 0 .6 1;.4 0 .6 1"/>')

    BANGS_EDGE_ = BANGS_EDGE
    body = f"""
<g>{breathe}
  <ellipse cx="200" cy="300" rx="150" ry="150" fill="{CYAN}" opacity=".10" filter="url(#{p}soft)"/>
  {arm_back}
  <!-- torso -->
  <path d="M112 306 Q132 278 178 268 L200 300 L222 268 Q268 278 288 306 Q310 322 314 372 L322 470 L78 470 L86 372 Q90 322 112 306 Z" fill="url(#{p}jacket)"/>
  <path d="M182 268 L200 330 L218 268 Z" fill="#1f2638"/>
  <path d="M190 300 L194 296 M206 296 L210 300 M198 306 L202 292" stroke="{CYAN}" stroke-width="1.6" opacity=".8"/>
  <path d="M170 246 L156 258 L160 300 L200 340 L184 280 Z" fill="#1b2135" stroke="#05060f" stroke-width="1.2"/>
  <path d="M230 246 L244 258 L240 300 L200 340 L216 280 Z" fill="#11152a" stroke="#05060f" stroke-width="1.2"/>
  <path d="M156 258 L160 300 L200 340 L240 300 L244 258" stroke="{CYAN}" stroke-width="2.2" fill="none" filter="url(#{p}glow)"/>
  <path d="M200 340 L200 470" stroke="{CYAN}" stroke-width="1.6" opacity=".55"/>
  <path d="M120 330 Q132 380 128 470 M280 330 Q268 380 272 470" stroke="#0a0c14" stroke-width="3" fill="none" opacity=".7"/>
  <path d="M236 380 L282 380 L282 404 L236 404 Z" fill="#0d1020" stroke="{PINK}" stroke-width="1" opacity=".9"/>
  <path d="M244 392 L252 386 M244 392 L252 398 M258 398 L264 386 M270 386 L278 392 L270 398" stroke="{PINK}" stroke-width="1.6" fill="none"/>
  <!-- neck + headphones -->
  <path d="M178 222 L178 272 Q200 288 222 272 L222 222 Z" fill="{SKIN_SH}" stroke="#b9765f" stroke-width="1.2"/>
  <path d="M178 236 Q200 264 222 236 L222 222 L178 222 Z" fill="{SKIN_DEEP}" opacity=".55"/>
  <path d="M148 282 Q200 312 252 282" stroke="#0f1424" stroke-width="8" fill="none" stroke-linecap="round"/>
  <ellipse cx="148" cy="282" rx="15" ry="19" fill="#0f1424"/><ellipse cx="148" cy="282" rx="9" ry="12" fill="none" stroke="{CYAN}" stroke-width="2.4" filter="url(#{p}glow)"/>
  <ellipse cx="252" cy="282" rx="15" ry="19" fill="#0f1424"/><ellipse cx="252" cy="282" rx="9" ry="12" fill="none" stroke="{CYAN}" stroke-width="2.4" filter="url(#{p}glow)"/>
  <!-- head -->
  <g>{head_tilt}
    <path d="{BACK_HAIR}" fill="url(#{p}hair)" stroke="#05060f" stroke-width="2" stroke-linejoin="round"/>
    <ellipse cx="133" cy="180" rx="10" ry="17" fill="{SKIN_SH}"/><ellipse cx="135" cy="181" rx="5" ry="10" fill="{SKIN_DEEP}" opacity=".5"/>
    <ellipse cx="267" cy="180" rx="10" ry="17" fill="{SKIN_SH}"/><ellipse cx="265" cy="181" rx="5" ry="10" fill="{SKIN_DEEP}" opacity=".5"/>
    <path d="{FACE}" fill="url(#{p}skin)" stroke="#b9765f" stroke-width="1.6"/>
    <g clip-path="url(#{p}face)">
      <path d="M250 120 Q268 170 248 214 Q236 232 214 244 L280 260 L280 110 Z" fill="{SKIN_SH}" opacity=".75"/>
      <path d="{BANGS}" fill="{SKIN_DEEP}" opacity=".55" transform="translate(3 10)"/>
      <path d="M262 150 Q262 196 228 236" stroke="#ffe9da" stroke-width="2" fill="none" opacity=".6"/>
    </g>
    <ellipse cx="160" cy="200" rx="13" ry="5" fill="#f58f8f" opacity=".35"/>
    <ellipse cx="240" cy="200" rx="13" ry="5" fill="#f58f8f" opacity=".35"/>
    <path d="M151 141 Q170 130 193 137" stroke="{HAIR}" stroke-width="4.5" fill="none" stroke-linecap="round"/>
    <path d="M249 141 Q230 130 207 137" stroke="{HAIR}" stroke-width="4.5" fill="none" stroke-linecap="round"/>
    <g transform="translate(200 172)"><g>{blink}<g transform="translate(-200 -172)">
      {_eye(p)}
      {_eye(p, True)}
      <circle cx="169" cy="164" r="3.8" fill="#fff"/><circle cx="181" cy="178" r="1.7" fill="#fff"/>
      <circle cx="225" cy="164" r="3.8" fill="#fff"/><circle cx="237" cy="178" r="1.7" fill="#fff"/>
    </g></g></g>
    <path d="M199 192 Q204 202 198 206" stroke="{SKIN_DEEP}" stroke-width="1.6" fill="none" stroke-linecap="round"/>
    <path d="{mouth_closed}" fill="#7a2c34" stroke="{LINE}" stroke-width="1.8" stroke-linejoin="round">{mouth_anim}</path>
    <path d="{BANGS}" fill="url(#{p}hair)"/>
    <path d="{BANGS_EDGE_}" fill="none" stroke="#05060f" stroke-width="1.8" stroke-linejoin="round"/>
    <path d="M140 88 L150 80 L156 90 L168 76 L174 88 L188 72 L194 86 L208 70 L214 84 L228 72 L232 86 L246 78 L250 90 L258 86 L254 94 L246 88 L234 96 L226 84 L214 94 L206 80 L194 94 L186 82 L174 96 L166 86 L156 98 L150 90 Z" fill="{HAIR_HI}" opacity=".75"/>
    <path d="M276 222 Q292 190 288 152 Q298 150 314 150 Q312 136 292 120 Q304 116 322 112 Q312 92 290 84 Q298 70 316 58" stroke="{CYAN}" stroke-width="2.2" fill="none" stroke-linejoin="round" opacity=".9" filter="url(#{p}glow)"/>
    <path d="M124 176 Q122 140 136 112" stroke="#5b6cb3" stroke-width="1.5" fill="none" opacity=".6"/>
  </g>
  {arm_front}
</g>"""
    return d, body


if __name__ == "__main__":
    import sys
    pose = sys.argv[1] if len(sys.argv) > 1 else "wave"
    defs, body = character("t-", pose)
    print(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 440 470" width="440" height="470">'
          f'<rect width="440" height="470" fill="#0d1117"/><defs>{defs}</defs>{body}</svg>')

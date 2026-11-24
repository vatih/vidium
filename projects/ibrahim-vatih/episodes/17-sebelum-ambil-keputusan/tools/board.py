"""Shared infinite-canvas engine for @vatih episodes (taken from episode 09): timing lookup, tweens, typing, panels, camera, SFX and the writers.
build.py does `from board import *`, places panels and HUD, moves the camera, then calls write(extra_css)."""
import json
import os
import re
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "tools/timing.json").read_text(encoding="utf-8"))
TOTAL = T["total"]
ANIM = 1 / 1.2  # every tween runs 1.2x faster, matching the sped-up VO
WIDE = os.environ.get("WIDE") == "1"   # WIDE=1: 16:9 YouTube version, written to youtube/
W, H = (1920, 1080) if WIDE else (1080, 1920)
OUT = ROOT / "youtube" if WIDE else ROOT

INK, CREAM, PAPER = "#2b2118", "#f3ead2", "#fdf9da"
ORANGE, RUST, YELLOW = "#ff7a1a", "#d4560a", "#ffc83d"
RED, GREEN, BLUE, GREY = "#d93a26", "#3fa66b", "#3b6fb6", "#b9ab8c"
SOFTGREEN, SOFTRED = "#cfe8d6", "#f6cfc6"
ROAD = "#d9c99c"
JALUR = {}


# ------------------------------------------------------------------ timing
def w(n, word, occ=1):
    """Global start of the occ-th word in line n that starts with `word` (case-insensitive, punctuation stripped)."""
    k = 0
    for x in T["lines"][n - 1]["words"]:
        if x["w"].lower().strip(",.?!:").startswith(word.lower()):
            k += 1
            if k == occ:
                return x["start"]
    raise KeyError(f"{word!r} #{occ} not in line {n}")


def ls(n):
    return T["lines"][n - 1]["start"]


# ------------------------------------------------------------------ markup + tweens
WORLD, HUD, JS, SFX = [], [], [], []


def tw(sel, frm, to, t, dur=0.4, ease="power3.out"):
    to = dict(to, duration=round(dur * ANIM, 3), ease=ease)
    JS.append(f"tl.fromTo({json.dumps(sel)}, {json.dumps(frm)}, {json.dumps(to)}, {round(max(0, t), 3)});")


def to(sel, props, t, dur=0.4, ease="power2.inOut"):
    """tl.to (no immediate render): for a second move of an element that already has a fromTo."""
    props = dict(props, duration=round(dur * ANIM, 3), ease=ease)
    JS.append(f"tl.to({json.dumps(sel)}, {json.dumps(props)}, {round(max(0, t), 3)});")


def pop(sel, t, dur=0.45, s=2.2):
    tw(sel, {"scale": 0, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1}, t, dur, f"back.out({s})")


def rise(sel, t, dy=40, dur=0.4):
    tw(sel, {"opacity": 0, "y": dy}, {"opacity": 1, "y": 0}, t, dur)


def drop(sel, t):
    tw(sel, {"opacity": 0, "y": -80}, {"opacity": 1, "y": 0}, t, 0.45, "bounce.out")


def fade(sel, t, dur=0.35):
    tw(sel, {"opacity": 0}, {"opacity": 1}, t, dur, "power1.out")


def grow_y(sel, t, dur=0.6):
    tw(sel, {"scaleY": 0, "transformOrigin": "50% 100%"}, {"scaleY": 1}, t, dur, "power2.out")


def grow_x(sel, t, dur=0.6):
    tw(sel, {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 1}, t, dur, "power2.out")


def stamp(sel, t, rot=-8):
    tw(sel, {"scale": 2.4, "opacity": 0, "rotation": rot - 10, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "rotation": rot}, t, 0.35, "power4.out")


def type_on(sel, t, n_chars):
    """Typewriter: reveal left to right in one step per character (search bars)."""
    tw(sel, {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, t, 0.045 * n_chars / ANIM, f"steps({n_chars})")


def sfx(t, f, v=0.35, d=None):
    if any(abs(x[0] - round(t, 2)) < 0.05 and x[1] == f for x in SFX):
        return
    SFX.append((round(max(0, t), 2), f, v, d))


def typing(t, d=0.6):
    sfx(t, "typing-cut.mp3", 0.3, min(d, 1.08))


def key(t):
    sfx(t, "key-press.mp3", 0.38)


TYPED = {}  # element id -> start time; its text is split into .ch spans after the board is assembled


def type_in(sel, t, box=False, sound=True):
    """Typewriter: characters appear one by one (multi-line safe). box=True fades the element's own box in first."""
    eid = sel.lstrip("#")
    TYPED[eid] = t
    if box:
        tw(sel, {"opacity": 0}, {"opacity": 1}, t, 0.12, "power1.out")
    JS.append(f'tl.fromTo("{sel} .ch", {{"opacity": 0}}, {{"opacity": 1, "duration": 0.01, "stagger": __ST_{eid}__, "ease": "none"}}, {round(t + (0.08 if box else 0), 3)});')
    if sound:
        typing(t, 0.9)


def split_chars(html, eid):
    """Wrap every visible character inside <div id=eid> in <span class="ch">; returns (html, count)."""
    m = re.search(r'<div id="' + re.escape(eid) + r'"[^>]*>', html)
    i, depth = m.end(), 1
    for t in re.finditer(r"<(/?)div(?=[\s>])[^>]*>", html[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            j = i + t.start()
            break
    out, n = [], 0
    for tok in re.findall(r"<[^>]+>|&[#\w]+;|\s+|.", html[i:j], re.S):
        if tok.startswith("<") or tok.isspace():
            out.append(tok)
        else:
            out.append(f'<span class="ch">{tok}</span>'); n += 1
    return html[:i] + "".join(out) + html[j:], n


def div(id_, x, y, html, cls="", style=""):
    return f'<div id="{id_}" class="{cls}" style="left:{x}px;top:{y}px;{style}">{html}</div>'


def icon(name, size, extra=""):
    return f'<img src="assets/icons/{name}.svg" style="width:{size}px;height:{size}px;object-fit:contain;{extra}" alt="" />'


# ------------------------------------------------------------------ panels + camera
PANELS = {}


def panel(pid, x, y, inner, src=None, jalur=None, s=1.0):
    """A WxH card on the map at world (x, y), drawn at scale s. The wrapper is what tweens animate."""
    PANELS[pid] = (x, y, s)
    foot = f'<div class="src"><b>Sumber:</b> {src}</div>' if src else ""
    rib = ""
    if jalur:
        name, col = JALUR[jalur]
        rib = f'<div class="ribbon" style="background:{col}">{name}</div>'
    WORLD.append(f'<div id="{pid}" class="pw" style="left:{x}px;top:{y}px;width:{W * s:.1f}px;height:{H * s:.1f}px">'
                 f'<div class="pn" style="transform:scale({s})">{rib}{inner}{foot}</div></div>')


def fit(pid, zoom=0.92):
    x, y, s = PANELS[pid]
    return (x + W * s / 2, y + H * s / 2, math.log(zoom / s))


def centre(pid):
    x, y, s = PANELS[pid]
    return (x + W * s / 2, y + H * s / 2)


CAM = []          # segments [t0, t1, from(cx, cy, lnS), to(cx, cy, lnS), arc, ease]
STATE = {"t": 0.0, "c": None}


def cam_start(c):
    STATE["c"] = c


def move(t0, dest, dur, arc=-0.45, ease="power2.inOut", whoosh=True):
    """Camera glide to dest (cx, cy, lnS). The camera holds perfectly still between moves (no drift: it made text shimmer)."""
    c, t = STATE["c"], STATE["t"]
    if t0 > t:
        CAM.append([t, t0, c, c, 0, "none"])
    CAM.append([t0, t0 + dur, c, dest, arc, ease])
    STATE["t"], STATE["c"] = t0 + dur, dest
    if whoosh:
        sfx(t0, "whoosh.mp3" if dur > 1.8 else "whoosh-short.mp3", 0.26)
    return t0 + dur


def go(pid, n, dur=1.4, arc=-0.45, lead=0.55):
    """Fly to panel pid for line n, landing shortly after the line starts."""
    return move(ls(n) - lead, fit(pid), dur, arc)


# ------------------------------------------------------------------ drawing helpers
LINES = {}


def pline(pts, color, sw=10, lid=None, cls=""):
    """Polyline. With lid it gets a dash pattern as long as itself, so draw() can trace it point by point."""
    extra = ""
    if lid:
        L = sum(math.hypot(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(pts, pts[1:])) + 2
        LINES[lid] = L
        extra = f' id="{lid}" stroke-dasharray="{L:.1f} {L:.1f}" stroke-dashoffset="{L:.1f}"'
    return (f'<polyline{extra} class="{cls}" points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')


def draw(lid, t, dur=0.6, ease="power1.inOut"):
    tw(f"#{lid}", {"strokeDashoffset": round(LINES[lid], 1), "opacity": 0}, {"strokeDashoffset": 0, "opacity": 1}, t, dur, ease)  # opacity hides the round-cap dot before drawing


def svg(inner, sid="", style=""):
    return f'<svg {f"id={json.dumps(sid)} " if sid else ""}class="sv" viewBox="0 0 {W} {H}" style="{style}">{inner}</svg>'


def arrow_svg(x1, y1, x2, y2, color=INK, sw=9, dash=False):
    a = math.atan2(y2 - y1, x2 - x1)
    h1 = (x2 - 34 * math.cos(a - 0.5), y2 - 34 * math.sin(a - 0.5))
    h2 = (x2 - 34 * math.cos(a + 0.5), y2 - 34 * math.sin(a + 0.5))
    da = ' stroke-dasharray="22 16"' if dash else ""
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"{da}/>'
            f'<path d="M{h1[0]:.0f} {h1[1]:.0f} L{x2} {y2} L{h2[0]:.0f} {h2[1]:.0f}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')


def dash_draw(sid, t, x0, x1, n, dur=0.5):
    """Grow a dashed arrow left to right, one clip step per dash (series rule: no scaleX on arrows)."""
    tw(f"#{sid}", {"clipPath": f"inset(0% {100 * (W - x0) / W:.2f}% 0% 0%)"},
       {"clipPath": f"inset(0% {100 * (W - x1) / W:.2f}% 0% 0%)"}, t, dur, f"steps({n})")


def wobble_h(x0, x1, y):
    """Hand-drawn wobbly horizontal divider points."""
    return " ".join(f"{x},{y + 5 * math.sin(x / 41) + 2.5 * math.sin(x / 13 + 1):.1f}" for x in range(x0, x1 + 1, 15))


def divider_h(sid, y, t, x0=90, x1=990):
    pts = wobble_h(x0, x1, y)
    tw(f"#{sid}", {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, t, 0.5, "steps(16)")
    return svg(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" '
               f'stroke-dasharray="28 20" opacity=".55"/>', sid)


def head(pid, html, t, y=190, size=92):
    hid = f"{pid}-h"
    type_in(f"#{hid}", t)
    return div(hid, 90, y, html, "hd", f"font-size:{size}px;width:900px")


def chip(cid, x, y, html, t, size=44, bg=PAPER, cls="lab", style=""):
    pop(f"#{cid}", t, 0.4, 2)
    key(t)
    return div(cid, x, y, html, cls, f"font-size:{size}px;background:{bg};{style}")


def tag_in(cid, x, y, html, t, size=34, style=""):
    type_in(f"#{cid}", t, box=True)
    return div(cid, x, y, html, "tag", f"font-size:{size}px;{style}")


def vstack(sid, x, y, items, gap=24, width=900, size=44):
    """3+ labels stacked vertically (series rule). items: [(id, html, t, bg)]"""
    rows = []
    for cid, html, t, bg in items:
        rows.append(f'<div id="{cid}" class="lab" style="position:relative;background:{bg};font-size:{size}px">{html}</div>')
        pop(f"#{cid}", t, 0.4, 2)
        key(t)
    return f'<div id="{sid}" style="position:absolute;left:{x}px;top:{y}px;width:{width}px;display:flex;flex-direction:column;align-items:flex-start;gap:{gap}px">{"".join(rows)}</div>'


def person(x, y, sc=1.0, fill=GREY):
    """Generic silhouette (no real face)."""
    return (f'<g transform="translate({x},{y}) scale({sc})">'
            f'<path d="M-150 260 C-150 120 -90 70 0 70 C90 70 150 120 150 260 Z" fill="{fill}" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="0" cy="-10" r="78" fill="#e8b48a" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-70 -50 Q0 -120 70 -50 L70 -78 Q0 -130 -70 -78 Z" fill="{INK}"/></g>')



# ================================================================== episode 10 drawings
BLUE2 = "#3b6fb6"
COFFEE, FOAM = "#8a5a3c", "#f3e2c7"


# ------------------------------------------------------------------ drawings
def kedai(gid, x, base, w=520, col=ORANGE, sign="KOPI POJOK"):
    """Flat storefront: sign, striped awning, door, window with a cup."""
    h = round(w * 0.6)
    top, L = base - h, x - w / 2
    n, ah = 6, w * 0.17
    sw = w / n
    stripes = "".join(f'<rect x="{L + i * sw:.1f}" y="{top}" width="{sw:.1f}" height="{ah:.1f}" fill="{col if i % 2 == 0 else "#fff"}"/>'
                      f'<circle cx="{L + i * sw + sw / 2:.1f}" cy="{top + ah:.1f}" r="{sw / 2:.1f}" fill="{col if i % 2 == 0 else "#fff"}" stroke="{INK}" stroke-width="6"/>'
                      for i in range(n))
    return (f'<g id="{gid}">'
            f'<rect x="{L + w * 0.12:.1f}" y="{top - w * 0.2:.1f}" width="{w * 0.76:.1f}" height="{w * 0.17:.1f}" rx="{w * 0.03:.1f}" fill="{INK}"/>'
            f'<text x="{x}" y="{top - w * 0.08:.1f}" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="{w * 0.09:.1f}" fill="{YELLOW}">{sign}</text>'
            f'<rect x="{L}" y="{top}" width="{w}" height="{h}" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="{L + w * 0.1:.1f}" y="{base - h * 0.55:.1f}" width="{w * 0.36:.1f}" height="{h * 0.32:.1f}" fill="#cfe3ea" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M{L + w * 0.22:.1f} {base - h * 0.42:.1f} h{w * 0.12:.1f} l-{w * 0.015:.1f} {h * 0.14:.1f} h-{w * 0.09:.1f} Z" fill="{COFFEE}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{x + w * 0.1:.1f}" y="{base - h * 0.62:.1f}" width="{w * 0.26:.1f}" height="{h * 0.62:.1f}" fill="{col}" stroke="{INK}" stroke-width="6"/>'
            f'{stripes}<rect x="{L}" y="{top}" width="{w}" height="{ah:.1f}" fill="none" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="{L - 20}" y="{base - 4}" width="{w + 40}" height="10" rx="5" fill="{INK}"/></g>')



# ================================================================== world road (under the cards)
def road(rid, pts, color, t, dur, width=150):
    """Thick polyline on the world layer, traced point by point from t."""
    L = sum(math.hypot(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(pts, pts[1:])) + 2
    LINES[rid] = L
    d = " ".join(f"{a},{b}" for a, b in pts)
    WORLD.insert(1, f'<svg class="road" viewBox="0 0 1 1" style="left:0;top:0;width:1px;height:1px;overflow:visible">'
                    f'<polyline id="{rid}" points="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" '
                    f'stroke-linejoin="round" stroke-dasharray="{L:.0f} {L:.0f}" stroke-dashoffset="{L:.0f}"/></svg>')
    draw(rid, t, dur, "power1.inOut")


# ================================================================== writers
BASE_CSS = f"""
@font-face {{ font-family: "Rubik"; src: url("assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
@font-face {{ font-family: "Open Sans"; src: url("assets/fonts/open-sans.woff2") format("woff2"); font-weight: 300 800; }}
#board-root {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: #e9dfc3; font-family: "Open Sans", sans-serif; color: {INK}; }}
#world {{ position: absolute; left: 0; top: 0; width: 1px; height: 1px; transform-origin: 0 0; }}
#bg {{ position: absolute; left: -8000px; top: -6000px; width: 22000px; height: 30000px; background-color: #ede3c8;
  background-image: linear-gradient(rgba(43,33,24,.07) 4px, transparent 4px), linear-gradient(90deg, rgba(43,33,24,.07) 4px, transparent 4px);
  background-size: 120px 120px; }}
.road {{ position: absolute; overflow: visible; }}
.pw {{ position: absolute; }}
.pn {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; transform-origin: 0 0; background: {PAPER}; border: 10px solid {INK};
  border-radius: 44px; box-shadow: 22px 22px 0 rgba(43,33,24,.16); overflow: hidden; }}
.pn > div {{ position: absolute; }}
.sv {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; overflow: visible; }}
.hd {{ font-family: "Rubik"; font-weight: 900; letter-spacing: -.02em; line-height: 1.04; color: {INK}; }}
.hd b, .lab b, .fact b, .hq b {{ color: {RUST}; }}
.lab {{ display: inline-block; padding: 14px 28px 16px; border-radius: 22px; background: {PAPER}; color: {INK}; font: 800 44px/1.15 "Rubik"; border: 6px solid {INK}; white-space: nowrap; }}
.tag {{ padding: 12px 24px; border-radius: 16px; background: {INK}; color: #fff; font: 700 34px/1.2 "Open Sans", sans-serif; white-space: nowrap; }}
.tag b {{ color: {YELLOW}; }}
.stamp {{ padding: 10px 30px; border: 10px solid {INK}; border-radius: 18px; font-family: "Rubik"; font-weight: 900; letter-spacing: .02em; line-height: 1;
  background: rgba(253,249,218,.88); text-align: center; white-space: nowrap; }}
.fact {{ display: flex; align-items: center; gap: 26px; padding: 22px 34px; border: 6px solid {INK}; border-radius: 26px; background: #fff; font: 800 46px/1.15 "Rubik"; box-shadow: 10px 10px 0 rgba(43,33,24,.12); white-space: nowrap; }}
.fact span {{ font: 600 32px/1.2 "Open Sans", sans-serif; }}
#board-root > div:not(#world) {{ position: absolute; }}
.hq {{ padding: 22px 30px; border: 6px solid {INK}; border-radius: 26px; background: {PAPER}; font: 900 50px/1.15 "Rubik"; text-align: center; box-shadow: 10px 10px 0 rgba(43,33,24,.18); }}
.rubrik {{ left: 60px; top: 60px; padding: 12px 30px; border-radius: 16px; background: {RUST}; color: #fff; font: 900 40px "Rubik"; letter-spacing: .14em; border: 5px solid {INK}; }}
"""

DUR = {"whoosh.mp3": 0.57, "whoosh-short.mp3": 0.57, "pop.mp3": 0.72, "typing-cut.mp3": 1.08, "key-press.mp3": 0.4, "error.mp3": 1.62,
       "ui-action-complete.mp3": 1.0, "cha-ching-cut.mp3": 1.8, "chime.mp3": 1.5, "glitch-1.mp3": 0.6, "notification.mp3": 1.0,
       "click.mp3": 0.37, "sparkle.mp3": 1.8, "ping.mp3": 1.32}


def write(extra_css=""):
    if STATE["t"] < TOTAL:
        CAM.append([STATE["t"], TOTAL, STATE["c"], STATE["c"], 0, "none"])
    cam_js = json.dumps([[round(a, 3), round(b, 3), [round(v, 4) for v in f], [round(v, 4) for v in t], arc, e] for a, b, f, t, arc, e in CAM])
    camera_js = f"""
        const KEYS = {cam_js};
        const world = document.getElementById("world");
        const cam = {{ t: 0 }};
        const ease = {{}};
        function applyCam(t) {{
          let k = KEYS[KEYS.length - 1];
          for (const s of KEYS) {{ if (t <= s[1]) {{ k = s; break; }} }}
          const span = Math.max(1e-6, k[1] - k[0]);
          const p = Math.min(1, Math.max(0, (t - k[0]) / span));
          const f = (ease[k[5]] = ease[k[5]] || gsap.parseEase(k[5]))(p);
          const cx = k[2][0] + (k[3][0] - k[2][0]) * f;
          const cy = k[2][1] + (k[3][1] - k[2][1]) * f;
          const ln = k[2][2] + (k[3][2] - k[2][2]) * f + k[4] * Math.sin(Math.PI * f);
          const s = Math.exp(ln);
          world.style.transform = "translate(" + ({W // 2} - cx * s).toFixed(2) + "px," + ({H // 2} - cy * s).toFixed(2) + "px) scale(" + s.toFixed(5) + ")";
        }}
        applyCam(0);
        tl.to(cam, {{ t: {TOTAL}, duration: {TOTAL}, ease: "none", onUpdate: () => applyCam(cam.t) }}, 0);
"""
    nl = "\n"
    board = f"""<!doctype html>
<!-- Generated by tools/build.py: edit there, not here. The whole film is one canvas with one camera. -->
<html lang="id">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{BASE_CSS}{extra_css}</style>
  </head>
  <body>
    <div id="board-root" data-composition-id="board" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
      <div id="world"><div id="bg"></div>
{nl.join(WORLD)}
      </div>
{nl.join(HUD)}
    </div>
    <script>
      (function () {{
        const tl = gsap.timeline({{ paused: true }});
        {camera_js}
{nl.join("        " + j for j in JS)}
        window.__timelines = window.__timelines || {{}};
        window.__timelines["board"] = tl;
      }})();
    </script>
  </body>
</html>
"""
    (OUT / "compositions").mkdir(exist_ok=True)
    for eid in TYPED:
        board, n = split_chars(board, eid)
        board = board.replace(f"__ST_{eid}__", str(round(min(0.04, 1.0 / max(1, n)), 4)))
    (OUT / "compositions/board.html").write_text(board, encoding="utf-8")

    lanes, rows = [], []
    for i, (t, f, v, d) in enumerate(sorted(SFX, key=lambda x: x[0])):
        d = d or DUR[f]
        k = next((j for j, e in enumerate(lanes) if e <= t), None)
        if k is None:
            lanes.append(0)
            k = len(lanes) - 1
        lanes[k] = t + d
        rows.append(f'      <audio id="sfx-{i + 1}" data-start="{t}" data-duration="{d}" data-track-index="{12 + k}" data-volume="{v}" src="assets/sfx/{f}"></audio>')
    (OUT / "index.html").write_text(f"""<!doctype html>
<html lang="id" data-resolution="{"landscape" if WIDE else "portrait"}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #e9dfc3; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #e9dfc3; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <div id="board" class="clip" data-composition-id="board" data-composition-src="compositions/board.html" data-start="0" data-duration="{TOTAL}" data-track-index="0" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>
      <audio id="vo" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1" src="assets/voice/vo.wav"></audio>
{nl.join(rows)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""", encoding="utf-8")
    print(f"board: {len(PANELS)} panels, {len(JS)} tweens, {len(CAM)} camera segments, {len(SFX)} sfx, total {TOTAL}s")

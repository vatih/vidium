"""Episode 15 "Kalau Brand Kamu Hilang, Konsumen Ngga Peduli" (Selancar, Reels 9:16).

One infinite canvas laid out like a walk down a shop aisle. Every VO block is a 1080x1920 card; a thick aisle
line links them and one camera glides along without a cut. P1-P3: shelves where 3 of 4 packages fade to
dashed outlines. P5 holds one big glowing package; P6-P8 (fungsional / personal / kolektif) sit INSIDE it as
three stacked layers (zoom-through). At the end the camera pulls back over the whole aisle, every card dims
and only the glowing package stays lit.

  python tools/assemble.py   (VO 1.2x + tools/timing.json)
  python tools/build.py      (index.html + compositions/board.html)
"""
import json
import re
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "tools/timing.json").read_text(encoding="utf-8"))
TOTAL = T["total"]
ANIM = 1 / 1.2  # every tween runs 1.2x faster, matching the sped-up VO
W, H = 1080, 1920

INK, CREAM, PAPER = "#2b2118", "#f3ead2", "#fdf9da"
ORANGE, RUST, YELLOW = "#ff7a1a", "#d4560a", "#ffc83d"
RED, GREEN, BLUE, GREY = "#d93a26", "#3fa66b", "#3b6fb6", "#b9ab8c"
SOFTGREEN, SOFTRED = "#cfe8d6", "#f6cfc6"
PURPLE, TEAL, PINK, WOOD = "#8e6bbf", "#3fb3a8", "#e57fa0", "#c98b4f"
JALUR = {"fungsional": ("FUNGSIONAL", ORANGE), "personal": ("PERSONAL", BLUE), "kolektif": ("KOLEKTIF", GREEN)}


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
    """A 1080x1920 card on the map at world (x, y), drawn at scale s. The wrapper is what tweens animate."""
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
    tw(f"#{lid}", {"strokeDashoffset": round(LINES[lid], 1), "opacity": 0}, {"strokeDashoffset": 0, "opacity": 1}, t, dur, ease)


def svg(inner, sid="", style=""):
    return f'<svg {f"id={json.dumps(sid)} " if sid else ""}class="sv" viewBox="0 0 1080 1920" style="{style}">{inner}</svg>'


def arrow_svg(x1, y1, x2, y2, color=INK, sw=9, dash=False):
    a = math.atan2(y2 - y1, x2 - x1)
    h1 = (x2 - 34 * math.cos(a - 0.5), y2 - 34 * math.sin(a - 0.5))
    h2 = (x2 - 34 * math.cos(a + 0.5), y2 - 34 * math.sin(a + 0.5))
    da = ' stroke-dasharray="22 16"' if dash else ""
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"{da}/>'
            f'<path d="M{h1[0]:.0f} {h1[1]:.0f} L{x2} {y2} L{h2[0]:.0f} {h2[1]:.0f}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')


def dash_draw(sid, t, x0, x1, n, dur=0.5):
    """Grow a dashed arrow left to right, one clip step per dash (series rule: no scaleX on arrows)."""
    tw(f"#{sid}", {"clipPath": f"inset(0% {100 * (1080 - x0) / 1080:.2f}% 0% 0%)"},
       {"clipPath": f"inset(0% {100 * (1080 - x1) / 1080:.2f}% 0% 0%)"}, t, dur, f"steps({n})")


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



# ------------------------------------------------------------------ packages + shelves
PKGCOL = [ORANGE, BLUE, GREEN, RED, PURPLE, TEAL, PINK, YELLOW]


def pkg_svg(w_, h_, col):
    """A flat product box without any brand: lid band, white label band with two lines."""
    return (f'<svg viewBox="0 0 {w_} {h_}" style="width:{w_}px;height:{h_}px;overflow:visible">'
            f'<rect x="5" y="5" width="{w_ - 10}" height="{h_ - 10}" rx="18" fill="{col}" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="5" y="5" width="{w_ - 10}" height="{h_ * .2:.0f}" rx="18" fill="rgba(43,33,24,.18)" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="{w_ * .16:.0f}" y="{h_ * .42:.0f}" width="{w_ * .68:.0f}" height="{h_ * .3:.0f}" rx="12" fill="#fff" stroke="{INK}" stroke-width="6"/>'
            f'<line x1="{w_ * .27:.0f}" y1="{h_ * .52:.0f}" x2="{w_ * .73:.0f}" y2="{h_ * .52:.0f}" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
            f'<line x1="{w_ * .27:.0f}" y1="{h_ * .62:.0f}" x2="{w_ * .58:.0f}" y2="{h_ * .62:.0f}" stroke="{INK}" stroke-width="8" stroke-linecap="round" opacity=".5"/></svg>')


def ghost_svg(w_, h_):
    return (f'<svg viewBox="0 0 {w_} {h_}" style="width:{w_}px;height:{h_}px">'
            f'<rect x="6" y="6" width="{w_ - 12}" height="{h_ - 12}" rx="18" fill="none" stroke="{INK}" stroke-width="6" stroke-dasharray="22 16" opacity=".45"/></svg>')


def pkg(pid, x, y, w_, h_, col, ghost=True, extra="", style=""):
    g = div(f"{pid}-g", x, y, ghost_svg(w_, h_)) if ghost else ""
    return g + div(pid, x, y, pkg_svg(w_, h_, col) + extra, "pkg", style)


def shelf(sid, x, y, width=900):
    return div(sid, x, y, "", "plank", f"width:{width}px")


def shelf_row(prefix, y, keep, t_in, t_gone, size=(180, 240), xs=(115, 345, 575, 805), cols=None, ghost_t=0.08):
    """4 packages on a plank; those not in `keep` fade to dashed outlines at t_gone (one after another)."""
    w_, h_ = size
    html, gone = shelf(f"{prefix}-pl", 90, y + h_), []
    for k, x in enumerate(xs):
        col = (cols or PKGCOL)[k % len(cols or PKGCOL)]
        pid = f"{prefix}-{k}"
        html += pkg(pid, x, y, w_, h_, col, style=(f"filter:drop-shadow(0 0 26px {YELLOW})" if k in keep else ""))
        pop(f"#{pid}", t_in + k * 0.08, 0.35, 2)
        if k not in keep:
            gone.append(pid)
    for j, pid in enumerate(gone):
        to(f"#{pid}", {"opacity": 0, "scale": 0.85, "transformOrigin": "50% 100%"}, t_gone + j * ghost_t, 0.45, "power2.in")
    return html


# ================================================================== the map
# A shop aisle: row 1 left to right (P1 P2 P3), down to P4, back left (P5 P9), down to P10, right to P11.
PX = {"p1": (0, 0), "p2": (1400, 0), "p3": (2800, 0), "p4": (2800, 2300), "p5": (1400, 2300), "p9": (0, 2300),
      "p10": (0, 4600), "p11": (1400, 4600)}

# ---------------------------------------------------------------- P1 hook
q = "brands disappear, people wouldn't care"
p1 = (div("p1-bar", 90, 190, f'{icon("search", 56)}<div id="p1-q">{q}</div><div id="p1-cur"></div>', "sbar")
      + shelf_row("p1a", 390, {2}, 0.3, w(1, "hilang") - 0.1)
      + shelf_row("p1b", 720, {0}, 0.6, w(1, "hilang") + 0.15, cols=PKGCOL[4:] + PKGCOL[:4])
      + div("p1-34", 600, 1040, "3 dari 4 <b>hilang</b>", "lab", f"font-size:44px;background:{SOFTRED}")
      + div("p1-sadar", 90, 1060, "Kamu sadar ngga?", "tag", "font-size:38px")
      + div("p1-peduli", 90, 1210, "kebanyakan orang <b>ngga peduli</b>", "stamp", f"font-size:48px;color:{RED};border-color:{RED}")
      + div("p1-ganti", 90, 1380, "&#8634; ganti ke <b>merek lain</b>", "lab", "font-size:46px")
      + div("p1-jalan", 90, 1500, "hidup jalan terus", "tag", "font-size:34px")
      + div("p1-qcard", 170, 1620, 'Kok <b>bisa?</b>', "qcard"))
pop("#p1-34", w(1, "hilang") + 0.4, 0.4, 2); sfx(w(1, "hilang"), "glitch-1.mp3", 0.2)
type_in("#p1-sadar", w(1, "sadar") - 0.2, box=True)
fade("#p1-bar", w(1, "kata") - 0.2, 0.25)
type_on("#p1-q", w(1, "kata"), len(q)); typing(w(1, "kata"), 1.0)
stamp("#p1-peduli", w(1, "peduli") - 0.1, -3); sfx(w(1, "peduli"), "error.mp3", 0.16)
pop("#p1-ganti", w(1, "ganti"), 0.4, 2); key(w(1, "ganti"))
type_in("#p1-jalan", w(1, "hidup"), box=True)
pop("#p1-qcard", w(1, "kok"), 0.45, 2); sfx(w(1, "kok"), "pop.mp3", 0.3)
panel("p1", *PX["p1"], p1)

# ---------------------------------------------------------------- P2 the source
url = "meaningful-brands.com"
p2 = (div("p2-br", 90, 190, f'<div class="bbar"><i></i><i></i><i></i><div id="p2-url" class="burl">{url}</div></div>'
          f'<div id="p2-hv" class="hv">HAVAS</div><div id="p2-mb" class="mb">Meaningful Brands</div>'
          f'<div id="p2-ag" class="tag" style="position:relative;display:inline-block;margin-top:26px">grup agensi iklan, <b>Prancis</b></div>', "browser")
      + svg(pline([(150, 860), (930, 860)], INK, 10, "p2-tl"), "p2-tls")
      + div("p2-y0", 90, 900, "2009", "yr")
      + div("p2-y1", 840, 900, "2025", "yr")
      + div("p2-d0", 130, 836, "", "dotb") + div("p2-d1", 906, 836, "", "dotb")
      + tag_in("p2-rutin", 280, 760, "survei rutin, <b>banyak negara</b>", w(2, "rutin"), 32)
      + div("p2-400", 90, 990, f'{icon("user", 96)}<div><b>&plusmn;400.000</b> responden<br/><span>survei tahun 2021</span></div>', "fact", "width:900px")
      + div("p2-big", 640, 1150, "hampir 400 ribu", "stamp", f"font-size:34px;color:{RUST};border-color:{RUST}")
      + tag_in("p2-ask", 90, 1170, "yang ditanya..", w(2, "ditanya"), 32)
      + div("p2-q1", 90, 1270, f'{icon("heart", 90)}<div>Brand mana yang <b>berarti</b><br/>buat hidupmu?</div>', "fact", "width:900px")
      + div("p2-q2", 90, 1490, f'{icon("basket", 90)}<div>Kalau hilang..<br/><b>tinggal cari gantinya</b></div>', "fact", "width:900px"))
fade("#p2-br", w(2, "angka") - 0.1, 0.3)
type_in("#p2-url", w(2, "angka") + 0.2, sound=True)
pop("#p2-hv", w(2, "havas"), 0.45, 1.8); sfx(w(2, "havas"), "pop.mp3", 0.3)
fade("#p2-mb", w(2, "havas") + 0.3, 0.3)
pop("#p2-ag", w(2, "grup"), 0.4, 2); key(w(2, "grup"))
fade("#p2-y0", w(2, "sejak"), 0.2); pop("#p2-d0", w(2, "sejak"), 0.3, 2); key(w(2, "sejak"))
draw("p2-tl", w(2, "sejak") + 0.3, 0.9)
pop("#p2-d1", w(2, "sejak") + 1.2, 0.3, 2); fade("#p2-y1", w(2, "sejak") + 1.2, 0.2)
pop("#p2-400", w(2, "tahun"), 0.45, 2); key(w(2, "tahun"))
stamp("#p2-big", w(2, "hampir"), -4); sfx(w(2, "hampir"), "pop.mp3", 0.3)
pop("#p2-q1", w(2, "brand"), 0.4, 2); key(w(2, "brand"))
pop("#p2-q2", w(2, "kalau"), 0.4, 2); key(w(2, "kalau"))
panel("p2", *PX["p2"], p2, "Havas Meaningful Brands")

# ---------------------------------------------------------------- P3 the number
YX = {2021: 200, 2024: 690, 2025: 880}


def vy(v):
    return 1640 - (v - 72) * 52


p3 = (div("p3-75", 80, 150, "75%", "hd", f"font-size:250px;color:{RUST}")
      + div("p3-cap", 90, 420, "brand bisa hilang.. <b>orang ngga peduli</b>", "lab", "font-size:42px")
      + shelf_row("p3s", 560, {1}, w(3, "tujuh") + 0.2, w(3, "hilang"), (160, 210), (130, 350, 570, 790), [BLUE, ORANGE, GREEN, PURPLE])
      + div("p3-itu", 90, 860, "yang 75% itu <b>brand</b>-nya", "lab", f"font-size:44px;background:{YELLOW}")
      + div("p3-bukan", 640, 980, "&#10007; bukan orangnya", "tag", f"font-size:34px;background:{RED}")
      + svg(pline([(YX[2021], vy(75)), (YX[2024], vy(74))], INK, 12, "p3-l1")
            + pline([(YX[2024], vy(74)), (YX[2025], vy(78))], RED, 14, "p3-l2")
            + "".join(f'<circle id="p3-c{y}" cx="{x}" cy="{vy(v):.0f}" r="20" fill="{RED if y == 2025 else INK}"/>'
                      for y, x, v in [(2021, YX[2021], 75), (2024, YX[2024], 74), (2025, YX[2025], 78)])
            + f'<line x1="120" y1="1700" x2="960" y2="1700" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>', "p3-ch")
      + div("p3-v21", YX[2021] - 70, vy(75) - 100, "75%", "cv")
      + div("p3-v24", YX[2024] - 70, vy(74) + 30, "74%", "cv")
      + div("p3-v25", YX[2025] - 100, vy(78) - 110, "78%", "cv", f"color:{RED}")
      + "".join(div(f"p3-x{y}", x - 60, 1718, str(y), "yr", "width:120px;text-align:center") for y, x in YX.items())
      + div("p3-blm", 90, 1100, "angkanya <b>ngga membaik</b>", "tag", "font-size:34px"))
pop("#p3-75", w(3, "tujuh"), 0.5, 1.8); sfx(w(3, "tujuh"), "pop.mp3", 0.3)
pop("#p3-cap", w(3, "kebanyakan"), 0.4, 2); key(w(3, "kebanyakan"))
sfx(w(3, "hilang"), "glitch-1.mp3", 0.18)
type_in("#p3-itu", w(3, "tujuh", 2), box=True)
pop("#p3-bukan", w(3, "bukan"), 0.4, 2); sfx(w(3, "bukan"), "error.mp3", 0.14)
type_in("#p3-blm", w(3, "angkanya"), box=True)
fade("#p3-ch", w(3, "tahun") - 0.3, 0.2)
for y in YX:
    fade(f"#p3-x{y}", w(3, "tahun") - 0.3, 0.2)
pop("#p3-c2021", w(3, "tahun") - 0.2, 0.3, 2); pop("#p3-v21", w(3, "tahun") - 0.2, 0.3, 2); key(w(3, "tahun"))
draw("p3-l1", w(3, "tujuh", 3) - 0.4, 0.5)
pop("#p3-c2024", w(3, "tujuh", 3), 0.3, 2); pop("#p3-v24", w(3, "tujuh", 3), 0.3, 2); key(w(3, "tujuh", 3))
draw("p3-l2", w(3, "naik"), 0.7, "power1.in")
pop("#p3-c2025", w(3, "delapan"), 0.35, 2); pop("#p3-v25", w(3, "delapan"), 0.4, 2); sfx(w(3, "delapan"), "error.mp3", 0.16)
panel("p3", *PX["p3"], p3, "Havas Meaningful Brands 2021, 2024, 2025")

# ---------------------------------------------------------------- P4 why so indifferent
p4 = (head("p4", "Kenapa <b>secuek</b> itu?", w(4, "kenapa"), 190, 78)
      + div("p4-trust", 90, 320, "Masalahnya.. <b>kepercayaan</b>", "lab", f"font-size:50px;background:{YELLOW}")
      + vstack("p4-st", 90, 480, [("p4-f1", "<b>71%</b> ngga yakin janji ditepati", w(4, "tujuh"), PAPER),
                                  ("p4-f2", "cuma <b>47%</b> brand dipercaya", w(4, "cuma"), PAPER),
                                  ("p4-f3", "<b>7 dari 10</b> gampang pindah", w(4, "tujuh", 2), SOFTRED)], 26, 900, 46)
      + shelf("p4-pl", 90, 1500)
      + pkg("p4-a", 200, 1170, 240, 330, ORANGE, ghost=False)
      + pkg("p4-b", 660, 1170, 240, 330, BLUE, ghost=False,
            extra=f'<div id="p4-tag" class="ptag" style="position:absolute;left:-40px;top:-90px">lebih murah</div>')
      + div("p4-ar", 470, 1290, "&#8592;", "hd", "font-size:120px"))
pop("#p4-trust", w(4, "masalahnya"), 0.45, 2); sfx(w(4, "masalahnya"), "pop.mp3", 0.3)
pop("#p4-a", w(4, "tujuh", 2) + 0.4, 0.35, 2); grow_x("#p4-pl", w(4, "tujuh", 2) + 0.1, 0.4); pop("#p4-b", w(4, "kalau"), 0.35, 2); key(w(4, "kalau"))
pop("#p4-tag", w(4, "murah"), 0.4, 2); sfx(w(4, "murah"), "cha-ching-cut.mp3", 0.22)
fade("#p4-ar", w(4, "praktis"), 0.2)
to("#p4-a", {"x": -420, "opacity": 0}, w(4, "langsung"), 0.5, "power2.in")
to("#p4-b", {"x": -460}, w(4, "pindah"), 0.55, "power2.inOut"); to("#p4-ar", {"opacity": 0}, w(4, "langsung"), 0.2)
sfx(w(4, "pindah"), "whoosh-short.mp3", 0.24)
panel("p4", *PX["p4"], p4, "Havas Meaningful Brands 2021, 2025")

# ---------------------------------------------------------------- P5 the brand people miss (the glowing package)
LAY = [("p6", "fungsional", ORANGE, "tick"), ("p7", "personal", BLUE, "heart"), ("p8", "kolektif", GREEN, "tree")]
LS, LX, LY0, LGAP = 0.2, 132, 600, 408
p5 = (head("p5", "Brand yang <b>dicariin</b>", w(5, "brand"), 180, 84)
      + div("p5-mb", 90, 320, "meaningful brand", "lab", f"font-size:48px;background:{YELLOW}")
      + tag_in("p5-arti", 90, 440, "= brand yang <b>bermakna</b>", w(5, "brand", 3), 34)
      + div("p5-pkg", 90, 560, "", "bigpkg")
      + div("p5-3", 430, 560, "kuat di <b>3 hal</b> sekaligus", "lab", "font-size:40px")
      + "".join(div(f"p5-n{k}", 430, LY0 + k * LGAP + 140, f'{icon(ic, 70)}<div>{nm.capitalize()}</div>', "layl", f"border-color:{col}")
                for k, (_, nm, col, ic) in enumerate(LAY)))
pop("#p5-mb", w(5, "meaningful"), 0.45, 2); sfx(w(5, "meaningful"), "pop.mp3", 0.3)
pop("#p5-pkg", w(5, "brand") + 0.1, 0.5, 1.6); sfx(w(5, "brand"), "sparkle.mp3", 0.25)
pop("#p5-3", w(5, "tiga"), 0.4, 2); key(w(5, "tiga"))
for k in range(3):
    t = w(5, "manfaat", k + 1)
    pop(f"#p5-n{k}", t, 0.4, 2); key(t)
panel("p5", *PX["p5"], p5)

# ---------------------------------------------------------------- P6 fungsional (inside the package)
p6 = (head("p6", "Janjinya <b>ditepati</b>", w(6, "produknya"), 190, 90)
      + div("p6-kerja", 90, 330, "&#10003; produknya <b>beneran kerja</b>", "lab", f"font-size:42px;background:{SOFTGREEN}")
      + div("p6-sa", 90, 480, f'<div class="soap" style="background:{TEAL}"></div><div class="cap">wangi seharian</div>', "card2")
      + div("p6-sb", 570, 480, f'<div class="soap" style="background:{PINK}"></div><div class="cap">wangi seharian</div>', "card2")
      + div("p6-clk", 200, 830, icon("clock", 110), "", "")
      + svg(pline([(150, 1015), (175, 1045), (225, 980)], GREEN, 16, "p6-ok"), "p6-oks")
      + svg(pline([(600, 760), (950, 700)], RED, 14, "p6-x"), "p6-xs")
      + div("p6-1j", 650, 860, "cuma 1 jam", "tag", f"font-size:30px;background:{RED}")
      + div("p6-71", 90, 1110, f'{icon("question", 90)}<div><b>71%</b> orang ngga yakin<br/>brand nepatin janji</div>', "fact", "width:900px")
      + div("p6-kon", 90, 1360, "konsisten <b>nepatin janji</b>..", "lab", "font-size:46px")
      + div("p6-dep", 90, 1500, "selangkah di depan", "stamp", f"font-size:72px;color:{GREEN};border-color:{GREEN}"))
pop("#p6-kerja", w(6, "produknya") + 0.4, 0.4, 2); key(w(6, "produknya") + 0.4)
pop("#p6-sa", w(6, "sabun"), 0.4, 2); pop("#p6-sb", w(6, "sabun") + 0.15, 0.4, 2); key(w(6, "sabun"))
pop("#p6-clk", w(6, "beneran", 2), 0.4, 2)
tw("#p6-clk img", {"rotation": 0, "transformOrigin": "50% 50%"}, {"rotation": 360}, w(6, "beneran", 2) + 0.2, 0.9, "power1.inOut")
draw("p6-ok", w(6, "seharian", 2), 0.3); sfx(w(6, "seharian", 2), "ui-action-complete.mp3", 0.28)
draw("p6-x", w(6, "kedengarannya"), 0.3); pop("#p6-1j", w(6, "kedengarannya") + 0.2, 0.35, 2); sfx(w(6, "kedengarannya"), "error.mp3", 0.14)
pop("#p6-71", w(6, "tujuh"), 0.45, 2); sfx(w(6, "tujuh"), "pop.mp3", 0.3)
type_in("#p6-kon", w(6, "konsisten"), box=True)
stamp("#p6-dep", w(6, "selangkah"), -3); sfx(w(6, "selangkah"), "chime.mp3", 0.28)

# ---------------------------------------------------------------- P7 personal
WEIGHTS = [("p7-w1", "hemat"), ("p7-w2", "ngurangin"), ("p7-w3", "percaya")]
p7 = (head("p7", "Hidup pemakainya <b>lebih enak</b>", w(7, "brand-nya"), 190, 80)
      + svg(person(250, 830, 1.0, BLUE), "p7-man")
      + "".join(div(i, 170, 640 - k * 96, "", "weight") for k, (i, _) in enumerate(WEIGHTS))
      + div("p7-ht", 330, 660, icon("heart", 90), "", "")
      + vstack("p7-st", 500, 470, [("p7-l1", "Hemat <b>waktu</b>", w(7, "hemat"), PAPER),
                                   ("p7-l2", "Ngurangin <b>repot</b>", w(7, "ngurangin"), PAPER),
                                   ("p7-l3", "Percaya <b>diri</b>", w(7, "percaya"), PAPER)], 24, 500, 42)
      + divider_h("p7-div", 1170, w(7, "laporan") - 0.5)
      + tag_in("p7-hv", 90, 1230, "laporan Havas 2023", w(7, "laporan"), 32)
      + div("p7-ba", 90, 1360, '<div class="bl">rata-rata</div>', "hbar", f"width:480px;background:{GREY}")
      + div("p7-bb", 90, 1530, '<div class="bl">brand bermakna</div>', "hbar", f"width:754px;background:{ORANGE}")
      + div("p7-57", 690, 1660, "+57%", "hd", f"font-size:120px;color:{RUST}")
      + div("p7-ps", 90, 1700, "di manfaat <b>personal</b>", "tag", "font-size:30px"))
pop("#p7-man", w(7, "brand-nya") + 0.4, 0.45, 1.8)
for k, (i, word) in enumerate(WEIGHTS):
    pop(f"#{i}", w(7, "brand-nya") + 0.7 + k * 0.12, 0.3, 2)
    to(f"#{i}", {"y": 120, "x": -320, "rotation": -25, "opacity": 0}, w(7, word) + 0.15, 0.6, "power2.in")
sfx(w(7, "brand-nya") + 0.7, "pop.mp3", 0.25)
pop("#p7-ht", w(7, "ngerasa"), 0.4, 2.4); sfx(w(7, "ngerasa"), "sparkle.mp3", 0.22)
grow_x("#p7-ba", w(7, "manfaat"), 0.5); key(w(7, "manfaat"))
fade("#p7-ps", w(7, "personal", 2), 0.3)
grow_x("#p7-bb", w(7, "lima"), 0.7); pop("#p7-57", w(7, "lima") + 0.4, 0.45, 2); sfx(w(7, "lima"), "cha-ching-cut.mp3", 0.24)

# ---------------------------------------------------------------- P8 kolektif
NODES = [("p8-tree", 130, 560, "tree", "lingkungan", "lingkungan"), ("p8-home", 430, 850, "home", "warga sekitar", "orang"),
         ("p8-truck", 740, 560, "truck", "supplier", "sekitarnya")]
p8 = (head("p8", "Baik buat <b>sekitarnya</b>", w(8, "artinya"), 190, 86)
      + svg("".join(pline([(540, 610), (x + 95, y + 95)], INK, 8, f"{i}-ln") for i, x, y, *_ in NODES), "p8-net")
      + div("p8-shop", 445, 420, icon("shop", 190), "", "")
      + "".join(div(i, x, y, f'{icon(ic, 120)}<div class="cap" style="font-size:30px">{nm}</div>', "node2") for i, x, y, ic, nm, _ in NODES)
      + div("p8-post", 140, 1110, '<div class="pt1">KAMI PEDULI!</div><div class="pt2">kampanye besar</div>', "poster")
      + svg(pline([(150, 1120), (930, 1370)], RED, 14, "p8-k1") + pline([(930, 1120), (150, 1370)], RED, 14, "p8-k2"), "p8-ks")
      + div("p8-72", 560, 1070, "<b>72%</b> capek", "stamp", f"font-size:66px;color:{RED};border-color:{RED}")
      + div("p8-pura", 90, 1400, "sama brand yang <b>pura-pura peduli</b>", "tag", "font-size:32px")
      + div("p8-c1", 90, 1500, f'<div class="cb"></div>{icon("coin", 70)}<div>Bayar supplier <b>tepat waktu</b></div>', "task", "height:150px")
      + div("p8-c2", 90, 1670, f'<div class="cb"></div>{icon("tree", 70)}<div>Ngga buang limbah <b>sembarangan</b></div>', "task", "height:150px")
      + svg(pline([(150, 1575), (175, 1605), (225, 1540)], GREEN, 14, "p8-ck1") + pline([(150, 1745), (175, 1775), (225, 1710)], GREEN, 14, "p8-ck2"), "p8-cks"))
pop("#p8-shop", w(8, "brand") - 0.2, 0.4, 2)
for i, x, y, ic, nm, word in NODES:
    draw(f"{i}-ln", w(8, word) - 0.3, 0.3)
    pop(f"#{i}", w(8, word), 0.4, 2); key(w(8, word))
pop("#p8-post", w(8, "tujuh"), 0.45, 1.8); sfx(w(8, "tujuh"), "pop.mp3", 0.28)
stamp("#p8-72", w(8, "capek"), -6); sfx(w(8, "capek"), "error.mp3", 0.15)
type_in("#p8-pura", w(8, "pura-pura"), box=True)
draw("p8-k1", w(8, "kampanye") - 0.1, 0.25); draw("p8-k2", w(8, "kampanye") + 0.15, 0.25); sfx(w(8, "kampanye"), "glitch-1.mp3", 0.18)
to("#p8-post", {"opacity": 0.35}, w(8, "besar"), 0.4)
pop("#p8-c1", w(8, "bayar"), 0.4, 2); key(w(8, "bayar"))
draw("p8-ck1", w(8, "tepat"), 0.3); sfx(w(8, "tepat"), "ui-action-complete.mp3", 0.26)
pop("#p8-c2", w(8, "buang") - 0.2, 0.4, 2); key(w(8, "buang") - 0.2)
draw("p8-ck2", w(8, "sembarangan"), 0.3); sfx(w(8, "sembarangan"), "ui-action-complete.mp3", 0.26)

# the three layers live inside P5's package (zoom-through)
for k, (pid, nm, col, _) in enumerate(LAY):
    body = {"p6": p6, "p7": p7, "p8": p8}[pid]
    src = {"p6": None, "p7": "Havas Meaningful Brands 2023", "p8": "Havas Meaningful Brands 2023"}[pid]
    panel(pid, PX["p5"][0] + LX, PX["p5"][1] + LY0 + k * LGAP, body, src, nm, LS)

# ---------------------------------------------------------------- P9 what's in it
p9 = (head("p9", "Apa <b>untungnya</b>?", w(9, "untungnya"))
      + svg(pline([(130, 900), (360, 860), (580, 820), (800, 760), (950, 730)], GREY, 12, "p9-la")
            + pline([(130, 900), (360, 790), (580, 650), (800, 500), (950, 380)], ORANGE, 14, "p9-lb")
            + f'<line x1="110" y1="940" x2="970" y2="940" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>', "p9-ch")
      + div("p9-lpa", 720, 790, "pasar", "yr")
      + div("p9-lpb", 300, 560, "brand bermakna", "yr", f"color:{RUST}")
      + div("p9-222", 90, 330, "+222%", "hd", f"font-size:120px;color:{RUST}")
      + div("p9-cara", 90, 990, "cara ngitungnya <b>ngga dijelasin</b>", "tag", "font-size:32px")
      + div("p9-klaim", 620, 1060, "klaim Havas", "stamp", f"font-size:52px;color:{INK}")
      + divider_h("p9-div", 1190, w(9, "tapi") - 0.4)
      + shelf("p9-pl", 90, 1600)
      + pkg("p9-a", 200, 1270, 240, 330, ORANGE, ghost=False, style=f"filter:drop-shadow(0 0 30px {YELLOW})")
      + pkg("p9-b", 640, 1270, 240, 330, PURPLE, ghost=False,
            extra=f'<div id="p9-disk" class="ptag" style="position:absolute;left:-20px;top:-80px">DISKON</div>')
      + div("p9-tinggal", 90, 1660, "ngga gampang <b>ditinggal</b>", "lab", f"font-size:46px;background:{SOFTGREEN}"))
fade("#p9-ch", w(9, "performa") - 0.2, 0.2)
draw("p9-la", w(9, "performa"), 1.2); fade("#p9-lpa", w(9, "performa") + 1.0, 0.3)
draw("p9-lb", w(9, "sahamnya"), 1.3); fade("#p9-lpb", w(9, "ngungguli"), 0.3)
pop("#p9-222", w(9, "dua"), 0.5, 1.8); sfx(w(9, "dua"), "cha-ching-cut.mp3", 0.25)
type_in("#p9-cara", w(9, "cara"), box=True)
stamp("#p9-klaim", w(9, "klaim"), -6); sfx(w(9, "klaim"), "pop.mp3", 0.3)
pop("#p9-a", w(9, "brand", 3), 0.4, 2); grow_x("#p9-pl", w(9, "brand", 3) - 0.2, 0.4); pop("#p9-b", w(9, "brand", 3) + 0.15, 0.4, 2); key(w(9, "brand", 3))
pop("#p9-tinggal", w(9, "ditinggal"), 0.4, 2); key(w(9, "ditinggal"))
pop("#p9-disk", w(9, "walaupun"), 0.4, 2); sfx(w(9, "walaupun"), "cha-ching-cut.mp3", 0.2)
panel("p9", *PX["p9"], p9, "Havas Meaningful Brands 2023")

# ---------------------------------------------------------------- P10 the test
Q3 = [("p10-a", "tick", ORANGE, "Janji apa yang <b>selalu kutepati</b>?", "janji"),
      ("p10-b", "heart", BLUE, "Repot apa yang <b>kuhilangkan</b>?", "repot"),
      ("p10-c", "tree", GREEN, "Kebaikan nyata apa yang <b>kuberikan</b>?", "kebaikan")]
p10 = (head("p10", "Satu <b>tes</b> buat usahamu", w(10, "tes") - 0.3, 190, 84)
       + div("p10-q", 140, 430, 'Kalau tutup besok,<br/><b>siapa yang nyariin?</b>', "qcard", "font-size:80px;width:800px")
       + tag_in("p10-blm", 90, 910, "belum ada? cek 3 hal ini..", w(10, "kalau", 2), 34)
       + "".join(div(i, 90, 1040 + k * 230, f'{icon(ic, 80)}<div>{h}</div>', "task", f"border-left:22px solid {col}")
                 for k, (i, ic, col, h, _) in enumerate(Q3)))
pop("#p10-q", w(10, "kalau"), 0.5, 2); sfx(w(10, "kalau"), "pop.mp3", 0.3)
for i, *_, word in Q3:
    pop(f"#{i}", w(10, word), 0.4, 2); key(w(10, word))
panel("p10", *PX["p10"], p10)

# ---------------------------------------------------------------- P11 closing
p11 = (div("p11-ms", 90, 200, "Menurut saya..", "tag", "font-size:38px")
       + div("p11-h", 90, 300, "Tujuan brand bukan cuma <b>dikenal</b>..", "hd", "font-size:86px;width:900px")
       + div("p11-k", 90, 560, "tapi <b>dikangenin</b>", "stamp", f"font-size:100px;color:{RUST};border-color:{RUST}")
       + divider_h("p11-div", 800, w(11, "karena") - 0.3)
       + div("p11-r1", 90, 870, f'<div>dikenal</div><div class="arw">&#8594;</div><div><b>gampang diganti</b></div>', "rowc")
       + div("p11-r2", 90, 1060, f'<div>dikangenin</div><div class="arw">&#8594;</div><div><b>dicariin</b></div>', "rowc", f"background:{YELLOW}"))
type_in("#p11-ms", w(11, "menurut"), box=True, sound=False)
type_in("#p11-h", w(11, "tujuan"))
stamp("#p11-k", w(11, "dikangenin"), -4); sfx(w(11, "dikangenin"), "chime.mp3", 0.3)
pop("#p11-r1", w(11, "dikenal", 2), 0.4, 2); key(w(11, "dikenal", 2))
pop("#p11-r2", w(11, "dikangenin", 2), 0.4, 2); sfx(w(11, "dikangenin", 2), "sparkle.mp3", 0.25)
panel("p11", *PX["p11"], p11)

# ================================================================== aisle (world layer, under the cards)
AISLEW = 70


def aisle(rid, pts, t, dur):
    L = sum(math.hypot(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(pts, pts[1:])) + 2
    LINES[rid] = L
    d = " ".join(f"{a},{b}" for a, b in pts)
    WORLD.insert(0, f'<svg class="road" viewBox="0 0 1 1" style="left:0;top:0;width:1px;height:1px;overflow:visible">'
                    f'<polyline id="{rid}" points="{d}" fill="none" stroke="{WOOD}" stroke-width="{AISLEW}" stroke-linecap="round" '
                    f'stroke-linejoin="round" stroke-dasharray="{L:.0f} {L:.0f}" stroke-dashoffset="{L:.0f}" opacity=".75"/></svg>')
    draw(rid, t, dur, "power1.inOut")


def ctr(pid):
    x, y = PX[pid]
    return x + W / 2, y + H / 2


# ================================================================== ending: everything dims, the package stays lit
VEIL_T = w(11, "bakal") - 0.2
for pid in ["p1", "p2", "p3", "p4", "p9", "p10", "p11"]:
    x, y = PX[pid]
    WORLD.append(div(f"veil-{pid}", x - 20, y - 20, "", "veil"))
    fade(f"#veil-{pid}", VEIL_T + 0.6, 0.8)
to("#p5-pkg", {"boxShadow": f"0 0 220px 90px {YELLOW}"}, VEIL_T + 0.8, 1.0, "power2.out")

# ---------------------------------------------------------------- HUD: rubric tag + end card
HUD.append('<div id="hud-tag" class="rubrik">SELANCAR</div>')
pop("#hud-tag", 0.05, 0.4, 2)
to("#hud-tag", {"opacity": 0}, 2.6, 0.4, "power1.in")
HUD.append(div("hud-ph", 90, 1420, '<img src="assets/images/vatih-foto.jpg" alt="" />', "photo"))
HUD.append(div("hud-end", 470, 1490, "Sampai jumpa<br/>di video<br/>berikutnya.", "hd", f"font-size:62px;width:520px;color:{INK};"
               f"-webkit-text-stroke:14px {PAPER};paint-order:stroke fill"))
pop("#hud-ph", w(11, "sampai") - 0.3, 0.45, 1.8)
type_in("#hud-end", w(11, "sampai"))

# ================================================================== camera path
L5x, L5y = PX["p5"]


def lay_fit(k):
    return (L5x + LX + W * LS / 2, L5y + LY0 + k * LGAP + H * LS / 2, math.log(0.92 / LS))


for pid in PX:
    PANELS[pid] = (*PX[pid], 1.0)
cam_start(fit("p1"))
go("p2", 2); aisle("ai-12", [(1080, 960), (1400, 960)], ls(2) - 0.55, 0.9)
go("p3", 3); aisle("ai-23", [(2480, 960), (2800, 960)], ls(3) - 0.55, 0.9)
go("p4", 4, 1.6, -0.5); aisle("ai-34", [(3340, 1920), (3340, 2300)], ls(4) - 0.55, 0.9)
go("p5", 5, 1.5, -0.5); aisle("ai-45", [(2800, 3260), (2480, 3260)], ls(5) - 0.55, 0.9)
move(ls(6) - 1.0, lay_fit(0), 1.4, 0)                  # zoom-through into the package, first layer
move(ls(7) - 0.6, lay_fit(1), 1.0, -0.25)
move(ls(8) - 0.6, lay_fit(2), 1.0, -0.25)
go("p9", 9, 2.0, -0.6, 0.7); aisle("ai-59", [(1400, 3260), (1080, 3260)], ls(9) - 0.7, 0.9)
go("p10", 10, 1.4, -0.5); aisle("ai-910", [(540, 4220), (540, 4600)], ls(10) - 0.55, 0.9)
go("p11", 11, 1.4, -0.5); aisle("ai-1011", [(1080, 5560), (1400, 5560)], ls(11) - 0.55, 0.9)
END_S = 0.235
move(VEIL_T, (1940, 3420, math.log(END_S)), 2.0, 0, "power2.inOut")   # whole aisle, one trail
if STATE["t"] < TOTAL:
    CAM.append([STATE["t"], TOTAL, STATE["c"], STATE["c"], 0, "none"])

cam_js = json.dumps([[round(a, 3), round(b, 3), [round(v, 4) for v in f], [round(v, 4) for v in t], arc, e] for a, b, f, t, arc, e in CAM])

# ================================================================== write board composition
CSS = f"""
@font-face {{ font-family: "Rubik"; src: url("assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
@font-face {{ font-family: "Open Sans"; src: url("assets/fonts/open-sans.woff2") format("woff2"); font-weight: 300 800; }}
#board-root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #e9dfc3; font-family: "Open Sans", sans-serif; color: {INK}; }}
#world {{ position: absolute; left: 0; top: 0; width: 1px; height: 1px; transform-origin: 0 0; }}
#bg {{ position: absolute; left: -8000px; top: -6000px; width: 22000px; height: 24000px; background-color: #ede3c8;
  background-image: linear-gradient(rgba(43,33,24,.07) 4px, transparent 4px), linear-gradient(90deg, rgba(43,33,24,.07) 4px, transparent 4px);
  background-size: 120px 120px; }}
.road {{ position: absolute; overflow: visible; }}
.pw {{ position: absolute; }}
.pn {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform-origin: 0 0; background: {PAPER}; border: 10px solid {INK};
  border-radius: 44px; box-shadow: 22px 22px 0 rgba(43,33,24,.16); overflow: hidden; }}
.pn > div {{ position: absolute; }}
.sv {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; }}
.ribbon {{ left: 80px; top: 70px; padding: 10px 26px; border-radius: 14px; color: #fff; font: 900 34px "Rubik"; letter-spacing: .12em; border: 5px solid {INK}; }}
.hd {{ font-family: "Rubik"; font-weight: 900; letter-spacing: -.02em; line-height: 1.04; color: {INK}; }}
.hd b, .lab b, .fact b, .hq b, .task b, .rowc b {{ color: {RUST}; }}
.lab {{ display: inline-block; padding: 14px 28px 16px; border-radius: 22px; background: {PAPER}; color: {INK}; font: 800 44px/1.15 "Rubik"; border: 6px solid {INK}; white-space: nowrap; }}
.tag {{ padding: 12px 24px; border-radius: 16px; background: {INK}; color: #fff; font: 700 34px/1.2 "Open Sans", sans-serif; white-space: nowrap; }}
.tag b {{ color: {YELLOW}; }}
.stamp {{ padding: 10px 30px; border: 10px solid {INK}; border-radius: 18px; font-family: "Rubik"; font-weight: 900; letter-spacing: .02em; line-height: 1;
  background: rgba(253,249,218,.9); text-align: center; white-space: nowrap; }}
.stamp b {{ color: inherit; }}
.sbar {{ width: 900px; height: 120px; border: 8px solid {INK}; border-radius: 64px; background: #fff; display: flex; align-items: center; gap: 22px; padding: 0 36px;
  box-shadow: 12px 12px 0 rgba(43,33,24,.14); }}
.sbar > div:first-of-type {{ font: 600 38px "Open Sans", sans-serif; white-space: nowrap; }}
#p1-cur {{ width: 5px; height: 54px; background: {INK}; margin-left: -14px; }}
.qcard {{ width: 740px; padding: 40px 50px; border: 8px solid {INK}; border-radius: 34px; background: {YELLOW}; font: 900 96px/1.05 "Rubik"; transform: rotate(2deg); }}
.qcard b {{ color: {RED}; }}
.plank {{ height: 30px; background: {WOOD}; border: 7px solid {INK}; border-radius: 10px; box-shadow: 0 14px 0 rgba(43,33,24,.14); }}
.pkg {{ line-height: 0; }}
.bigpkg {{ width: 300px; height: 1290px; border: 10px solid {INK}; border-radius: 36px; background: #ffd9a8;
  box-shadow: 0 0 60px 18px {YELLOW}; }}
.layl {{ display: flex; align-items: center; gap: 20px; padding: 16px 30px; border: 8px solid; border-radius: 26px; background: #fff; font: 900 56px "Rubik"; }}
.browser {{ width: 900px; height: 520px; border: 8px solid {INK}; border-radius: 30px; background: #fff; overflow: hidden; box-shadow: 12px 12px 0 rgba(43,33,24,.14); text-align: center; }}
.bbar {{ height: 76px; background: #efe5c9; border-bottom: 6px solid {INK}; display: flex; align-items: center; gap: 12px; padding: 0 24px; }}
.bbar i {{ width: 22px; height: 22px; border-radius: 50%; border: 4px solid {INK}; background: #fff; display: inline-block; }}
.burl {{ margin-left: 16px; flex: 1; height: 48px; border-radius: 24px; background: #fff; border: 4px solid {INK}; font: 600 28px/40px "Open Sans"; text-align: left; padding-left: 22px; color: {GREEN}; }}
.hv {{ margin-top: 70px; font: 900 150px/1 "Rubik"; letter-spacing: .06em; }}
.mb {{ margin-top: 14px; font: 800 52px "Rubik"; color: {RUST}; }}
.yr {{ font: 800 40px "Rubik"; color: rgba(43,33,24,.75); }}
.dotb {{ width: 48px; height: 48px; border-radius: 50%; background: {RUST}; border: 6px solid {INK}; }}
.cv {{ width: 200px; font: 900 64px "Rubik"; text-align: center; }}
.fact {{ display: flex; align-items: center; gap: 26px; padding: 22px 34px; border: 6px solid {INK}; border-radius: 26px; background: #fff; font: 800 46px/1.15 "Rubik"; box-shadow: 10px 10px 0 rgba(43,33,24,.12); white-space: nowrap; }}
.fact span {{ font: 600 32px/1.2 "Open Sans", sans-serif; }}
.ptag {{ padding: 10px 22px; border-radius: 14px; background: {YELLOW}; border: 6px solid {INK}; font: 900 38px/1.1 "Rubik"; white-space: nowrap; line-height: 1.1; transform: rotate(-6deg); }}
.card2 {{ width: 420px; height: 330px; border: 6px solid {INK}; border-radius: 26px; background: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 24px; }}
.soap {{ width: 240px; height: 140px; border-radius: 70px; border: 8px solid {INK}; }}
.cap {{ font: 800 40px/1.15 "Rubik"; text-align: center; }}
.weight {{ width: 160px; height: 84px; background: {GREY}; border: 7px solid {INK}; border-radius: 14px; }}
.hbar {{ height: 110px; border: 6px solid {INK}; border-radius: 18px; }}
.hbar .bl {{ position: absolute; left: 24px; top: 26px; font: 900 40px "Rubik"; color: {INK}; white-space: nowrap; }}
.node2 {{ width: 190px; display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 18px 8px; background: #fff; border: 6px solid {INK}; border-radius: 26px; }}
.poster {{ width: 800px; height: 260px; border: 8px solid {INK}; border-radius: 20px; background: {PINK}; text-align: center; padding-top: 40px; transform: rotate(-2deg); }}
.poster .pt1 {{ font: 900 96px/1 "Rubik"; color: #fff; -webkit-text-stroke: 10px {INK}; paint-order: stroke fill; }}
.poster .pt2 {{ margin-top: 14px; font: 700 36px "Open Sans"; }}
.task {{ width: 900px; height: 180px; display: flex; align-items: center; gap: 30px; padding: 0 36px; border: 6px solid {INK}; border-radius: 26px; background: #fff;
  font: 800 42px/1.15 "Rubik"; box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
.cb {{ flex: none; width: 80px; height: 80px; border: 7px solid {INK}; border-radius: 16px; }}
.rowc {{ width: 900px; display: flex; align-items: center; gap: 24px; padding: 26px 34px; border: 6px solid {INK}; border-radius: 26px; background: #fff; font: 800 52px "Rubik"; }}
.rowc .arw {{ font-size: 64px; }}
.veil {{ position: absolute; width: 1120px; height: 1960px; border-radius: 50px; background: rgba(233,223,195,.88); }}
.photo {{ width: 340px; height: 340px; border-radius: 50%; overflow: hidden; border: 10px solid {INK}; box-shadow: 12px 12px 0 rgba(43,33,24,.16); }}
.photo img {{ width: 100%; height: 100%; object-fit: cover; }}
.src {{ right: 50px; bottom: 30px; z-index: 50; padding: 2px 12px; border-radius: 10px; background: rgba(253,249,218,.92); font: 600 24px "Open Sans"; color: rgba(43,33,24,.6); }}
.src b {{ font-weight: 800; color: rgba(43,33,24,.75); }}
#board-root > div:not(#world) {{ position: absolute; }}
.rubrik {{ left: 60px; top: 60px; padding: 12px 30px; border-radius: 16px; background: {RUST}; color: #fff; font: 900 40px "Rubik"; letter-spacing: .14em; border: 5px solid {INK}; }}
"""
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
          world.style.transform = "translate(" + (540 - cx * s).toFixed(2) + "px," + (960 - cy * s).toFixed(2) + "px) scale(" + s.toFixed(5) + ")";
        }}
        applyCam(0);
        tl.to(cam, {{ t: {TOTAL}, duration: {TOTAL}, ease: "none", onUpdate: () => applyCam(cam.t) }}, 0);
"""

board = f"""<!doctype html>
<!-- Generated by tools/build.py: edit there, not here. The whole film is one infinite canvas. -->
<html lang="id">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{CSS}</style>
  </head>
  <body>
    <div id="board-root" data-composition-id="board" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920" data-layout-allow-overflow data-layout-allow-overlap>
      <div id="world"><div id="bg"></div>
{chr(10).join(WORLD)}
      </div>
{chr(10).join(HUD)}
    </div>
    <script>
      (function () {{
        const tl = gsap.timeline({{ paused: true }});
        {camera_js}
        {chr(10).join("        " + j for j in JS)}
        window.__timelines = window.__timelines || {{}};
        window.__timelines["board"] = tl;
      }})();
    </script>
  </body>
</html>
"""
(ROOT / "compositions").mkdir(exist_ok=True)
for _eid, _t in TYPED.items():
    board, _n = split_chars(board, _eid)
    board = board.replace(f"__ST_{_eid}__", str(round(min(0.04, 1.0 / max(1, _n)), 4)))
(ROOT / "compositions/board.html").write_text(board, encoding="utf-8")

# ================================================================== root
DUR = {"whoosh.mp3": 0.57, "whoosh-short.mp3": 0.57, "pop.mp3": 0.72, "typing-cut.mp3": 1.08, "key-press.mp3": 0.4, "error.mp3": 1.62,
       "ui-action-complete.mp3": 1.0, "cha-ching-cut.mp3": 1.8, "chime.mp3": 1.5, "glitch-1.mp3": 0.6, "notification.mp3": 1.0, "sparkle.mp3": 1.2}
lanes, rows = [], []
for i, (t, f, v, d) in enumerate(sorted(SFX, key=lambda x: x[0])):
    d = d or DUR[f]
    k = next((j for j, e in enumerate(lanes) if e <= t), None)
    if k is None:
        lanes.append(0)
        k = len(lanes) - 1
    lanes[k] = t + d
    rows.append(f'      <audio id="sfx-{i + 1}" data-start="{t}" data-duration="{d}" data-track-index="{12 + k}" data-volume="{v}" src="assets/sfx/{f}"></audio>')

(ROOT / "index.html").write_text(f"""<!doctype html>
<html lang="id" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #e9dfc3; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #e9dfc3; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <div id="board" class="clip" data-composition-id="board" data-composition-src="compositions/board.html" data-start="0" data-duration="{TOTAL}" data-track-index="0" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
      <audio id="vo" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1" src="assets/voice/vo.wav"></audio>
{chr(10).join(rows)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""", encoding="utf-8")
print(f"board: {len(PANELS)} panels, {len(JS)} tweens, {len(CAM)} camera segments, {len(SFX)} sfx, total {TOTAL}s")

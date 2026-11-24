"""Episode 09 "Cara Pengusaha Ngecilin Pajak" (Selancar, Reels 9:16).

One infinite canvas shaped like a road map: the search bar (P1) leads down to a fork (P2) that splits into
three roads. Jalur terang (P3-P6) on the left, abu-abu (P7, P9) in the middle, gelap (P10, P11) on the right.
Every VO block is a 1080x1920 card beside its road and one camera glides between them without a cut.
P8 sits inside P7 (zoom-through). At block 12 the camera pulls back over the three roads and a hand-drawn
line splits "nyata" from "di atas kertas"; at the very end it pulls back again over the whole map.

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
ROADS = {"netral": "#d3c497", "terang": GREEN, "abu": "#9a9083", "gelap": "#4a3434"}
JALUR = {"terang": ("JALUR TERANG", GREEN), "abu": ("JALUR ABU-ABU", "#8a8075"), "gelap": ("JALUR GELAP", "#4a3434")}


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
    tw(f"#{lid}", {"strokeDashoffset": round(LINES[lid], 1)}, {"strokeDashoffset": 0}, t, dur, ease)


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


# ================================================================== the map
# Columns: terang x=0, abu-abu x=1500, gelap x=3000. Rows step 2300 (card 1920 + gap 380).
CX = {"terang": 0, "abu": 1500, "gelap": 3000}
RY = [0, 2300, 4600, 6900, 9200, 11500, 13900]

# ---------------------------------------------------------------- P1 hook (search)
q = "cara pengusaha mengurangi pajak"
type_on("#p1-q", 0.25, len(q)); typing(0.25, 1.0)
p1 = (div("p1-bar", 90, 200, f'{icon("search", 56)}<div id="p1-q">{q}</div><div id="p1-cur"></div>', "sbar")
      + div("p1-f1", 90, 420, f'{icon("shop", 96)}<div>Omzet <b>miliaran</b></div>', "fact", "font-size:64px")
      + div("p1-f2", 90, 610, f'{icon("bill", 96)}<div>Pajak <b>jutaan</b><br/><span>setahun</span></div>', "fact", "font-size:64px")
      + div("p1-ok", 90, 860, "✓ ngga ngelanggar aturan", "lab", f"font-size:44px;background:{SOFTGREEN}")
      + divider_h("p1-div", 1020, w(1, "sisi") - 0.3)
      + div("p1-f3", 90, 1080, "Ada juga yang <b>ngecilin pajak</b>..", "lab", "font-size:44px")
      + div("p1-jail", 90, 1210, "berakhir di kejaksaan", "stamp", f"font-size:60px;color:{RED};border-color:{RED}")
      + div("p1-qcard", 170, 1430, 'Bedanya<br/><b>di mana?</b>', "qcard"))
pop("#p1-f1", w(1, "omzetnya"), 0.45, 1.8); key(w(1, "omzetnya"))
pop("#p1-f2", w(1, "pajaknya"), 0.45, 1.8); key(w(1, "pajaknya"))
pop("#p1-ok", w(1, "ngelanggar"), 0.4, 2); sfx(w(1, "ngelanggar"), "ui-action-complete.mp3", 0.3)
pop("#p1-f3", w(1, "ngecilin"), 0.4, 2); key(w(1, "ngecilin"))
stamp("#p1-jail", w(1, "kejaksaan"), -4); sfx(w(1, "kejaksaan"), "error.mp3", 0.16)
pop("#p1-qcard", w(1, "bedanya"), 0.45, 2); sfx(w(1, "bedanya"), "pop.mp3", 0.3)
panel("p1", CX["abu"], RY[0], p1)

# ---------------------------------------------------------------- P2 fork
RES = [("p2-r1", "pajak.go.id", "Fasilitas pajak buat <b>UMKM</b>", "artikel"),
       ("p2-r2", "konsultan pajak", "Tips <b>legal</b> hemat pajak", "tips"),
       ("p2-r3", "berita", "Tersangka pajak diserahkan ke <b>kejaksaan</b>", "berita")]
FORK = {"terang": (240, GREEN), "abu": (540, "#8a8075"), "gelap": (840, "#4a3434")}
p2 = (head("p2", "Hasil <b>pencarian</b>", w(2, "begitu"), 170)
      + "".join(div(i, 90, 340 + k * 200, f'<div class="url">{u}</div><div class="rt">{h}</div>', "res") for k, (i, u, h, _) in enumerate(RES))
      + svg(pline([(540, 960), (540, 1030)], INK, 14, "p2-stem")
            + "".join(pline([(540, 1030), (x, 1150)], c, 14, f"p2-fk-{j}") for j, (x, c) in FORK.items()), "p2-fork")
      + vstack("p2-stack", 90, 1210, [("p2-l1", f'<i class="dot" style="background:{GREEN}"></i>Terang.. <b>dikasih negara</b>', w(2, "terang"), SOFTGREEN),
                                      ("p2-l2", '<i class="dot" style="background:#8a8075"></i>Abu-abu.. <b>sah di atas kertas</b>', w(2, "abu-abu"), "#e6e0d4"),
                                      ("p2-l3", '<i class="dot" style="background:#4a3434"></i>Gelap.. <b>pidana</b>', w(2, "gelap"), SOFTRED)], 28, 900, 46))
for i, _, _, word in RES:
    drop(f"#{i}", w(2, word)); key(w(2, word))
draw("p2-stem", w(2, "dipetain"), 0.3)
for k, j in enumerate(FORK):
    draw(f"p2-fk-{j}", w(2, "tiga") + k * 0.12, 0.45)
panel("p2", CX["abu"], RY[1], p2)

# ---------------------------------------------------------------- P3 terang 1, PPh final 0.5%
CALC = [("p3-c1", "omzet", "Rp1.000 jt", w(3, "satu")),
        ("p3-c2", "− bebas", "Rp500 jt", w(3, "setahun", 2)),
        ("p3-c3", "× tarif", "0,5%", w(3, "pajaknya", 2))]
p3 = (head("p3", "Pajak <b>UMKM</b>", w(3, "pertama"))
      + div("p3-f", 90, 330, f'{icon("shop", 80)}<div>omzet di bawah <b>Rp4,8 M</b><br/><span>setahun</span></div>', "fact")
      + div("p3-ring", 90, 540, '<div class="big">0,5%</div><div class="small">dari omzet</div>', "ring")
      + div("p3-perorangan", 520, 600, "khusus usaha<br/><b>perorangan</b>..", "hd", "font-size:58px")
      + div("p3-free", 520, 790, "Rp500 jt pertama<br/><b>ngga kena pajak</b>", "lab", f"font-size:40px;background:{YELLOW};white-space:normal;width:470px")
      + div("p3-calc", 90, 1020, '<div id="p3-ct">Warung, omzet <b>Rp1 M</b> setahun</div>'
            + "".join(f'<div id="{i}" class="crow"><span>{a}</span><b>{b}</b></div>' for i, a, b, _ in CALC)
            + '<div id="p3-c4" class="crow tot"><span>= pajak</span><b>Rp2,5 jt</b></div>', "calc")
      + div("p3-pp", 90, 1640, "PP 20/2026.. <b>tanpa batas waktu</b>", "stamp", f"font-size:46px;color:{GREEN};border-color:{GREEN}"))
pop("#p3-f", w(3, "omzet"), 0.4, 2); key(w(3, "omzet"))
pop("#p3-ring", w(3, "setengah"), 0.5, 1.8); sfx(w(3, "setengah"), "pop.mp3", 0.3)
type_in("#p3-perorangan", w(3, "khusus"))
pop("#p3-free", w(3, "lima"), 0.4, 2); key(w(3, "lima"))
fade("#p3-calc", w(3, "warung") - 0.1, 0.25)
type_in("#p3-ct", w(3, "warung"))
for i, _, _, t in CALC:
    rise(f"#{i}", t, 20, 0.3); key(t)
pop("#p3-c4", w(3, "dua"), 0.45, 2); sfx(w(3, "dua"), "cha-ching-cut.mp3", 0.3)
stamp("#p3-pp", w(3, "tanpa"), -3); sfx(w(3, "tanpa"), "pop.mp3", 0.3)
panel("p3", CX["terang"], RY[2], p3, "DJP (pajak.go.id), Ortax, DDTC", "terang")

# ---------------------------------------------------------------- P4 terang 2, Pasal 31E
BASE = 1520
p4 = (head("p4", "Diskon buat <b>PT</b>", w(4, "kalo"))
      + div("p4-f", 90, 330, f'{icon("factory", 80)}<div>Tarif normal <b>22%</b><br/><span>dari laba</span></div>', "fact")
      + div("p4-st", 90, 540, "Pasal 31E.. diskon <b>50%</b>", "stamp", f"font-size:62px;color:{GREEN};border-color:{GREEN}")
      + tag_in("p4-syarat", 90, 700, "syarat.. omzet di bawah <b>Rp50 M</b>", w(4, "syaratnya"))
      + div("p4-ex", 90, 820, "Misal omzet <b>Rp4 M</b>, laba <b>Rp400 jt</b>", "lab", "font-size:42px")
      + div("p4-b1", 200, BASE - 520, '<div class="bv">Rp88 jt</div>', "bar", f"height:520px;background:{GREY}")
      + div("p4-b2", 600, BASE - 260, '<div class="bv">Rp44 jt</div>', "bar", f"height:260px;background:{GREEN}")
      + div("p4-base", 120, BASE, "", "base")
      + div("p4-l1", 200, BASE + 24, "tarif normal", "bcap")
      + div("p4-l2", 600, BASE + 24, "pakai 31E", "bcap")
      + div("p4-spt", 90, 1680, "✓ tanpa permohonan, langsung di <b>SPT</b>", "lab", f"font-size:40px;background:{SOFTGREEN}"))
pop("#p4-f", w(4, "tarif"), 0.4, 2); key(w(4, "tarif"))
stamp("#p4-st", w(4, "pasal"), -3); sfx(w(4, "pasal"), "pop.mp3", 0.3)
pop("#p4-ex", w(4, "misal"), 0.4, 2); key(w(4, "misal"))
grow_x("#p4-base", w(4, "misal") + 0.3, 0.5)
grow_y("#p4-b1", w(4, "harusnya"), 0.6); fade("#p4-l1", w(4, "harusnya"), 0.3); key(w(4, "harusnya"))
grow_y("#p4-b2", w(4, "empat", 3), 0.6); fade("#p4-l2", w(4, "empat", 3), 0.3); sfx(w(4, "empat", 3), "cha-ching-cut.mp3", 0.3)
pop("#p4-spt", w(4, "ngajuin"), 0.4, 2); sfx(w(4, "ngajuin"), "ui-action-complete.mp3", 0.3)
panel("p4", CX["terang"], RY[3], p4, "DDTC (UU PPh Pasal 31E)", "terang")

# ---------------------------------------------------------------- P5 terang 3, deductible costs
OK = [("p5-g1", "Gaji karyawan", "gaji"), ("p5-g2", "Sewa", "sewa"), ("p5-g3", "Iklan", "iklan"),
      ("p5-g4", "Makan siang tim", "makan"), ("p5-g5", "Jamu klien", "jamu")]
p5 = (head("p5", "Yang sering kelewat.. <b>biaya</b>", w(5, "ketiga"), 190, 84)
      + tag_in("p5-laba", 90, 420, "pajak PT dihitung dari <b>laba</b>, bukan omzet", w(5, "pajak"), 32)
      + div("p5-L", 90, 540, f'<div class="bh" style="background:{GREEN}">✓ buat usaha</div>', "basket")
      + div("p5-R", 570, 540, f'<div class="bh" style="background:{RED}">✗ pribadi</div>', "basket")
      + "".join(div(i, 115, 660 + k * 125, f'{icon("bill", 48)}<span>{h}</span>', "receipt") for k, (i, h, _) in enumerate(OK))
      + div("p5-nom", 115, 1300, "dicatat di <b>daftar nominatif</b>", "tag", "font-size:28px")
      + div("p5-x1", 595, 660, f'{icon("suitcase", 48)}<span>Liburan<br/>keluarga</span>', "receipt", "height:150px")
      + div("p5-x1t", 595, 830, "dicatat jadi<br/><b>biaya kantor</b>", "tag", "font-size:28px;white-space:normal;width:370px")
      + svg(pline([(600, 655), (955, 815)], RED, 16, "p5-s1") + pline([(955, 655), (600, 815)], RED, 16, "p5-s2"), "p5-strike")
      + div("p5-cor", 595, 1000, "dicoret", "stamp", f"font-size:60px;color:{RED};border-color:{RED}"))
fade("#p5-L", w(5, "boleh") - 0.05, 0.3); key(w(5, "boleh"))
for i, _, word in OK:
    drop(f"#{i}", w(5, word)); key(w(5, word))
type_in("#p5-nom", w(5, "dicatat"), box=True)
fade("#p5-R", w(5, "ngga"), 0.3); key(w(5, "ngga"))
drop("#p5-x1", w(5, "liburan")); key(w(5, "liburan"))
type_in("#p5-x1t", w(5, "dicatat", 2), box=True)
draw("p5-s1", w(5, "dicoret") - 0.25, 0.25); draw("p5-s2", w(5, "dicoret"), 0.25)
stamp("#p5-cor", w(5, "dicoret") + 0.2, -6); sfx(w(5, "dicoret"), "error.mp3", 0.18)
panel("p5", CX["terang"], RY[4], p5, "UU PPh Pasal 6 &amp; 9, DDTC", "terang")

# ---------------------------------------------------------------- P6 terang 4, rarely used
RARE = [("p6-f1", "calendar", "Rugi dibawa <b>5 tahun</b>", "ngurangin laba tahun depan", "rugi"),
        ("p6-f2", "folded-hands", "Zakat lewat <b>BAZNAS</b>", "ngurangin penghasilan kena pajak", "zakat"),
        ("p6-f3", "microscope", "Biaya <b>penelitian</b>", "dihitung sampai 300%", "penelitian")]
p6 = (head("p6", "Yang <b>jarang</b> dipake", w(6, "masih"))
      + "".join(div(i, 90, 360 + k * 260, f'{icon(ic, 100)}<div>{h}<br/><span>{s}</span></div>', "fact", "width:900px")
                for k, (i, ic, h, s, _) in enumerate(RARE))
      + div("p6-legal", 190, 1250, 'LEGAL<div class="sub">insentif dari negara</div>', "stamp", f"font-size:150px;color:{GREEN};border-color:{GREEN}"))
for i, *_, word in RARE:
    pop(f"#{i}", w(6, word), 0.4, 2); key(w(6, word))
stamp("#p6-legal", w(6, "legal"), -6); sfx(w(6, "legal"), "chime.mp3", 0.3)
panel("p6", CX["terang"], RY[5], p6, "DDTC, CNBC Indonesia", "terang")

# ---------------------------------------------------------------- P7 abu-abu 1, firm splitting
SHOPS = [("p7-s1", 90, 330, "sendiri", "dipecah"), ("p7-s2", 560, 330, "istri", "istri"),
         ("p7-s3", 90, 640, "anak", "anak"), ("p7-s4", 560, 640, "saudara", "saudara")]
p7 = (head("p7", "Pecah <b>usaha</b>", w(7, "pecah"))
      + div("p7-big", 290, 340, f'{icon("shop", 300)}<div class="cap">omzet <b>&gt; Rp4,8 M</b></div>', "shopbox", "width:500px;height:520px")
      + "".join(div(i, x, y, f'{icon("shop", 110)}<div class="cap">Rp4,7 M</div><div class="nm">a.n. {nm}</div>', "shopbox")
                for i, x, y, nm, _ in SHOPS)
      + div("p7-kecil", 90, 960, "masing-masing <b>tetep kecil</b>", "lab", "font-size:42px")
      + div("p7-n1", 90, 1110, "<b>14</b> wajib pajak", "hd", "font-size:66px")
      + div("p7-n2", 90, 1200, "megang <b>51 UMKM</b>", "hd", "font-size:66px")
      + div("p7-n3", 90, 1330, "1 orang.. <b>50 UMKM</b>", "lab", f"font-size:44px;background:{YELLOW}")
      + div("p7-zoom", 690, 1180, "kenapa?", "tag", "font-size:30px"))
pop("#p7-big", w(7, "omzetnya"), 0.45, 1.8); key(w(7, "omzetnya"))
to("#p7-big", {"scale": 0, "opacity": 0, "transformOrigin": "50% 50%"}, w(7, "dipecah") - 0.1, 0.3)
pop("#p7-s1", w(7, "dipecah") + 0.1, 0.4, 2); sfx(w(7, "dipecah"), "glitch-1.mp3", 0.2)
for i, *_, word in SHOPS[1:]:
    pop(f"#{i}", w(7, word), 0.4, 2); key(w(7, word))
type_in("#p7-kecil", w(7, "masing-masing"), box=True)
type_in("#p7-n1", w(7, "empat"))
type_in("#p7-n2", w(7, "megang"))
pop("#p7-n3", w(7, "bahkan"), 0.45, 2); sfx(w(7, "bahkan"), "pop.mp3", 0.3)
panel("p7", CX["abu"], RY[2], p7, "DDTC (data DJP)", "abu")

# ---------------------------------------------------------------- P8 abu-abu 2 (inside P7, zoom-through)
P8X, P8Y, P8S = 690, 1250, 0.3
MINI = [(90, "p8-m1"), (320, "p8-m2"), (550, "p8-m3"), (780, "p8-m4")]
p8 = (head("p8", "Kenapa <b>abu-abu</b>?", ls(8) + 0.05)
      + "".join(div(i, x, 330, f'{icon("shop", 100)}<div class="cap" style="font-size:30px">Rp4,7 M</div>', "shopbox", "width:210px;height:200px")
                for x, i in MINI)
      + tag_in("p8-sah", 90, 570, "sah.. <b>di atas kertas</b>", w(8, "sah"))
      + svg("".join(pline([(x + 105, 650), (540, 760)], RED, 7, f"p8-t{k}") for k, (x, _) in enumerate(MINI)), "p8-thr")
      + svg(person(540, 780, 1.0), "p8-man")
      + div("p8-own", 340, 1060, "pemilik <b>aslinya sama</b>", "tag", "font-size:34px")
      + div("p8-barw", 90, 1200, '<div id="p8-fill"></div><div class="lim"></div><div class="limt">batas Rp4,8 M</div><div class="tot">digabung Rp18,8 M</div>', "barw")
      + div("p8-gone", 90, 1420, "fasilitas 0,5% <b>hilang</b>", "stamp", f"font-size:58px;color:{RED};border-color:{RED}")
      + div("p8-plus", 90, 1580, "+ kekurangan pajak + <b>sanksi</b>", "lab", "font-size:42px")
      + div("p8-bill", 90, 1720, "hemat.. jadi <b>tagihan</b>", "lab", f"font-size:42px;background:{SOFTRED}"))
for k, (_, i) in enumerate(MINI):
    pop(f"#{i}", w(8, "tiap") + k * 0.12, 0.35, 2)
key(w(8, "tiap"))
for k in range(4):
    draw(f"p8-t{k}", w(8, "ngegabungin") + k * 0.1, 0.4)
pop("#p8-man", w(8, "pemilik"), 0.45, 1.8); sfx(w(8, "pemilik"), "pop.mp3", 0.3)
type_in("#p8-own", w(8, "orang"), box=True)
fade("#p8-barw", w(8, "begitu") - 0.1, 0.25)
grow_x("#p8-fill", w(8, "digabung"), 0.8)
stamp("#p8-gone", w(8, "hilang"), -3); sfx(w(8, "hilang"), "error.mp3", 0.18)
pop("#p8-plus", w(8, "kekurangan"), 0.4, 2); key(w(8, "kekurangan"))
pop("#p8-bill", w(8, "hemat"), 0.4, 2); key(w(8, "hemat"))
panel("p8", CX["abu"] + P8X, RY[2] + P8Y, p8, "DDTC (DJP)", "abu", P8S)
pop("#p8", w(7, "sekaligus") + 0.2, 0.45, 1.8); fade("#p7-zoom", w(7, "sekaligus") + 0.3, 0.3)

# ---------------------------------------------------------------- P9 abu-abu 3, transfer pricing
COINS = ["p9-k1", "p9-k2", "p9-k3"]
p9 = (head("p9", "Versi <b>raksasa</b>", w(9, "level"))
      + div("p9-tp", 90, 330, "transfer pricing", "lab", f"font-size:48px;background:{YELLOW}")
      + div("p9-a", 90, 480, f'{icon("factory", 110)}<div>Indonesia<br/><b>pajak 22%</b></div>', "node")
      + div("p9-b", 570, 1000, f'{icon("globe", 110)}<div>Negara<br/><b>pajak rendah</b></div>', "node")
      + svg(arrow_svg(330, 770, 770, 990, RED, 10, True), "p9-arr")
      + "".join(div(i, 300, 720, icon("coin", 70), "", "") for i in COINS)
      + div("p9-harga", 90, 860, "harga <b>diatur</b>", "lab", "font-size:42px")
      + div("p9-bocor", 90, 1300, "DJP.. salah satu penyebab utama<br/><b>pajak perusahaan bocor</b>", "lab", "font-size:40px;white-space:normal;width:900px")
      + div("p9-glob", 90, 1520, f'{icon("shield", 90)}<div>Pajak minimum global <b>15%</b><br/><span>sejak 2025, buat grup raksasa</span></div>', "fact", "width:900px")
      + div("p9-min", 690, 950, "min. 15%", "stamp", f"font-size:48px;color:{GREEN};border-color:{GREEN}"))
type_in("#p9-tp", w(9, "transfer"), box=True)
pop("#p9-a", w(9, "grup"), 0.4, 2); key(w(9, "grup"))
pop("#p9-harga", w(9, "harga"), 0.4, 2); key(w(9, "harga"))
dash_draw("p9-arr", w(9, "labanya") - 0.3, 320, 790, 12, 0.5)
pop("#p9-b", w(9, "negara"), 0.4, 2); key(w(9, "negara"))
for k, c in enumerate(COINS):
    pop(f"#{c}", w(9, "numpuk") + k * 0.25, 0.25, 2)
    to(f"#{c}", {"x": 400, "y": 300, "opacity": 0.0}, w(9, "numpuk") + k * 0.25 + 0.2, 0.9, "power1.in")
sfx(w(9, "numpuk"), "cha-ching-cut.mp3", 0.25)
pop("#p9-bocor", w(9, "penyebab"), 0.4, 2); key(w(9, "penyebab"))
pop("#p9-glob", w(9, "minimum"), 0.45, 2); key(w(9, "minimum"))
stamp("#p9-min", w(9, "diparkir"), -8); sfx(w(9, "diparkir"), "pop.mp3", 0.3)
panel("p9", CX["abu"], RY[3], p9, "DDTC, PMK 136/2024", "abu")

# ---------------------------------------------------------------- P10 gelap 1, fake invoices
p10 = (head("p10", "Faktur <b>fiktif</b>", w(10, "faktur"))
       + div("p10-wh", 90, 330, f'{icon("warehouse", 190)}<div class="cap">gudang <b>kosong</b></div>', "vault")
       + div("p10-fl", 330, 640, icon("flashlight", 110), "", "")
       + div("p10-inv", 570, 330, f'{icon("file-invoice", 160)}<div class="cap">faktur<br/><b>pembelian</b></div>', "vault")
       + div("p10-fik", 600, 520, "FIKTIF", "stamp", f"font-size:96px;color:{RED};border-color:{RED}")
       + divider_h("p10-div", 830, w(10, "awal") - 0.4)
       + div("p10-news", 90, 880, '<div class="url">pajak.go.id &middot; Jan 2026</div><div id="p10-nt" class="rt">Tersangka faktur fiktif diserahkan ke <b>kejaksaan</b></div>', "res", "height:auto;padding-bottom:26px")
       + div("p10-rugi", 90, 1150, "kerugian negara", "tag", "font-size:34px")
       + div("p10-170", 90, 1220, "Rp<b>170</b> M", "hd", "font-size:190px")
       + vstack("p10-pen", 90, 1480, [("p10-p1", "Ancaman <b>penjara</b>", w(10, "penjara"), SOFTRED),
                                      ("p10-p2", "+ denda <b>berlipat-lipat</b>", w(10, "denda"), PAPER)], 22))
pop("#p10-wh", w(10, "pembeliannya"), 0.4, 2); key(w(10, "pembeliannya"))
pop("#p10-fl", w(10, "ada"), 0.35, 2)
tw("#p10-fl", {"rotation": -25, "transformOrigin": "20% 80%"}, {"rotation": 12}, w(10, "ada") + 0.3, 1.2, "sine.inOut")
rise("#p10-inv", w(10, "fakturnya"), 40); key(w(10, "fakturnya"))
stamp("#p10-fik", w(10, "kelihatan"), -10); sfx(w(10, "kelihatan"), "error.mp3", 0.18)
drop("#p10-news", w(10, "awal")); key(w(10, "awal"))
type_in("#p10-nt", w(10, "nyerahin"), sound=False)
type_in("#p10-rugi", w(10, "kerugian"), box=True)
pop("#p10-170", w(10, "seratus"), 0.5, 1.8); sfx(w(10, "seratus"), "pop.mp3", 0.3)
panel("p10", CX["gelap"], RY[2], p10, "DJP, Tirto", "gelap")

# ---------------------------------------------------------------- P11 gelap 2, classic evasion + bribery
p11 = (head("p11", "Cara <b>klasik</b>", w(11, "sisanya"))
       + vstack("p11-st", 90, 330, [("p11-a", "Omzet <b>ngga dilaporin</b>", w(11, "omzet"), PAPER),
                                    ("p11-b", "Semua <b>tunai</b>, biar ngga kelacak", w(11, "tunai"), PAPER),
                                    ("p11-c", "<b>Nyuap</b> pemeriksa", w(11, "nyuap"), SOFTRED)], 24)
       + div("p11-case", 90, 760, f'{icon("file-contract", 130)}<div><div class="nm2">Angin Prayitno</div>'
             f'<div class="sm">eks pejabat pajak</div><div class="yr">9 tahun</div><div class="sm">divonis, Feb 2022</div></div>', "case")
       + div("p11-giver", 90, 1220, "yang ngasih suap <b>ikut kena</b>", "lab", "font-size:44px")
       + divider_h("p11-div", 1370, w(11, "jalur") - 0.4)
       + div("p11-cheap", 90, 1420, "murah di <b>depan</b>", "lab", f"font-size:48px;background:{SOFTGREEN}")
       + div("p11-dear", 90, 1560, "mahal banget di belakang", "stamp", f"font-size:60px;color:{RED};border-color:{RED}"))
pop("#p11-case", w(11, "angin"), 0.45, 1.8); key(w(11, "angin"))
tw("#p11-case .yr", {"opacity": 0, "scale": 0.4}, {"opacity": 1, "scale": 1}, w(11, "sembilan"), 0.35, "back.out(2)"); sfx(w(11, "sembilan"), "pop.mp3", 0.3)
pop("#p11-giver", w(11, "ngasih"), 0.4, 2); key(w(11, "ngasih"))
pop("#p11-cheap", w(11, "murah"), 0.4, 2); key(w(11, "murah"))
stamp("#p11-dear", w(11, "mahal"), -3); sfx(w(11, "mahal"), "error.mp3", 0.16)
panel("p11", CX["gelap"], RY[3], p11, "Katadata", "gelap")

# ---------------------------------------------------------------- P13 what to do
TASKS = [("p13-t1", "Pisahin rekening <b>usaha</b> &amp; <b>pribadi</b>", "pisahin"),
         ("p13-t2", "Simpen semua <b>bukti biaya</b>", "simpen"),
         ("p13-t3", "Cek <b>fasilitas</b> yang kamu berhak", "cek")]
p13 = (head("p13", "Buat usaha yang <b>masih kecil</b>", w(13, "buat"))
       + "".join(div(i, 90, 420 + k * 230, f'<div class="cb"></div><div>{h}</div>', "task") for k, (i, h, _) in enumerate(TASKS))
       + svg("".join(pline([(150, 497 + k * 230), (175, 527 + k * 230), (225, 462 + k * 230)], GREEN, 14, f"p13-ck{k}") for k in range(3)), "p13-cks")
       + div("p13-ragu", 90, 1150, "Ragu? Tanya <b>konsultan pajak</b>", "lab", f"font-size:46px;background:{YELLOW}")
       + tag_in("p13-murah", 90, 1290, "biasanya lebih murah dari <b>denda</b>", w(13, "bayarannya"))
       + div("p13-note", 90, 1760, "ini bukan nasihat pajak", "note"))
for k, (i, _, word) in enumerate(TASKS):
    pop(f"#{i}", w(13, word), 0.4, 2); key(w(13, word))
    draw(f"p13-ck{k}", w(13, word) + 0.7, 0.3); sfx(w(13, word) + 0.7, "ui-action-complete.mp3", 0.28)
pop("#p13-ragu", w(13, "ragu"), 0.4, 2); key(w(13, "ragu"))
fade("#p13-note", w(13, "mulai"), 0.4)
panel("p13", CX["abu"], RY[6], p13)

# ---------------------------------------------------------------- P14 closing
q2 = "hemat pajak vs ngakalin pajak"
type_on("#p14-q", ls(14) - 0.1, len(q2)); typing(ls(14) - 0.1, 1.0)
p14 = (div("p14-bar", 90, 200, f'{icon("search", 56)}<div id="p14-q">{q2}</div><div id="p14-cur"></div>', "sbar")
       + div("p14-pct", 90, 400, "9,31%", "hd", f"font-size:230px;color:{RUST}")
       + tag_in("p14-pdb", 90, 660, "pajak dibanding ekonomi (PDB) 2025", w(14, "ekonomi"))
       + div("p14-turun", 90, 770, "turun dari <b>10,08%</b> di 2024", "lab", "font-size:42px")
       + div("p14-hak", 90, 960, "Hemat pajak itu <b>hak</b>.", "hd", "font-size:84px;width:900px")
       + div("p14-akal", 90, 1110, "Ngakalin pajak.. <b>ngambil bagian orang lain</b>", "hd", "font-size:70px;width:900px")
       + div("p14-cta", 90, 1420, "Udah pake fasilitas yang mana? Tulis di <b>komentar</b>", "lab", f"font-size:44px;background:{YELLOW};white-space:normal;width:900px"))
pop("#p14-pct", w(14, "sembilan"), 0.5, 1.8); sfx(w(14, "sembilan"), "pop.mp3", 0.3)
pop("#p14-turun", w(14, "turun"), 0.4, 2); key(w(14, "turun"))
type_in("#p14-hak", w(14, "hemat"))
type_in("#p14-akal", w(14, "ngakalin"))
pop("#p14-cta", w(14, "kamu"), 0.45, 2); sfx(w(14, "kamu"), "notification.mp3", 0.3)
tw("#p14-cur", {"opacity": 1}, {"opacity": 0, "repeat": 7, "yoyo": True}, w(14, "hemat"), 0.4, "steps(1)")
panel("p14", CX["gelap"], RY[6], p14, "DDTC, Bisnis.com")

# ================================================================== roads (world layer, under the cards)
ROADW = 150


def road(rid, pts, color, t, dur):
    L = sum(math.hypot(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(pts, pts[1:])) + 2
    LINES[rid] = L
    d = " ".join(f"{a},{b}" for a, b in pts)
    WORLD.insert(0, f'<svg class="road" viewBox="0 0 1 1" style="left:0;top:0;width:1px;height:1px;overflow:visible">'
                    f'<polyline id="{rid}" points="{d}" fill="none" stroke="{color}" stroke-width="{ROADW}" stroke-linecap="round" '
                    f'stroke-linejoin="round" stroke-dasharray="{L:.0f} {L:.0f}" stroke-dashoffset="{L:.0f}"/></svg>')
    draw(rid, t, dur, "power1.inOut")


cx = {k: v + W / 2 for k, v in CX.items()}
road("rd-0", [(cx["abu"], 1920), (cx["abu"], 2300)], ROADS["netral"], w(1, "selancar") - 0.2, 0.6)
fork_y0, fork_y1 = RY[1] + H, RY[2]
road("rd-t", [(cx["abu"], fork_y0), (cx["terang"], fork_y1 + 150), (cx["terang"], RY[5] + H)], ROADS["terang"], w(2, "terang") - 0.2, 1.8)
road("rd-a", [(cx["abu"], fork_y0), (cx["abu"], RY[3] + H)], ROADS["abu"], w(2, "abu-abu") - 0.2, 1.4)
road("rd-g", [(cx["abu"], fork_y0), (cx["gelap"], fork_y1 + 150), (cx["gelap"], RY[3] + H)], ROADS["gelap"], w(2, "gelap") - 0.2, 1.4)
road("rd-e", [(cx["terang"], RY[5] + H), (cx["terang"], RY[6] - 120), (cx["abu"], RY[6] - 120), (cx["abu"], RY[6])], ROADS["netral"], ls(13) - 1.0, 1.0)

# ================================================================== block 12: nyata vs di atas kertas
OV_S, OV_C = 0.165, (2040, 4200 + (960 - 320) / 0.165)
DIVX, DY0, DY1 = 1290, 4300, RY[5] + H
pts = " ".join(f"{90 + 26 * math.sin(y / 260) + 12 * math.sin(y / 83 + 1):.1f},{y - DY0 + 40}" for y in range(DY0, DY1 + 1, 60))
WORLD.append(f'<svg id="ov-div" class="road" viewBox="0 0 180 {DY1 - DY0 + 80}" style="left:{DIVX - 90}px;top:{DY0 - 40}px;width:180px;height:{DY1 - DY0 + 80}px">'
             f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="36" stroke-linecap="round" stroke-dasharray="170 120" opacity=".7"/></svg>')
tw("#ov-div", {"clipPath": "inset(0% 0% 100% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, w(12, "transaksinya") + 0.4, 1.4, "steps(32)")
WORLD.append(div("ov-red", 1400, 4480, "", "redzone", f"width:{4180 - 1400}px;height:{RY[3] + H + 120 - 4480}px"))
fade("#ov-red", w(12, "jalur", 2), 0.4)
TICKS = [("ov-k1", "p5", "biayanya"), ("ov-k2", "p3", "usahanya"), ("ov-k3", "p6", "zakatnya")]
for bid, pid, word in TICKS:
    c0, c1 = centre(pid)
    WORLD.append(div(bid, c0 - 260, c1 - 260, "✓", "okbig"))
    pop(f"#{bid}", w(12, word), 0.45, 2.2); sfx(w(12, word), "ui-action-complete.mp3", 0.28)


def scr(wx, wy):
    return 540 + (wx - OV_C[0]) * OV_S, 960 + (wy - OV_C[1]) * OV_S


HUD.append(div("hq", 60, 70, "Transaksinya <b>nyata</b>,<br/>atau cuma <b>di atas kertas</b>?", "hq", "width:960px"))
type_in("#hq", w(12, "cukup"), box=True)
lx, ly = scr(cx["terang"], 4350)
rx, _ = scr((cx["abu"] + cx["gelap"]) / 2, 4350)
HUD.append(div("hl1", round(lx - 125), round(ly) - 40, "✓ nyata", "hlab", f"width:250px;background:{SOFTGREEN}"))
HUD.append(div("hl2", round(rx - 190), round(ly) - 40, "di atas kertas", "hlab", f"width:380px;background:#e6e0d4"))
HUD.append(div("hl3", round(rx - 170), round(ly) + 60, "yang dikejar", "hlab", f"width:340px;background:{RED};color:#fff;font-size:34px"))
pop("#hl1", w(12, "nyata", 2), 0.4, 2); key(w(12, "nyata", 2))
pop("#hl2", w(12, "abu-abu"), 0.4, 2); key(w(12, "abu-abu"))
pop("#hl3", w(12, "dikejar"), 0.4, 2); sfx(w(12, "dikejar"), "error.mp3", 0.16)
to("#hq,#hl1,#hl2,#hl3", {"opacity": 0}, ls(13) - 0.5, 0.35, "power1.in")

# ---------------------------------------------------------------- HUD: rubric tag + ending
HUD.append('<div id="hud-tag" class="rubrik">SELANCAR</div>')
pop("#hud-tag", 0.05, 0.4, 2)
to("#hud-tag", {"opacity": 0}, 2.6, 0.4, "power1.in")
HUD.append(div("hud-end", 560, 1200, "Semoga<br/>bermanfaat.", "hd", f"font-size:60px;width:430px;text-align:left;color:{INK};"
               f"-webkit-text-stroke:14px {PAPER};paint-order:stroke fill"))
type_in("#hud-end", w(14, "semoga"))

# ================================================================== camera path
cam_start((cx["abu"], 260, math.log(1.08)))            # open tight on the search bar
move(w(1, "omzetnya") - 0.35, fit("p1"), 1.0, 0, whoosh=False)
go("p2", 2)
go("p3", 3, 2.0, -0.9, 0.8)                             # down the green road
go("p4", 4)
go("p5", 5)
go("p6", 6)
go("p7", 7, 2.4, -1.4, 0.9)                             # back up over the map, onto the grey road
move(ls(8) - 0.9, fit("p8"), 1.3, 0)                    # zoom-through into the "kenapa?" card
go("p9", 9, 1.8, -0.9, 0.7)
go("p10", 10, 2.0, -1.0, 0.8)                           # across to the dark road
go("p11", 11)
move(ls(12) - 0.5, (OV_C[0], OV_C[1], math.log(OV_S)), 2.6, 0, "power2.inOut")
go("p13", 13, 2.4, -0.4, 0.7)
go("p14", 14, 1.3, -0.3, 0.4)
END_S = 0.112
move(w(14, "tulis") - 0.1, (2040, 7910 + 300, math.log(END_S)), 2.2, 0, "power2.inOut")   # whole map, one trail
if STATE["t"] < TOTAL:
    CAM.append([STATE["t"], TOTAL, STATE["c"], STATE["c"], 0, "none"])

cam_js = json.dumps([[round(a, 3), round(b, 3), [round(v, 4) for v in f], [round(v, 4) for v in t], arc, e] for a, b, f, t, arc, e in CAM])

# ================================================================== write board composition
CSS = f"""
@font-face {{ font-family: "Rubik"; src: url("assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
@font-face {{ font-family: "Open Sans"; src: url("assets/fonts/open-sans.woff2") format("woff2"); font-weight: 300 800; }}
#board-root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #e9dfc3; font-family: "Open Sans", sans-serif; color: {INK}; }}
#world {{ position: absolute; left: 0; top: 0; width: 1px; height: 1px; transform-origin: 0 0; }}
#bg {{ position: absolute; left: -8000px; top: -6000px; width: 20000px; height: 30000px; background-color: #ede3c8;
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
.hd b, .lab b, .fact b, .node b, .vault b, .hq b, .res b, .task b, .case b, .calc b, .shopbox b {{ color: {RUST}; }}
.lab {{ display: inline-block; padding: 14px 28px 16px; border-radius: 22px; background: {PAPER}; color: {INK}; font: 800 44px/1.15 "Rubik"; border: 6px solid {INK}; white-space: nowrap; }}
.lab .dot {{ display: inline-block; width: 30px; height: 30px; border-radius: 50%; margin-right: 18px; border: 4px solid {INK}; vertical-align: -2px; }}
.tag {{ padding: 12px 24px; border-radius: 16px; background: {INK}; color: #fff; font: 700 34px/1.2 "Open Sans", sans-serif; white-space: nowrap; }}
.tag b {{ color: {YELLOW}; }}
.stamp {{ padding: 10px 30px; border: 10px solid {INK}; border-radius: 18px; font-family: "Rubik"; font-weight: 900; letter-spacing: .02em; line-height: 1;
  background: rgba(253,249,218,.88); text-align: center; white-space: nowrap; }}
.stamp b {{ color: inherit; }}
.stamp .sub {{ font: 800 40px "Rubik"; letter-spacing: 0; margin-top: 8px; }}
.sbar {{ width: 900px; height: 120px; border: 8px solid {INK}; border-radius: 64px; background: #fff; display: flex; align-items: center; gap: 22px; padding: 0 36px;
  box-shadow: 12px 12px 0 rgba(43,33,24,.14); }}
.sbar > div:first-of-type {{ font: 600 40px "Open Sans", sans-serif; white-space: nowrap; }}
#p1-cur, #p14-cur {{ width: 5px; height: 54px; background: {INK}; margin-left: -14px; }}
.qcard {{ width: 740px; padding: 40px 50px; border: 8px solid {INK}; border-radius: 34px; background: {YELLOW}; font: 900 96px/1.05 "Rubik"; transform: rotate(2deg); }}
.qcard b {{ color: {RED}; }}
.res {{ width: 900px; height: 170px; padding: 18px 30px; border: 6px solid {INK}; border-radius: 24px; background: #fff; box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
.res .url {{ font: 600 28px "Open Sans"; color: {GREEN}; }}
.res .rt {{ margin-top: 6px; font: 800 42px/1.15 "Rubik"; }}
.ring {{ width: 380px; height: 380px; border-radius: 50%; border: 14px solid {GREEN}; background: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
.ring .big {{ font: 900 120px/1 "Rubik"; color: {GREEN}; }}
.ring .small {{ font: 700 34px/1.2 "Open Sans"; text-align: center; margin-top: 10px; }}
.fact {{ display: flex; align-items: center; gap: 26px; padding: 22px 34px; border: 6px solid {INK}; border-radius: 26px; background: #fff; font: 800 46px/1.15 "Rubik"; box-shadow: 10px 10px 0 rgba(43,33,24,.12); white-space: nowrap; }}
.fact span {{ font: 600 32px/1.2 "Open Sans", sans-serif; }}
.calc {{ width: 900px; padding: 30px 40px; border: 6px dashed rgba(43,33,24,.5); border-radius: 26px; }}
#p3-ct {{ font: 800 44px/1.2 "Rubik"; margin-bottom: 18px; }}
.crow {{ display: flex; justify-content: space-between; font: 700 44px/1.5 "Open Sans"; border-bottom: 3px solid rgba(43,33,24,.15); }}
.crow b {{ font: 900 52px/1.4 "Rubik"; color: {INK} !important; }}
.crow.tot {{ border: none; margin-top: 10px; }}
.crow.tot b {{ font-size: 72px; color: {GREEN} !important; }}
.bar {{ width: 280px; border: 6px solid {INK}; border-bottom: none; border-radius: 18px 18px 0 0; }}
.bar .bv {{ position: absolute; top: -78px; left: 0; width: 280px; text-align: center; font: 900 56px "Rubik"; }}
.base {{ width: 840px; height: 10px; background: {INK}; border-radius: 6px; }}
.bcap {{ width: 280px; text-align: center; font: 700 32px "Open Sans"; }}
.basket {{ width: 420px; height: 900px; border: 6px dashed rgba(43,33,24,.45); border-radius: 26px; }}
.basket .bh {{ margin: 18px; padding: 10px; border-radius: 16px; color: #fff; font: 900 38px "Rubik"; text-align: center; border: 4px solid {INK}; }}
.receipt {{ width: 370px; height: 100px; display: flex; align-items: center; gap: 18px; padding: 0 22px; background: #fff; border: 5px solid {INK}; border-radius: 14px;
  font: 800 34px/1.1 "Rubik"; box-shadow: 6px 6px 0 rgba(43,33,24,.12); }}
.shopbox {{ width: 430px; height: 280px; border: 6px solid {INK}; border-radius: 26px; background: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 8px; }}
.shopbox .cap {{ font: 900 40px "Rubik"; }}
.shopbox .nm {{ font: 700 30px "Open Sans"; color: rgba(43,33,24,.75); }}
.barw {{ width: 900px; height: 110px; border: 6px solid {INK}; border-radius: 18px; background: #fff; }}
#p8-fill {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; background: {SOFTRED}; border-radius: 12px; }}
.barw .lim {{ position: absolute; left: 230px; top: -30px; height: 158px; border-left: 8px dashed {INK}; }}
.barw .limt {{ position: absolute; left: 140px; top: -78px; font: 800 30px "Rubik"; white-space: nowrap; }}
.barw .tot {{ position: absolute; right: 24px; top: 26px; font: 900 44px "Rubik"; color: {RED}; }}
.node {{ width: 420px; padding: 26px 20px; border: 7px solid {INK}; border-radius: 28px; background: #fff; font: 800 44px/1.15 "Rubik"; text-align: center; box-shadow: 10px 10px 0 rgba(43,33,24,.12);
  display: flex; flex-direction: column; align-items: center; gap: 10px; }}
.vault {{ width: 420px; height: 420px; border: 8px solid {INK}; border-radius: 28px; background: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px; }}
.cap {{ font: 800 40px/1.15 "Rubik"; text-align: center; }}
.case {{ width: 900px; padding: 34px 40px; display: flex; gap: 40px; align-items: center; border: 8px solid {INK}; border-radius: 28px; background: #efe2bd; }}
.case .nm2 {{ font: 900 54px "Rubik"; }}
.case .sm {{ font: 600 32px "Open Sans"; }}
.case .yr {{ font: 900 110px/1.05 "Rubik"; color: {RED}; }}
.task {{ width: 900px; height: 180px; display: flex; align-items: center; gap: 34px; padding: 0 40px; border: 6px solid {INK}; border-radius: 26px; background: #fff;
  font: 800 44px/1.15 "Rubik"; box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
.cb {{ flex: none; width: 90px; height: 90px; border: 7px solid {INK}; border-radius: 18px; }}
.note {{ font: 600 30px "Open Sans"; color: rgba(43,33,24,.6); font-style: italic; }}
.redzone {{ position: absolute; border: 44px dashed {RED}; border-radius: 120px; opacity: .85; }}
.okbig {{ position: absolute; width: 520px; height: 520px; border-radius: 50%; background: {GREEN}; color: #fff; font: 900 360px/500px "Rubik"; text-align: center; border: 26px solid {INK}; }}
.src {{ right: 50px; bottom: 30px; z-index: 50; padding: 2px 12px; border-radius: 10px; background: rgba(253,249,218,.92); font: 600 24px "Open Sans"; color: rgba(43,33,24,.6); }}
.src b {{ font-weight: 800; color: rgba(43,33,24,.75); }}
#board-root > div:not(#world) {{ position: absolute; }}
.hq {{ padding: 22px 30px; border: 6px solid {INK}; border-radius: 26px; background: {PAPER}; font: 900 50px/1.15 "Rubik"; text-align: center; box-shadow: 10px 10px 0 rgba(43,33,24,.18); }}
.hlab {{ padding: 12px 10px; border: 6px solid {INK}; border-radius: 20px; font: 900 40px "Rubik"; text-align: center; white-space: nowrap; }}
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
       "ui-action-complete.mp3": 1.0, "cha-ching-cut.mp3": 1.8, "chime.mp3": 1.5, "glitch-1.mp3": 0.6, "notification.mp3": 1.0}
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

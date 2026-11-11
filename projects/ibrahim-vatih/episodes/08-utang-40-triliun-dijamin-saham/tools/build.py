"""Episode 08 "Utang Rp40 Triliun Dijamin Saham" (Selancar, 16:9 for YouTube).

One infinite canvas: every block of the VO is a card (panel) on one big investigation board, and a single
camera glides between them without a cut. Two panels sit *inside* a smaller card of another panel
(P4 inside the news result on P1, P10b inside the "jual jaminan" step on P10): the camera zooms through.
At block 13 the camera pulls back and the whole board shows, with red question marks.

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
W, H = 1920, 1080

INK, CREAM, PAPER = "#2b2118", "#f3ead2", "#fdf9da"
ORANGE, RUST, YELLOW = "#ff7a1a", "#d4560a", "#ffc83d"
RED, GREEN, BLUE, GREY = "#d93a26", "#3fa66b", "#3b6fb6", "#b9ab8c"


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


def pop(sel, t, dur=0.45, s=2.2):
    tw(sel, {"scale": 0, "opacity": 0, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1}, t, dur, f"back.out({s})")


def rise(sel, t, dy=40, dur=0.4):
    tw(sel, {"opacity": 0, "y": dy}, {"opacity": 1, "y": 0}, t, dur)


def drop(sel, t):
    tw(sel, {"opacity": 0, "y": -80}, {"opacity": 1, "y": 0}, t, 0.45, "bounce.out")


def fade(sel, t, dur=0.35):
    tw(sel, {"opacity": 0}, {"opacity": 1}, t, dur, "power1.out")


def grow(sel, t, dur=0.6, origin="0% 50%"):
    tw(sel, {"scaleX": 0, "transformOrigin": origin}, {"scaleX": 1}, t, dur, "power2.out")


def stamp(sel, t, rot=-8):
    tw(sel, {"scale": 2.4, "opacity": 0, "rotation": rot - 10, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "rotation": rot}, t, 0.35, "power4.out")


def type_on(sel, t, n_chars):
    """Typewriter: reveal left to right in one step per character."""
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
    return f'<img src="assets/icons/{name}.svg" style="width:{size}px;height:{size}px;{extra}" alt="" />'


# ------------------------------------------------------------------ panels + camera
PANELS = {}


def panel(pid, x, y, s, inner, src=None):
    """A 1920x1080 card on the board at world (x, y), drawn at scale s. The wrapper is what tweens animate."""
    PANELS[pid] = (x, y, s)
    foot = f'<div class="src"><b>Sumber:</b> {src}</div>' if src else ""
    WORLD.append(f'<div id="{pid}" class="pw" style="left:{x}px;top:{y}px;width:{W * s:.1f}px;height:{H * s:.1f}px">'
                 f'<div class="pn" style="transform:scale({s})">{inner}{foot}</div></div>')


def fit(pid, zoom=0.9):
    x, y, s = PANELS[pid]
    return (x + W * s / 2, y + H * s / 2, math.log(zoom / s))


CAM = []          # segments [t0, t1, from(cx, cy, lnS), to(cx, cy, lnS), arc, ease]
STATE = {"t": 0.0, "c": None}
DRIFT = 0.0       # no push-in on holds: sub-pixel creep made text and edges shimmer


def cam_start(c):
    STATE["c"] = c


def move(t0, to, dur, arc=-0.45, ease="power2.inOut", whoosh=True):
    """Camera glide from wherever it is to `to` (cx, cy, lnS). arc < 0 pulls back halfway (the 'flying over the board' feel)."""
    c, t = STATE["c"], STATE["t"]
    if t0 > t:
        held = (c[0], c[1], c[2] + DRIFT * min(1.0, (t0 - t) / 12))
        CAM.append([t, t0, c, held, 0, "sine.inOut"])
        c = held
    CAM.append([t0, t0 + dur, c, to, arc, ease])
    STATE["t"], STATE["c"] = t0 + dur, to
    if whoosh:
        sfx(t0, "whoosh.mp3" if dur > 1.8 else "whoosh-short.mp3", 0.26)
    return t0 + dur


def go(pid, n, dur=1.5, arc=-0.45, lead=0.55):
    """Fly to panel pid for line n, landing shortly after the line starts. Returns the landing time."""
    return move(ls(n) - lead, fit(pid), dur, arc)


# ------------------------------------------------------------------ small drawing helpers
def headline(pid, text, t, x=110, y=70, size=88):
    hid = f"{pid}-h"
    type_in(f"#{hid}", t)
    return div(hid, x, y, text, "hd", f"font-size:{size}px")


def chip(cid, x, y, html, t, size=46, bg=PAPER, cls="lab", style=""):
    pop(f"#{cid}", t, 0.4, 2)
    key(t)
    return div(cid, x, y, html, cls, f"font-size:{size}px;background:{bg};{style}")


def string(sid, a, b, t, color=RED):
    """A red thread on the board between two panel centres (world coords), appearing at t."""
    WORLD.insert(0, f'<svg id="{sid}" class="thread" viewBox="0 0 1 1" style="left:0;top:0;width:1px;height:1px;overflow:visible">'
                    f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="{color}" stroke-width="14" '
                    f'stroke-dasharray="40 26" stroke-linecap="round"/></svg>')
    fade(f"#{sid}", t, 0.6)


def centre(pid):
    x, y, s = PANELS[pid]
    return (x + W * s / 2, y + H * s / 2)


def person(x, y, sc=1.0, fill=ORANGE):
    """Generic silhouette (no real face)."""
    return (f'<g transform="translate({x},{y}) scale({sc})">'
            f'<path d="M-150 260 C-150 120 -90 70 0 70 C90 70 150 120 150 260 Z" fill="{fill}" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="0" cy="-10" r="78" fill="#e8b48a" stroke="{INK}" stroke-width="8"/>'
            f'<path d="M-70 -50 Q0 -120 70 -50 L70 -78 Q0 -130 -70 -78 Z" fill="{INK}"/></g>')


def wave(pts, color, sw=10, lid=None):
    """Polyline. With lid it gets an id and a dash pattern as long as itself, so draw_line() can trace it point by point."""
    extra = ""
    if lid:
        L = sum(math.hypot(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(pts, pts[1:])) + 2
        LINES[lid] = L
        extra = f' id="{lid}" stroke-dasharray="{L:.1f} {L:.1f}" stroke-dashoffset="{L:.1f}"'
    return f'<polyline{extra} points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'


LINES = {}


def draw_line(lid, t, dur=2.0, ease="none"):
    """Trace a wave() line from its first point to its last, following every up and down."""
    tw(f"#{lid}", {"strokeDashoffset": round(LINES[lid], 1)}, {"strokeDashoffset": 0}, t, dur, ease)


def svg(inner, sid="", style=""):
    return f'<svg {f"id={json.dumps(sid)} " if sid else ""}class="sv" viewBox="0 0 1920 1080" style="{style}">{inner}</svg>'


def arrow_svg(x1, y1, x2, y2, color=INK, sw=9, dash=False):
    a = math.atan2(y2 - y1, x2 - x1)
    h1 = (x2 - 30 * math.cos(a - 0.5), y2 - 30 * math.sin(a - 0.5))
    h2 = (x2 - 30 * math.cos(a + 0.5), y2 - 30 * math.sin(a + 0.5))
    da = ' stroke-dasharray="20 14"' if dash else ""
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"{da}/>'
            f'<path d="M{h1[0]:.0f} {h1[1]:.0f} L{x2} {y2} L{h2[0]:.0f} {h2[1]:.0f}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')


def vstack(sid, x, y, items, gap=24, width=760):
    """3+ labels stacked vertically (series rule). items: [(id, html, t, bg)]"""
    rows = []
    for cid, html, t, bg in items:
        rows.append(f'<div id="{cid}" class="lab" style="position:relative;background:{bg};font-size:44px">{html}</div>')
        pop(f"#{cid}", t, 0.4, 2)
        key(t)
    return f'<div id="{sid}" style="position:absolute;left:{x}px;top:{y}px;width:{width}px;display:flex;flex-direction:column;align-items:flex-start;gap:{gap}px">{"".join(rows)}</div>'


# ================================================================== the board
# panel grid: columns 0 / 2400 / 4800, rows 0 / 1600 / 3200 / 4800
COL = (0, 2400, 4800)
ROW = (0, 1600, 3200, 4800)

# ---------------------------------------------------------------- P1 hook (search)
q = "kredit 40 triliun haji isam"
type_on("#p1-q", 0.25, len(q)); typing(0.25, 1.0)
p1 = (div("p1-bar", 310, 70, f'{icon("search", 64)}<div id="p1-q">{q}</div><div id="p1-cur"></div>', "sbar")
      + div("p1-big", 110, 300, "Rp<b>40</b> triliun", "hd", "font-size:170px")
      + vstack("p1-stack", 120, 530, [("p1-c1", "dari <b>bank milik negara</b>", w(1, "bank"), PAPER),
                                      ("p1-c2", "ke pengusaha <b>dekat kekuasaan</b>", w(1, "dekat"), PAPER),
                                      ("p1-c3", "jaminannya <b>saham</b>", w(1, "saham"), YELLOW)])
      + div("p1-qcard", 1200, 230, 'Kalo macet,<br/><b>siapa yang nanggung?</b>', "qcard")
      + div("p1-hint", 1250, 980, "hasil pencarian", "tag", "font-size:30px;background:" + RUST))
pop("#p1-big", w(1, "empat"), 0.5, 1.8)
pop("#p1-qcard", w(1, "macet"), 0.45, 2); sfx(w(1, "macet"), "pop.mp3", 0.3)
type_in("#p1-hint", w(1, "selancar"), box=True)
panel("p1", COL[0], ROW[0], 1, p1)

# ---------------------------------------------------------------- P4 news (lives inside P1's result card)
P4X, P4Y, P4S = 1250, 650, 0.29
p4 = (div("p4-bar", 0, 0, '<span class="dot"></span><span class="dot"></span><span class="dot"></span><div class="url">money.kompas.com</div>', "browser")
      + div("p4-title", 110, 150, "Bank Mandiri kucurkan kredit<br/><b>Rp40 triliun</b> ke Jhonlin Baratama", "hd", "font-size:84px")
      + vstack("p4-facts", 120, 420, [("p4-f1", "Plafon <b>Rp40 T</b>", w(4, "plafon"), PAPER),
                                      ("p4-f2", "Udah cair <b>Rp17 T</b>", w(4, "cair"), PAPER),
                                      ("p4-f3", "Agunan.. saham <b>JARR</b> &amp; <b>PGUN</b>", w(4, "agro"), YELLOW),
                                      ("p4-f4", "+ aset lain &amp; rekening", w(4, "aset"), PAPER)], 20, 900)
      + div("p4-ring", 1330, 420, '<div class="big">150%</div><div class="small">nilai jaminan<br/>kata Mandiri</div>', "ring"))
pop("#p4-ring", w(4, "seratus"), 0.5, 1.8); sfx(w(4, "seratus"), "pop.mp3", 0.3)
panel("p4", P4X, P4Y, P4S, p4, "Kompas, Bisnis.com (Okt 2026)")
type_in("#p4-title", w(1, "selancar") + 0.5, sound=False)
drop("#p4", w(1, "selancar") + 0.15); sfx(w(1, "selancar") + 0.15, "pop.mp3", 0.3)

# ---------------------------------------------------------------- P2 who
P2_ARROWS = ((520, 330), (560, 560), (600, 790))
p2 = (headline("p2", "Siapa <b>Haji Isam</b>?", w(2, "kenalan"))
      + div("p2-man", 90, 290, '<img src="assets/img/haji-isam.png" style="height:600px;display:block" alt="">', "", "position:absolute")
      + div("p2-name", 110, 890, "&#9650; Andi Syamsuddin Arsyad", "tag", "font-size:32px")
      + "".join(svg(arrow_svg(700, y1, 900, y2, RED, 8, True), f"p2-a{k}") for k, (y1, y2) in enumerate(P2_ARROWS, 1))
      + div("p2-k1", 930, 250, f'{icon("factory", 70)}<div><b>Jhonlin Group</b><br/><span>batu bara, sawit, kapal</span></div>', "fact")
      + div("p2-k2", 930, 480, f'{icon("user", 70)}<div>Sepupu <b>Mentan</b><br/><span>Andi Amran Sulaiman</span></div>', "fact")
      + div("p2-k3", 930, 710, f'{icon("truck", 70)}<div>Food estate <b>Merauke</b><br/><span>ribuan ekskavator</span></div>', "fact")
      + div("p2-tempo", 900, 820, "Tempo.. kriteria mitra <b>ngga jelas</b>", "stamp", "font-size:38px;white-space:nowrap"))
pop("#p2-man", w(2, "haji"), 0.5, 1.6)
type_in("#p2-name", w(2, "andi"), box=True)
for k, word in ((1, "jhonlin"), (2, "sepupu"), (3, "food")):
    # draw dash by dash (one clip step per dash), finishing on the arrowhead just before its card pops
    y1, y2 = P2_ARROWS[k - 1]
    n = max(4, round(math.hypot(200, y2 - y1) / 34) + 1)
    tw(f"#p2-a{k}", {"clipPath": f"inset(0% {100 * (1920 - 690) / 1920:.2f}% 0% 0%)"},
       {"clipPath": f"inset(0% {100 * (1920 - 915) / 1920:.2f}% 0% 0%)"}, w(2, word) - 0.55, 0.5, f"steps({n})")
for k, word in ((1, "jhonlin"), (2, "sepupu"), (3, "food")):
    pop(f"#p2-k{k}", w(2, word), 0.4, 2); key(w(2, word))
# make room for the Tempo stamp: cards shrink and lift, arrows follow (tl.to, so no immediate render)
_tt = round(w(2, "tempo") - 0.15, 3)
for _k, _dy in ((1, -14), (2, -60), (3, -106)):
    JS.append(f'tl.to("#p2-k{_k}", {{"y": {_dy}, "scale": 0.85, "transformOrigin": "0% 50%", "duration": {round(0.5 * ANIM, 3)}, "ease": "power2.inOut"}}, {_tt});')
JS.append(f'tl.to("#p2-a1,#p2-a2,#p2-a3", {{"y": -70, "scaleY": 0.8, "transformOrigin": "0px 560px", "duration": {round(0.5 * ANIM, 3)}, "ease": "power2.inOut"}}, {_tt});')
stamp("#p2-tempo", w(2, "tempo") + 0.25, -4); sfx(w(2, "tempo"), "pop.mp3", 0.3)
panel("p2", COL[1], ROW[0], 1, p2, "Mongabay, The Jakarta Post, Tempo")

# ---------------------------------------------------------------- P3 old case
p3 = (headline("p3", "Catatan <b>lama</b>", w(3, "nama"))
      + div("p3-file", 120, 230, f'{icon("file-contract", 120)}<div class="yr">2022</div><div class="cap">kasus suap<br/>pejabat pajak</div>', "archive")
      + vstack("p3-stack", 640, 250, [("p3-a", "KPK.. ada suap lewat <b>konsultan pajak</b>", w(3, "kpk"), PAPER),
                                      ("p3-b", "Konsultannya <b>divonis</b>", w(3, "divonis"), PAPER),
                                      ("p3-c", "Haji Isam <b>tidak didakwa</b>", w(3, "didakwa"), "#cfe8d6")], 26, 900)
      + svg(arrow_svg(760, 820, 1100, 820, RED, 10, True), "p3-arr")
      + div("p3-now", 1130, 760, "sekarang.. kredit <b>Rp40 T</b>", "lab", "font-size:50px;background:" + YELLOW))
pop("#p3-file", w(3, "kasus"), 0.45, 1.8); sfx(w(3, "kasus"), "pop.mp3", 0.3)
grow("#p3-arr", w(3, "sekarang"), 0.5)
pop("#p3-now", w(3, "kredit"), 0.45, 2); key(w(3, "kredit"))
panel("p3", COL[2], ROW[0], 1, p3, "Bisnis.com, Detik (2022)")

# ---------------------------------------------------------------- P5 allowed?
p5 = (headline("p5", "Boleh ngga, saham jadi <b>jaminan</b>?", w(5, "boleh"))
      + div("p5-doc", 120, 250, f'{icon("file-contract", 110)}<div><b>POJK 40</b><br/><span>tahun 2017</span></div>', "fact", "width:560px")
      + vstack("p5-req", 120, 470, [("p5-r1", "✓ cuma jaminan <b>tambahan</b>", w(5, "tambahan"), PAPER),
                                    ("p5-r2", "✓ dihitung maks. <b>50%</b> harga pasar", w(5, "setengah"), PAPER),
                                    ("p5-r3", "✓ bukan buat <b>jual beli saham</b>", w(5, "jual"), PAPER)], 22, 900)
      + div("p5-ojk", 120, 880, "OJK.. masih sesuai aturan", "tag", "font-size:38px")
      + div("p5-verdict", 1130, 330, f'<div id="p5-v1" style="color:{INK}">Boleh,</div><div id="p5-v2">belum tentu<br/>aman</div>', "stamp", f"font-size:96px;line-height:1.05;color:{RED};border-color:{RED}"))
pop("#p5-doc", w(5, "peraturan"), 0.45, 1.8); key(w(5, "peraturan"))
type_in("#p5-ojk", w(5, "ojk", 2), box=True)
# "Tapi boleh, belum tentu aman": one stamp in two beats, so the verdict never reads as a plain "boleh"
stamp("#p5-verdict", w(5, "boleh", 4), -6); sfx(w(5, "boleh", 4), "pop.mp3", 0.3)
tw("#p5-v2", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, w(5, "belum"), 0.3); sfx(w(5, "belum"), "error.mp3", 0.18)
panel("p5", COL[0], ROW[1], 1, p5, "OJK, Kontan")

# ---------------------------------------------------------------- P6 risk
jag1 = [(140 + i * 52, 520 - (i * 9) + (34 if i % 2 else -30) + (60 if i > 9 else 0)) for i in range(14)]
jag2 = [(140 + i * 52, 600 - (i * 6) + (-26 if i % 2 else 28) + (70 if i > 8 else 0)) for i in range(14)]
P6_DIV = " ".join(f"{1035 + 5 * math.sin(y / 41) + 2.5 * math.sin(y / 13 + 1):.1f},{y}" for y in range(240, 905, 15))
crash = [(1110, 430), (1180, 410), (1240, 450), (1300, 400), (1370, 500), (1430, 565), (1500, 610)]
p6 = (headline("p6", "Kenapa <b>berisiko</b>?", w(6, "masalah"))
      + div("p6-chart", 110, 230, "", "box", "background:none;border:none;box-shadow:none;width:880px;height:500px")
      + svg(wave(jag1, RUST, 10, "p6-j1") + wave(jag2, BLUE, 10, "p6-j2"), "p6-lines")
      + div("p6-l1", 870, 390, "JARR", "tag", f"font-size:30px;background:{RUST}")
      + div("p6-l2", 870, 560, "PGUN", "tag", f"font-size:30px;background:{BLUE}")
      + div("p6-liq", 140, 760, "kurang <b>likuid</b>.. susah dijual banyak", "lab", "font-size:42px")
      + div("p6-08", 1080, 230, '<div class="yr" style="font-size:80px">2008</div>', "box", "background:none;border:none;box-shadow:none;width:520px;height:440px")
      + svg(f'<polyline points="{P6_DIV}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="28 20" opacity=".55"/>', "p6-div")
      + svg(wave(crash, RED, 12, "p6-cr"), "p6-crash")
      + div("p6-08c", 1100, 650, "saham gadai anjlok barengan", "tag", "font-size:30px")
      + div("p6-big", 1080, 752, 'Yang ngga biasa.. <b>ukurannya</b>', "lab", "font-size:46px;background:" + YELLOW)
      + div("p6-solo", 1090, 870, f'{icon("bank", 80)}<span>Rp40 T, <b>satu bank</b>, tanpa sindikasi</span>', "fact", "background:none;border:none;box-shadow:none;padding:0"))
fade("#p6-chart", w(6, "harga"), 0.3)
draw_line("p6-j1", w(6, "harga"), 2.2); draw_line("p6-j2", w(6, "harga") + 0.15, 2.2)
pop("#p6-l1", w(6, "dua"), 0.35); pop("#p6-l2", w(6, "dua") + 0.15, 0.35); key(w(6, "dua"))
type_in("#p6-liq", w(6, "likuid"), box=True)
tw("#p6-div", {"clipPath": "inset(0% 0% 78% 0%)"}, {"clipPath": "inset(0% 0% 16% 0%)"}, w(6, "krisis") - 0.6, 0.55, "steps(14)")
pop("#p6-08", w(6, "krisis"), 0.45, 1.8); sfx(w(6, "krisis"), "pop.mp3", 0.3)
draw_line("p6-cr", w(6, "anjlok"), 0.9, "power1.in")
type_in("#p6-08c", w(6, "anjlok"), box=True)
pop("#p6-big", w(6, "ukurannya"), 0.4, 2); key(w(6, "ukurannya"))
pop("#p6-solo", w(6, "satu"), 0.4, 2); key(w(6, "satu"))
panel("p6", COL[1], ROW[1], 1, p6, "Kontan, IDX Channel, CORE")

# ---------------------------------------------------------------- P7 how big
def donut(did, x, y, pct, color, label, sub):
    r, c = 150, 2 * math.pi * 150
    return (f'<div id="{did}" class="donut" style="left:{x}px;top:{y}px">'
            f'<svg viewBox="0 0 400 400" width="400" height="400"><circle cx="200" cy="200" r="{r}" fill="none" stroke="#e8dfc4" stroke-width="60"/>'
            f'<circle id="{did}-arc" cx="200" cy="200" r="{r}" fill="none" stroke="{color}" stroke-width="60" stroke-dasharray="{c * pct:.1f} {c:.1f}" transform="rotate(-90 200 200)"/></svg>'
            f'<div class="dl">{label}</div><div class="ds">{sub}</div></div>')


p7 = (headline("p7", "Seberapa besar buat <b>Mandiri</b>?", w(7, "seberapa"))
      + donut("p7-d1", 150, 230, 0.025, RUST, "2,5%", "dibanding total kredit<br/>Rp1.606 T")
      + donut("p7-d2", 690, 230, 0.135, RED, "± 13%", "dibanding modal inti<br/>(perkiraan)")
      + div("p7-bar", 1240, 300, '<div id="p7-fill"></div><div id="p7-lim"></div><div class="bl">batas BMPK 25%</div><div class="bf">Rp40 T</div>', "barbox")
      + div("p7-ok", 1240, 690, "masih di <b>bawah batas</b>", "lab", "font-size:42px")
      + div("p7-one", 150, 880, f'{icon("factory", 64)}<span>satu grup, satu bisnis.. <b>batu bara</b></span>', "fact", "padding:12px 26px"))
pop("#p7-d1", w(7, "dibanding"), 0.45, 1.8); key(w(7, "dibanding"))
pop("#p7-d2", w(7, "dibanding", 2), 0.45, 1.8); key(w(7, "dibanding", 2))
fade("#p7-bar", w(7, "aturannya"), 0.3)
tw("#p7-lim", {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 1}, w(7, "maksimal"), 0.5)
tw("#p7-fill", {"scaleY": 0, "transformOrigin": "50% 100%"}, {"scaleY": 1}, w(7, "jadi"), 0.6)
pop("#p7-ok", w(7, "bawah"), 0.4, 2); key(w(7, "bawah"))
pop("#p7-one", w(7, "satu", 2), 0.4, 2); key(w(7, "satu", 2))
panel("p7", COL[2], ROW[1], 1, p7, "OJK (POJK 32/2018), Antara, laporan Bank Mandiri")

# ---------------------------------------------------------------- P8 what for
p8 = (headline("p8", "Duitnya buat <b>apa</b>?", w(8, "duitnya"))
      + div("p8-off", 120, 230, f'{icon("factory", 70)}<div><b>Resmi</b><br/><span>belanja modal tambang</span></div>', "fact")
      + div("p8-line", 160, 610, "", "tline")
      + div("p8-e1", 140, 470, '<b>16 Sep</b><br/>sepakat beli<br/>30% BYAN', "event")
      + div("p8-e2", 720, 470, '<b>30 Sep</b><br/>saham<br/>digadai', "event")
      + div("p8-e3", 1300, 470, '<b>26 Okt</b><br/>kredit<br/>diumumkan', "event")
      + div("p8-26", 140, 700, "± <b>Rp26 T</b>", "lab", "font-size:48px;background:" + YELLOW)
      + svg(f'<path d="M330 790 C 520 960, 900 960, 1080 790" fill="none" stroke="{RED}" stroke-width="9" stroke-dasharray="22 16"/>', "p8-link")
      + div("p8-q", 650, 860, "?", "qbadge")
      + vstack("p8-no", 1140, 700, [("p8-n1", "Mandiri.. ngga pernah bilang", w(8, "begitu"), PAPER),
                                    ("p8-n2", "Haji Isam.. ngga jelasin", w(8, "jelasin"), PAPER)], 18, 700))
pop("#p8-off", w(8, "resminya"), 0.4, 2); key(w(8, "resminya"))
grow("#p8-line", w(8, "waktunya"), 0.7)
pop("#p8-e2", w(8, "digadai"), 0.4, 2); key(w(8, "digadai"))
pop("#p8-e1", w(8, "sepakat"), 0.4, 2); key(w(8, "sepakat"))
pop("#p8-26", w(8, "sekitar"), 0.4, 2); key(w(8, "sekitar"))
pop("#p8-e3", w(8, "banyak"), 0.4, 2)
grow("#p8-link", w(8, "ngaitin"), 0.7)
pop("#p8-q", w(8, "kejadian"), 0.45, 2.4); sfx(w(8, "kejadian"), "pop.mp3", 0.3)
panel("p8", COL[0], ROW[2], 1, p8, "Katadata, Bloomberg Technoz, Investortrust")

# ---------------------------------------------------------------- P9 chain
nodes = [("p9-a", 760, 210, "Saham <b>JARR/PGUN</b><br/>dijaminkan", "saham"),
         ("p9-b", 1290, 470, "Utang<br/><b>bank negara</b>", "utang"),
         ("p9-c", 760, 760, "Beli saham<br/><b>Bayan</b>", "beli"),
         ("p9-d", 230, 470, "Dibayar dari<br/><b>batu bara</b>", "dibayar")]
coal = [(760 + i * 40, 560 + 40 * math.sin(i * 0.9)) for i in range(11)]
p9 = (headline("p9", "Rantainya", w(9, "rantainya"))
      + svg(arrow_svg(1140, 330, 1300, 440, RED) + arrow_svg(1350, 640, 1150, 780, RED) + arrow_svg(740, 860, 560, 680, RED)
            + arrow_svg(470, 450, 740, 330, RED), "p9-ring")
      + "".join(div(i, x, y, h, "node") for i, x, y, h, _ in nodes)
      + svg(wave(coal, INK, 9), "p9-coal")
      + div("p9-cl", 790, 610, "harga batu bara", "tag", "font-size:28px")
      + div("p9-izin", 1340, 830, "belum berizin ESDM", "stamp", f"font-size:44px;color:{RED};border-color:{RED}"))
for i, *_, word in nodes:
    pop(f"#{i}", w(9, word), 0.4, 2); key(w(9, word))
fade("#p9-ring", w(9, "dibayar"), 0.4)
grow("#p9-coal", w(9, "harga"), 0.8)
type_in("#p9-cl", w(9, "harga"), box=True)
stamp("#p9-izin", w(9, "izin"), -6); sfx(w(9, "izin"), "pop.mp3", 0.3)
panel("p9", COL[1], ROW[2], 1, p9, "Katadata, KabarBursa (ESDM)")

# ---------------------------------------------------------------- P10 default -> P10b vicious circle (inside step 2)
P10BX, P10BY, P10BS = 720, 520, 0.25
p10 = (headline("p10", "Kalo <b>macet</b>?", w(10, "terus"))
       + div("p10-s1", 100, 700, '<span class="num">1</span>Restrukturisasi', "step")
       + div("p10-s3", 1300, 330, '<span class="num">3</span>PKPU / pailit', "step", "opacity:.55"))
pop("#p10-s1", w(10, "restrukturisasi"), 0.4, 2); key(w(10, "restrukturisasi"))
panel("p10", COL[2], ROW[2], 1, p10, "Hukumonline, Kontan")

ring = [("p10b-a", 760, 190, "Jual saham", "jual"), ("p10b-b", 1300, 470, "Harga jatuh", "jatuh"),
        ("p10b-c", 760, 760, "Nilai jaminan turun", "makin"), ("p10b-d", 200, 470, "Harus jual lagi", "makin")]
p10b = (div("p10b-t", 80, 60, '<span class="num">2</span>Jual jaminan', "hd", "font-size:120px")
        + svg(f'<circle cx="960" cy="560" r="330" fill="none" stroke="{RED}" stroke-width="12" stroke-dasharray="30 22"/>', "p10b-ring")
        + "".join(div(i, x, y, h, "node", "font-size:46px") for i, x, y, h, _ in ring)
        + div("p10b-mid", 760, 500, "makin ngga<br/><b>nutup utang</b>", "hd", "font-size:58px;width:400px;text-align:center")
        + div("p10b-rare", 1260, 900, "eksekusi gadai saham <b>jarang</b>", "tag", "font-size:34px")
        + div("p10b-stuck", 80, 900, f'{icon("bank", 56)}<span>bank nyangkut <b>saham ngga laku</b></span>', "fact", "padding:10px 22px;font-size:36px"))
occ = {"makin": 0}
for i, *_, word in ring:
    if word == "makin":
        occ["makin"] += 1
        t = w(10, "makin", occ["makin"])
    else:
        t = w(10, word)
    pop(f"#{i}", t, 0.4, 2); key(t)
fade("#p10b-ring", w(10, "jual"), 0.4)
tw("#p10b-ring", {"rotation": 0, "transformOrigin": "50% 52%"}, {"rotation": 50}, w(10, "jual"), 7.0, "none")
pop("#p10b-mid", w(10, "nutup"), 0.45, 1.8); sfx(w(10, "nutup"), "pop.mp3", 0.3)
type_in("#p10b-rare", w(10, "jarang"), box=True)
pop("#p10b-stuck", w(10, "nyangkut"), 0.4, 2); key(w(10, "nyangkut"))
panel("p10b", COL[2] + P10BX, ROW[2] + P10BY, P10BS, p10b)
pop("#p10b", w(10, "dijual"), 0.45, 1.8)
type_in("#p10b-t", w(10, "dijual") + 0.35, sound=False); key(w(10, "dijual"))

# ---------------------------------------------------------------- P11 personal assets
p11 = (headline("p11", "Harta <b>pribadi</b>nya?", w(11, "harta"))
       + div("p11-pt", 120, 250, f'{icon("factory", 110)}<div class="cap">Harta <b>PT</b></div>', "vault")
       + div("p11-wall", 545, 230, "", "wall")
       + div("p11-me", 630, 250, f'{icon("safe", 110)}<div class="cap">Harta <b>pribadi</b></div>', "vault")
       + div("p11-lim", 120, 640, "tanggung jawab <b>terbatas</b>", "lab", "font-size:40px")
       + div("p11-pg", 120, 750, "jaminan pribadi? <b>publik ngga tahu</b>", "lab", "font-size:40px;background:" + YELLOW)
       + div("p11-doc", 1240, 240, f'{icon("file-contract", 130)}{icon("lock", 80, "position:absolute;right:28px;top:28px")}<div class="cap">Perjanjian kredit<br/><b>tertutup</b></div>', "vault", "width:500px;height:420px")
       + div("p11-niaga", 120, 860, "kalo pailit.. tetap bisa ke <b>Pengadilan Niaga</b>", "lab", "font-size:40px"))
pop("#p11-pt", w(11, "pt"), 0.4, 2); key(w(11, "pt"))
grow("#p11-wall", w(11, "tanggung"), 0.4, "50% 0%")
type_in("#p11-lim", w(11, "terbatas"), box=True)
pop("#p11-me", w(11, "harta", 2), 0.4, 2); key(w(11, "harta", 2))
pop("#p11-pg", w(11, "publik"), 0.4, 2); key(w(11, "publik"))
pop("#p11-doc", w(11, "isi"), 0.4, 2); key(w(11, "isi"))
pop("#p11-niaga", w(11, "pailit"), 0.4, 2); key(w(11, "pailit"))
panel("p11", COL[0], ROW[3], 1, p11, "Hukumonline, UU 37/2004 Pasal 303")

# ---------------------------------------------------------------- P12 who pays
flow = [("p12-f1", "Kredit jumbo <b>macet</b>", "kalo", 2), ("p12-f2", "Laba Mandiri <b>turun</b>", "laba", 1),
        ("p12-f3", "Setoran ke negara <b>turun</b>", "setoran", 1)]
p12 = (headline("p12", "Siapa yang <b>nanggung</b>?", w(12, "pertanyaan"))
       + div("p12-uu", 120, 230, f'{icon("file-contract", 90)}<div><b>UU BUMN 2025</b><br/><span>kerugian BUMN bukan<br/>kerugian negara</span></div>', "fact", "width:660px")
       + div("p12-dir", 120, 470, f'{icon("shield", 80)}<div>Direksi <b>dilindungi</b><br/><span>asal beritikad baik</span></div>', "fact", "width:660px")
       + div("p12-own", 1000, 210, "Mandiri.. <b>±52%</b> milik negara", "lab", "font-size:42px;background:" + YELLOW)
       + div("p12-div", 1000, 310, "dividen ±<b>Rp22,6 T</b> ke Danantara", "tag", "font-size:34px")
       + "".join(div(i, 1000, 420 + k * 120, h, "lab", "font-size:42px") for k, (i, h, _, _) in enumerate(flow))
       + svg(arrow_svg(1080, 500, 1080, 535) + arrow_svg(1080, 620, 1080, 655), "p12-arr")
       + div("p12-cash", 1060, 800, f'{icon("coin", 60)}<span>yang dipinjemin.. <b>duit nasabah</b></span>', "fact", "padding:10px 24px")
       + div("p12-paper", 120, 720, "Di atas kertas.. <b>bukan</b> kerugian negara", "tag", "font-size:36px;background:" + GREY)
       + div("p12-real", 120, 860, "Di dunia nyata.. <b>yang kena kita</b>", "stamp", f"font-size:46px;color:{RED};border-color:{RED}"))
pop("#p12-uu", w(12, "undang-undang"), 0.4, 2); key(w(12, "undang-undang"))
pop("#p12-dir", w(12, "direksinya"), 0.4, 2); key(w(12, "direksinya"))
pop("#p12-own", w(12, "separuhnya"), 0.4, 2); key(w(12, "separuhnya"))
type_in("#p12-div", w(12, "dua"), box=True)
for i, _, word, o in flow:
    pop(f"#{i}", w(12, word, o), 0.4, 2); key(w(12, word, o))
fade("#p12-arr", w(12, "laba"), 0.3)
pop("#p12-cash", w(12, "duit"), 0.4, 2); key(w(12, "duit"))
type_in("#p12-paper", w(12, "atas"), box=True)
stamp("#p12-real", w(12, "nyata"), -3); sfx(w(12, "nyata"), "error.mp3", 0.16)
panel("p12", COL[1], ROW[3], 1, p12, "UU BUMN 2025, Hukumonline, Katadata")

# ---------------------------------------------------------------- P14 closing (search again)
q2 = "kredit bank negara.. dibuka?"
type_on("#p14-q", w(14, "kredit"), len(q2)); typing(w(14, "kredit"), 1.0)
p14 = (div("p14-bar", 310, 120, f'{icon("search", 64)}<div id="p14-q">{q2}</div><div id="p14-cur"></div>', "sbar")
       + div("p14-h", 110, 360, "Harus dibuka<br/><b>seterang-terangnya</b>", "hd", "font-size:120px")
       + div("p14-pub", 120, 690, "kalo macet, yang nanggung <b>publik</b>", "lab", "font-size:46px")
       + div("p14-cta", 960, 860, "Pertanyaanmu? Tulis di <b>komentar</b>", "lab", "font-size:44px;background:" + YELLOW))
type_in("#p14-h", w(14, "dibuka"))
pop("#p14-pub", w(14, "publik"), 0.4, 2); key(w(14, "publik"))
pop("#p14-cta", w(14, "tulis"), 0.45, 2); sfx(w(14, "tulis"), "pop.mp3", 0.3)
tw("#p14-cur", {"opacity": 1}, {"opacity": 0, "repeat": 9, "yoyo": True}, w(14, "kamu"), 0.4, "steps(1)")
panel("p14", COL[2], ROW[3], 1, p14)

# ---------------------------------------------------------------- red question badges + HUD questions (block 13)
BADGES = [("bq1", "p6", "sindikasi"), ("bq2", "p8", "bayan"), ("bq3", "p11", "jaminan"), ("bq4", "p2", "kekuasaan")]
for bid, pid, word in BADGES:
    cx, cy = centre(pid)
    WORLD.append(div(bid, cx + 520, cy - 820, "?", "qbig"))
    pop(f"#{bid}", w(13, word), 0.5, 2.4); sfx(w(13, word), "pop.mp3", 0.3)
HUDQ = [("hq1", "Kenapa satu bank negara <b>nanggung sendirian</b>?", "kenapa"),
        ("hq2", "Duitnya buat tambang, atau <b>beli Bayan</b>?", "duitnya"),
        ("hq3", "Ada <b>jaminan pribadi</b> atau ngga?", "ada"),
        ("hq4", "Kalo bukan orang <b>dekat kekuasaan</b>, semulus ini?", "dan")]
HUD.append('<div id="hud-q" style="position:absolute;left:1180px;top:150px;width:660px;display:flex;flex-direction:column;gap:22px">'
           + "".join(f'<div id="{i}" class="hq"><span>?</span><div>{h}</div></div>' for i, h, _ in HUDQ) + "</div>")
for i, _, word in HUDQ:
    rise(f"#{i}", w(13, word), 30); key(w(13, word))
tw("#hud-q", {"opacity": 1}, {"opacity": 0}, ls(14) - 0.3, 0.4, "power1.in")
HUD.append('<div id="hud-tag" class="rubrik">SELANCAR</div>')
pop("#hud-tag", 0.05, 0.4, 2)
tw("#hud-tag", {"opacity": 1}, {"opacity": 0}, 2.6, 0.4, "power1.in")

# ---------------------------------------------------------------- threads between consecutive cards
ORDER = ["p1", "p2", "p3", "p4", "p5", "p6", "p7", "p8", "p9", "p10", "p11", "p12", "p14"]
LINE_OF = {"p2": 2, "p3": 3, "p4": 4, "p5": 5, "p6": 6, "p7": 7, "p8": 8, "p9": 9, "p10": 10, "p11": 11, "p12": 12, "p14": 14}
for a, b in zip(ORDER, ORDER[1:]):
    if b == "p4":
        continue  # P4 sits inside P1; no thread needed
    a2 = "p1" if a == "p4" else a
    string(f"th-{b}", centre(a2), centre(b), ls(LINE_OF[b]) - 0.5)

# ================================================================== camera path
sx, sy, _ = fit("p1")
cam_start((760, 260, math.log(1.4)))                  # open tight on the search bar
move(w(1, "dari") - 0.2, fit("p1"), 1.3, 0, whoosh=False)
go("p2", 2)
go("p3", 3)
go("p4", 4, 2.4, -1.25, 0.9)                            # back over the board and dive into the news result
go("p5", 5, 2.0, -0.95, 0.7)
go("p6", 6)
go("p7", 7)
go("p8", 8, 2.0, -1.0, 0.7)
go("p9", 9)
go("p10", 10)
move(w(10, "jual") - 1.1, fit("p10b"), 1.3, 0)          # zoom-through into step 2
go("p11", 11, 2.3, -1.25, 0.8)
go("p12", 12)
OV_S = 0.165                                            # whole board, pushed left so the questions fit on the right
ov = (3360 + (960 - 600) / OV_S, 2940, math.log(OV_S))
move(ls(13) - 0.4, ov, 3.0, 0, "power2.inOut")
go("p14", 14, 2.4, 0, 0.3)
if STATE["t"] < TOTAL:
    CAM.append([STATE["t"], TOTAL, STATE["c"], (STATE["c"][0], STATE["c"][1], STATE["c"][2] + DRIFT), 0, "sine.inOut"])

cam_js = json.dumps([[round(a, 3), round(b, 3), [round(v, 4) for v in f], [round(v, 4) for v in t], arc, e] for a, b, f, t, arc, e in CAM])

# ================================================================== write board composition
CSS = f"""
@font-face {{ font-family: "Rubik"; src: url("assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
@font-face {{ font-family: "Open Sans"; src: url("assets/fonts/open-sans.woff2") format("woff2"); font-weight: 300 800; }}
#board-root {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: #e9dfc3; font-family: "Open Sans", sans-serif; color: {INK}; }}
#world {{ position: absolute; left: 0; top: 0; width: 1px; height: 1px; transform-origin: 0 0; }}
#bg {{ position: absolute; left: -6000px; top: -6000px; width: 20000px; height: 19000px; background-color: #ede3c8;
  background-image: linear-gradient(rgba(43,33,24,.07) 4px, transparent 4px), linear-gradient(90deg, rgba(43,33,24,.07) 4px, transparent 4px);
  background-size: 120px 120px; }}
.thread {{ position: absolute; }}
.pw {{ position: absolute; }}
.pn {{ position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; transform-origin: 0 0; background: {PAPER}; border: 10px solid {INK};
  border-radius: 44px; box-shadow: 22px 22px 0 rgba(43,33,24,.16); overflow: hidden; }}
.pn > div {{ position: absolute; }}
.sv {{ position: absolute; left: 0; top: 0; width: 1920px; height: 1080px; overflow: visible; }}
.hd {{ font-family: "Rubik"; font-weight: 900; letter-spacing: -.02em; line-height: 1.04; color: {INK}; }}
.hd b, .lab b, .fact b, .node b, .event b, .vault b, .hq b {{ color: {RUST}; }}
.lab {{ display: inline-block; padding: 14px 28px 16px; border-radius: 22px; background: {PAPER}; color: {INK}; font: 800 46px/1.1 "Rubik"; border: 6px solid {INK}; white-space: nowrap; }}
.tag {{ padding: 12px 24px; border-radius: 16px; background: {INK}; color: #fff; font: 700 34px/1.2 "Open Sans", sans-serif; white-space: nowrap; }}
.tag b {{ color: {YELLOW}; }}
.stamp {{ padding: 10px 30px; border: 10px solid {INK}; border-radius: 18px; font-family: "Rubik"; font-weight: 900; letter-spacing: .02em; line-height: 1;
  background: rgba(253,249,218,.85); text-align: center; }}
.stamp b {{ color: inherit; }}
.sbar {{ width: 1300px; height: 130px; border: 8px solid {INK}; border-radius: 70px; background: #fff; display: flex; align-items: center; gap: 28px; padding: 0 44px;
  box-shadow: 12px 12px 0 rgba(43,33,24,.14); }}
.sbar > div:first-of-type {{ font: 600 54px "Open Sans", sans-serif; white-space: nowrap; }}
#p1-cur, #p14-cur {{ width: 6px; height: 64px; background: {INK}; margin-left: -18px; }}
.qcard {{ width: 620px; padding: 40px 44px; border: 8px solid {INK}; border-radius: 34px; background: {YELLOW}; font: 900 66px/1.08 "Rubik"; transform: rotate(2deg); }}
.qcard b {{ color: {RED}; }}
.browser {{ width: 1920px; height: 110px; background: {INK}; display: flex; align-items: center; gap: 22px; padding: 0 50px; }}
.browser .dot {{ width: 34px; height: 34px; border-radius: 50%; background: {ORANGE}; display: inline-block; }}
.browser .url {{ margin-left: 40px; padding: 12px 40px; border-radius: 40px; background: #fff; font: 600 40px "Open Sans", sans-serif; color: {INK}; }}
.ring {{ width: 440px; height: 440px; border-radius: 50%; border: 14px solid {RUST}; background: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
.ring .big {{ font: 900 130px/1 "Rubik"; color: {RUST}; }}
.ring .small {{ font: 700 34px/1.2 "Open Sans"; text-align: center; margin-top: 10px; }}
.fact {{ display: flex; align-items: center; gap: 26px; padding: 22px 34px; border: 6px solid {INK}; border-radius: 26px; background: #fff; font: 800 46px/1.15 "Rubik"; box-shadow: 10px 10px 0 rgba(43,33,24,.12); white-space: nowrap; }}
.fact span {{ font: 600 34px/1.2 "Open Sans", sans-serif; }}
.archive {{ width: 440px; height: 560px; border: 8px solid {INK}; border-radius: 26px; background: #efe2bd; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px; transform: rotate(-3deg); }}
.yr {{ font: 900 110px/1 "Rubik"; color: {RED}; }}
.cap {{ font: 800 40px/1.15 "Rubik"; text-align: center; }}
.box {{ border: 6px solid {INK}; border-radius: 24px; background: #fff; }}
#p6-08 {{ display: flex; justify-content: center; padding-top: 30px; }}
.donut {{ position: absolute; width: 400px; text-align: center; }}
.donut .dl {{ position: absolute; left: 0; top: 150px; width: 400px; font: 900 76px/1 "Rubik"; }}
.donut .ds {{ margin-top: 18px; font: 700 34px/1.2 "Open Sans"; }}
.barbox {{ width: 520px; height: 360px; border: 6px solid {INK}; border-radius: 22px; background: #fff; }}
#p7-fill {{ position: absolute; left: 70px; bottom: 0; width: 160px; height: 187px; background: {RED}; border-top: 6px solid {INK}; }}
#p7-lim {{ position: absolute; left: 20px; bottom: 346px; width: 480px; height: 0; border-top: 8px dashed {INK}; bottom: 340px; }}
.bl {{ position: absolute; right: 24px; top: 30px; font: 800 34px "Rubik"; }}
.bf {{ position: absolute; left: 260px; bottom: 150px; font: 900 48px "Rubik"; color: {RED}; }}
.tline {{ width: 1600px; height: 10px; background: {INK}; border-radius: 6px; }}
.event {{ width: 380px; padding: 18px 22px; border: 6px solid {INK}; border-radius: 22px; background: #fff; font: 700 36px/1.2 "Open Sans"; text-align: center; }}
.event b {{ font: 900 44px "Rubik"; }}
.qbadge {{ width: 120px; height: 120px; border-radius: 50%; background: {RED}; color: #fff; font: 900 96px/120px "Rubik"; text-align: center; border: 6px solid {INK}; }}
.node {{ width: 420px; padding: 24px 20px; border: 7px solid {INK}; border-radius: 28px; background: #fff; font: 800 44px/1.15 "Rubik"; text-align: center; box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
.step {{ width: 580px; height: 220px; border: 8px solid {INK}; border-radius: 28px; background: #fff; font: 900 46px/1.1 "Rubik"; display: flex; align-items: center; gap: 22px; padding: 0 34px; }}
.num {{ display: inline-block; width: 90px; height: 90px; border-radius: 22px; background: {RUST}; color: #fff; text-align: center; font: 900 66px/90px "Rubik"; flex: none; margin-right: 20px; }}
.vault {{ width: 380px; height: 330px; border: 8px solid {INK}; border-radius: 28px; background: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px; }}
.wall {{ width: 30px; height: 520px; background: {INK}; border-radius: 10px; }}
.qbig {{ position: absolute; width: 520px; height: 520px; border-radius: 50%; background: {RED}; color: #fff; font: 900 420px/520px "Rubik"; text-align: center; border: 26px solid {INK}; }}
.src {{ right: 50px; bottom: 30px; z-index: 50; padding: 2px 12px; border-radius: 10px; background: rgba(253,249,218,.92); font: 600 26px "Open Sans"; color: rgba(43,33,24,.6); }}
.src b {{ font-weight: 800; color: rgba(43,33,24,.75); }}
.hq {{ display: flex; align-items: center; gap: 22px; padding: 18px 26px; border: 6px solid {INK}; border-radius: 24px; background: {PAPER}; font: 800 36px/1.15 "Rubik"; box-shadow: 10px 10px 0 rgba(43,33,24,.18); }}
.hq span {{ flex: none; width: 70px; height: 70px; border-radius: 50%; background: {RED}; color: #fff; font: 900 52px/70px "Rubik"; text-align: center; }}
.rubrik {{ position: absolute; left: 70px; top: 54px; padding: 12px 30px; border-radius: 16px; background: {RUST}; color: #fff; font: 900 40px "Rubik"; letter-spacing: .14em; border: 5px solid {INK}; }}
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
          world.style.transform = "translate(" + (960 - cx * s).toFixed(2) + "px," + (540 - cy * s).toFixed(2) + "px) scale(" + s.toFixed(5) + ")";
        }}
        applyCam(0);
        tl.to(cam, {{ t: {TOTAL}, duration: {TOTAL}, ease: "none", onUpdate: () => applyCam(cam.t) }}, 0);
"""

board = f"""<!doctype html>
<!-- Generated by tools/build.py: edit there, not here. The whole film is one infinite canvas. -->
<html lang="id">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{CSS}</style>
  </head>
  <body>
    <div id="board-root" data-composition-id="board" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080" data-layout-allow-overflow data-layout-allow-overlap>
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
DUR = {"whoosh.mp3": 0.57, "whoosh-short.mp3": 0.57, "pop.mp3": 0.72, "typing-cut.mp3": 1.08, "key-press.mp3": 0.4, "error.mp3": 1.62}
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
<html lang="id" data-resolution="landscape">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #e9dfc3; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #e9dfc3; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
      <div id="board" class="clip" data-composition-id="board" data-composition-src="compositions/board.html" data-start="0" data-duration="{TOTAL}" data-track-index="0" data-track-kind="graphics" data-width="1920" data-height="1080"></div>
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

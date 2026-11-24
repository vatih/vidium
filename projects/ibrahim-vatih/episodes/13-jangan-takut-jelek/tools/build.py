"""Episode 13 "Jangan Takut Jelek" (Growth Mindset, Reels 9:16).

One canvas, one camera (engine in tools/board.py, from episode 11). Three rows of three cards:
P1 hook, P2 versi pertama, P3 menjahit | P4 takut = tanda tumbuh, P5 hal terburuk, P6 respon ke kritik |
P7 cari kritik, P8 empat langkah, P9 penutup. The thread is a stack of numbered drafts (V1 messy, later
versions cleaner), which ends as a staircase in P9.

Photos are web images turned into cutout stickers (assets/images/st, sources in assets/SUMBER.md).

  python tools/assemble.py   (VO 1.2x + tools/timing.json)
  python tools/build.py      (index.html + compositions/board.html)
"""
from board import *  # noqa: F401,F403

SRC = "Rintik Obrolan, YouTube"


# ------------------------------------------------------------------ helpers
def sticker(sid, name, x, y, wpx, rot=0):
    return div(sid, x, y, f'<img src="assets/images/st/{name}" alt="" />', "stk", f"width:{wpx}px;rotate:{rot}deg")


def slap(sel, t, snd=True):
    tw(sel, {"scale": 1.35, "opacity": 0, "rotation": 8, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "rotation": 0}, t, 0.4, "back.out(1.8)")
    if snd:
        sfx(t, "pop.mp3", 0.3)


def num(cid, n, x, y, t):
    pop(f"#{cid}", t, 0.4, 2.4); key(t)
    return div(cid, x, y, str(n), "num")


def strike(lid, x0, x1, y, t, snd=True):
    out = pline([(x0 + (x1 - x0) * k / 6, y + (8 if k % 2 else -8)) for k in range(7)], RED, 9, lid)
    draw(lid, t, 0.3)
    if snd:
        sfx(t, "error.mp3", 0.1)
    return out


def ellipse(cx, cy, rx, ry, a0=-1.75, turns=1.08, n=40):
    """Hand-drawn ring: a little over one turn so the ends overlap like a pen circle."""
    return [(cx + rx * math.cos(a0 + 2 * math.pi * turns * k / n), cy + ry * math.sin(a0 + 2 * math.pi * turns * k / n)) for k in range(n + 1)]


def paper(pid, x, y, wd, ht, ver, mess=0, rot=0):
    """A draft sheet with a version badge. mess 2 = wobbly lines + red cross-outs, 1 = a little red, 0 = clean."""
    rows, yy, k = [], 70, 0
    while yy < ht - 40:
        x1 = wd - 34 - (k * 37 % 90)
        if mess:
            pts = [(30 + j * (x1 - 30) / 8, yy + (6 if j % 2 else -6) * (mess / 2)) for j in range(9)]
            rows.append(f'<polyline points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" opacity=".55"/>')
        else:
            rows.append(f'<line x1="30" y1="{yy}" x2="{x1}" y2="{yy}" stroke="{INK}" stroke-width="7" stroke-linecap="round" opacity=".4"/>')
        yy += 44 if ht > 300 else 34
        k += 1
    red = ""
    if mess >= 1:
        red += f'<path d="M24 {ht * .28:.0f} L{wd - 30} {ht * .36:.0f}" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>'
    if mess >= 2:
        red += (f'<path d="M30 {ht * .58:.0f} L{wd * .7:.0f} {ht * .66:.0f} M30 {ht * .66:.0f} L{wd * .7:.0f} {ht * .58:.0f}" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>'
                f'<path d="M{wd * .55:.0f} {ht * .84:.0f} q20 -30 40 0 t40 0 t40 0" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>')
    col = {2: SOFTRED, 1: YELLOW}.get(mess, SOFTGREEN)
    return div(pid, x, y, f'<svg viewBox="0 0 {wd} {ht}" style="position:absolute;left:0;top:0;width:{wd}px;height:{ht}px">{"".join(rows)}{red}</svg>'
               f'<div class="ver" style="background:{col}">V{ver}</div>', "paper", f"width:{wd}px;height:{ht}px;rotate:{rot}deg")


def bolt(x, y, s=1.0):
    return (f'<path d="M{x} {y} l{-28 * s:.0f} {58 * s:.0f} h{24 * s:.0f} l{-16 * s:.0f} {52 * s:.0f} l{46 * s:.0f} {-70 * s:.0f} h{-26 * s:.0f} l{18 * s:.0f} {-40 * s:.0f} Z" '
            f'fill="{YELLOW}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')


def monster(gid, cx, cy, r):
    """Shadowy blob with two eyes: the fear, before the worst-case question shrinks it."""
    pts = [(cx + r * (1 + .12 * math.sin(5 * a)) * math.cos(a), cy + r * .9 * (1 + .12 * math.sin(5 * a)) * math.sin(a)) for a in [2 * math.pi * k / 40 for k in range(40)]]
    d = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts) + " Z"
    return (f'<g id="{gid}"><path d="{d}" fill="#5a4a3c" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<ellipse cx="{cx - r * .32:.0f}" cy="{cy - r * .15:.0f}" rx="{r * .14:.0f}" ry="{r * .18:.0f}" fill="#fff"/>'
            f'<ellipse cx="{cx + r * .32:.0f}" cy="{cy - r * .15:.0f}" rx="{r * .14:.0f}" ry="{r * .18:.0f}" fill="#fff"/>'
            f'<circle cx="{cx - r * .3:.0f}" cy="{cy - r * .1:.0f}" r="{r * .06:.0f}" fill="{INK}"/><circle cx="{cx + r * .34:.0f}" cy="{cy - r * .1:.0f}" r="{r * .06:.0f}" fill="{INK}"/>'
            f'<path d="M{cx - r * .35:.0f} {cy + r * .3:.0f} q{r * .17:.0f} {-r * .15:.0f} {r * .35:.0f} 0 t{r * .35:.0f} 0" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>')


def wiggle(sel, t, rot=4, n=5):
    JS.append(f'tl.to("{sel}", {{"rotation": {rot}, "duration": 0.08, "yoyo": true, "repeat": {n}, "ease": "sine.inOut"}}, {round(t, 3)});')


def clip_in(sel, t, dur=0.4, n=10):
    tw(sel, {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, t, dur, f"steps({n})")


# ================================================================== panel layout
PX = {"p1": (0, 0), "p2": (1400, 0), "p3": (2800, 0),
      "p4": (0, 2500), "p5": (1400, 2500), "p6": (2800, 2500),
      "p7": (0, 4900), "p8": (1400, 4900), "p9": (2800, 4900)}

# ---------------------------------------------------------------- P1 hook
p1 = (div("p1-h", 90, 190, "Ngga jadi <b>mulai</b>..", "hd", "font-size:96px;width:900px")
      + div("p1-t1", 90, 340, "takut hasilnya <b>jelek</b>", "tag", "font-size:38px")
      + div("p1-t2", 90, 440, "takut ngga <b>sebagus kemarin</b>", "tag", "font-size:38px")
      + paper("p1-pp", 90, 590, 400, 520, 1, 0, -3)
      + div("p1-cur", 140, 650, "", "cur")
      + vstack("p1-v", 560, 640, [("p1-v0", "ditunda", w(1, "ditunda"), PAPER),
                                  ("p1-v1", "dipoles terus", w(1, "dipoles"), PAPER),
                                  ("p1-v2", "nunggu <b>sempurna</b>", w(1, "nunggu"), PAPER)], gap=26, width=430, size=42)
      + svg(strike("p1-s0", 545, 760, 707, w(1, "padahal") + 0.2, False), "p1-ss")
      + div("p1-pad", 90, 1220, "padahal.. prinsip yang <b>kebalikannya</b>", "tag", "font-size:38px")
      + div("p1-big", 90, 1330, "Jangan takut<br/><b>JELEK.</b>", "hd", "font-size:150px;width:900px"))
type_in("#p1-h", w(1, "banyak") + 0.1)
type_in("#p1-t1", w(1, "takut"), box=True)
type_in("#p1-t2", w(1, "takut", 2), box=True)
slap("#p1-pp", w(1, "akhirnya"))
JS.append(f'tl.fromTo("#p1-cur", {{"opacity": 0}}, {{"opacity": 1, "duration": 0.01, "yoyo": true, "repeat": 9, "repeatDelay": 0.35}}, {w(1, "akhirnya") + 0.3});')
wiggle("#p1-pp", w(1, "dipoles") + 0.1, -6, 5)
to("#p1-pp", {"opacity": 0.45}, w(1, "sempurna"), 0.5)
type_in("#p1-pad", w(1, "padahal"), box=True)
type_in("#p1-big", w(1, "jangan"))
panel("p1", *PX["p1"], p1)

# ---------------------------------------------------------------- P2 the first version is meant to be bad
CIR = [ellipse(230, 320, 120, 46), ellipse(330, 470, 140, 50), ellipse(220, 600, 120, 46)]
p2 = (div("p2-src", 90, 190, '<div>Raditya Dika<br/><span>di sebuah obrolan podcast</span></div>', "fact")
      + sticker("p2-mic", "mic_cutout.png", 790, 150, 170, 6)
      + div("p2-pw", 90, 520, paper("p2-pp", 0, 0, 440, 600, 1, 2, -2)
            + f'<svg viewBox="0 0 440 600" style="position:absolute;left:0;top:0;width:440px;height:600px;overflow:visible">{"".join(pline(c, RED, 9, f"p2-c{k}") for k, c in enumerate(CIR))}</svg>', "", "width:440px;height:600px")
      + div("p2-lt", 580, 540, "latihan pertama", "tag", "font-size:34px")
      + div("p2-pj", 580, 640, "pasti jelek", "stamp", f"font-size:52px;color:{RED};border-color:{RED}")
      + div("p2-np", 580, 800, "ngga <b>panik</b>", "lab", f"font-size:46px;background:{SOFTGREEN}")
      + div("p2-jd", 580, 940, "jeleknya <b>di sini</b>..", "tag", "font-size:34px")
      + divider_h("p2-div", 1190, w(2, "guru") - 0.2)
      + div("p2-gr", 90, 1240, "guru nulisnya..", "tag", "font-size:34px")
      + div("p2-q", 90, 1330, "Hasil pertama pasti <b>biasa aja</b>", "hq", "width:900px;font-size:48px")
      + paper("p2-v1", 90, 1500, 190, 250, 1, 2, -4)
      + svg(arrow_svg(320, 1630, 660, 1630, INK, 9, True), "p2-ar")
      + div("p2-pk", 340, 1520, "putaran kedua", "tag", f"font-size:32px;background:{GREEN}")
      + paper("p2-v2", 700, 1500, 190, 250, 2, 0, 3))
pop("#p2-src", w(2, "raditya"), 0.45, 1.8); key(w(2, "raditya"))
slap("#p2-mic", w(2, "stand-up"))
slap("#p2-pw", w(2, "latihan"))
type_in("#p2-lt", w(2, "latihan") + 0.1, box=True, sound=False); key(w(2, "latihan") + 0.1)
stamp("#p2-pj", w(2, "jelek"), -5); sfx(w(2, "jelek"), "error.mp3", 0.12)
type_in("#p2-np", w(2, "panik"), box=True)
for k in range(3):
    draw(f"p2-c{k}", w(2, "jeleknya") + k * 0.35, 0.35)
    key(w(2, "jeleknya") + k * 0.35)
type_in("#p2-jd", w(2, "jeleknya"), box=True, sound=False)
type_in("#p2-gr", w(2, "guru"), box=True)
type_in("#p2-q", w(2, "hasil"), box=True)
slap("#p2-v1", w(2, "nanti"), False)
dash_draw("p2-ar", w(2, "perbaiki"), 300, 700, 9, 0.5)
type_in("#p2-pk", w(2, "putaran"), box=True, sound=False)
slap("#p2-v2", w(2, "kedua"))
sfx(w(2, "kedua") + 0.1, "ui-action-complete.mp3", 0.22)
panel("p2", *PX["p2"], p2, SRC)

# ---------------------------------------------------------------- P3 skill is like sewing
ST = [(100, 620)] + [(100 + k * 40, 620 + (70 * max(0, 1 - k / 12)) * (1 if k % 2 else -1)) for k in range(1, 23)]
CX, CY, R = 540, 1060, 210
ARCS = [[(CX + R * math.cos(a), CY + R * math.sin(a)) for a in [a0 + (a1 - a0) * j / 12 for j in range(13)]]
        for a0, a1 in ((-1.25, 0.25), (0.75, 2.4), (2.95, 4.45))]


def arc_head(pts):
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    return [(x2 - 32 * math.cos(a - 0.55), y2 - 32 * math.sin(a - 0.55)), (x2, y2), (x2 - 32 * math.cos(a + 0.55), y2 - 32 * math.sin(a + 0.55))]


p3 = (div("p3-h", 90, 190, "Skill itu kayak<br/><b>menjahit</b>", "hd", "font-size:84px;width:560px")
      + sticker("p3-sew", "sewing_cutout.png", 650, 170, 340, 4)
      + svg(pline(ST, RUST, 10, "p3-st"), "p3-sts")
      + div("p3-l0", 90, 720, "tusukan pertama", "tag", "font-size:32px")
      + div("p3-l1", 720, 720, "terampil", "tag", f"font-size:32px;background:{GREEN}")
      + svg('<g id="p3-cyg">' + "".join(pline(a, INK, 9, f"p3-a{k}") + pline(arc_head(a), INK, 9, f"p3-ah{k}") for k, a in enumerate(ARCS)) + '</g>', "p3-cy")
      + div("p3-n0", 360, 800, "nunggu bagus", "lab", "font-size:40px")
      + div("p3-n1", 610, 1250, "ngga mulai", "lab", "font-size:40px")
      + div("p3-n2", 90, 1250, "ngga latihan", "lab", "font-size:40px")
      + svg(f'<path id="p3-cut" d="M690 900 L790 1000" stroke="{RED}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M790 900 L690 1000" stroke="{RED}" stroke-width="16" stroke-linecap="round"/>', "p3-cuts")
      + div("p3-k", 90, 1440, "Komika.. <b>naik panggung</b>", "lab", f"font-size:48px;background:{YELLOW}")
      + div("p3-p", 90, 1580, "Produk bagus.. bikin yang <b>jelek dulu</b>", "lab", f"font-size:44px;background:{YELLOW}"))
type_in("#p3-h", w(3, "skill"))
slap("#p3-sew", w(3, "menjahit"))
type_in("#p3-l0", w(3, "makin") - 0.2, box=True, sound=False); key(w(3, "makin") - 0.2)
draw("p3-st", w(3, "makin"), 1.6, "none")
type_in("#p3-l1", w(3, "terampil"), box=True, sound=False); key(w(3, "terampil")); sfx(w(3, "terampil"), "sparkle.mp3", 0.14)
for k, word in enumerate(("nunggu", "mulai", "pernah")):
    t = w(3, word)
    pop(f"#p3-n{k}", t, 0.4, 2); key(t)
    draw(f"p3-a{k}", t + 0.15, 0.45); draw(f"p3-ah{k}", t + 0.55, 0.15)
JS.append(f'tl.to("#p3-cyg", {{"rotation": 360, "svgOrigin": "{CX} {CY}", "duration": 1.0, "ease": "power1.inOut"}}, {w(3, "jam")});')
clip_in("#p3-cuts", w(3, "cara") - 0.1, 0.3, 4); sfx(w(3, "cara") - 0.1, "glitch-1.mp3", 0.16)
type_in("#p3-k", w(3, "komika"), box=True)
type_in("#p3-p", w(3, "cara", 2), box=True)
panel("p3", *PX["p3"], p3)

# ---------------------------------------------------------------- P4 fear is a sign of growth
OC, OR, IR = (540, 900), 330, 160
p4 = (div("p4-h", 90, 190, "Takut itu <b>tanda</b>..", "hd", "font-size:96px;width:900px")
      + svg(f'<circle id="p4-of" cx="{OC[0]}" cy="{OC[1]}" r="{OR}" fill="#fbe6a6"/>'
            + pline(ellipse(OC[0], OC[1], OR, OR, -1.6, 1.0, 60), INK, 8, "p4-o")
            + f'<circle id="p4-if" cx="{OC[0]}" cy="{OC[1]}" r="{IR}" fill="{SOFTGREEN}"/>'
            + pline(ellipse(OC[0], OC[1], IR, IR, -1.6, 1.0, 40), INK, 8, "p4-i")
            + f'<g id="p4-b0">{bolt(260, 640)}</g><g id="p4-b1">{bolt(840, 700)}</g><g id="p4-b2">{bolt(800, 1080, 0.9)}</g>', "p4-g")
      + div("p4-ol", 350, 590, "wilayah <b>baru</b>", "lab", "font-size:42px")
      + div("p4-il", 410, 860, "zona gampang", "tag", f"font-size:32px;background:{GREEN}")
      + div("p4-np", 300, 1260, "ngga ada yang dipelajari", "tag", "font-size:34px")
      + div("p4-sb", 90, 1380, "sinyal buat berhenti", "lab", "font-size:46px;background:#e6e0d4")
      + svg(strike("p4-sx", 75, 590, 1418, w(4, "berhenti") + 0.3), "p4-sxs")
      + div("p4-en", 90, 1510, "Itu <b>energi</b>", "lab", f"font-size:64px;background:{YELLOW}")
      + div("p4-tt", 90, 1660, "ada <b>tantangan</b> yang lagi dihadapi", "tag", "font-size:36px"))
type_in("#p4-h", w(4, "rasa", 2))
fade("#p4-of", w(4, "wilayah") - 0.1, 0.4)
draw("p4-o", w(4, "wilayah") - 0.1, 0.8)
type_in("#p4-ol", w(4, "wilayah") + 0.2, box=True)
for k in range(3):
    pop(f"#p4-b{k}", w(4, "tanda") + k * 0.18, 0.35, 2.6); key(w(4, "tanda") + k * 0.18)
fade("#p4-if", w(4, "semuanya"), 0.3)
draw("p4-i", w(4, "semuanya"), 0.5)
type_in("#p4-il", w(4, "gampang"), box=True, sound=False); key(w(4, "gampang"))
type_in("#p4-np", w(4, "pelajari"), box=True)
pop("#p4-sb", w(4, "sinyal"), 0.4, 2); key(w(4, "sinyal"))
pop("#p4-en", w(4, "energi"), 0.45, 2.4); key(w(4, "energi")); sfx(w(4, "energi"), "sparkle.mp3", 0.16)
for k in range(3):
    JS.append(f'tl.to("#p4-b{k}", {{"scale": 1.25, "transformOrigin": "50% 50%", "duration": 0.15, "yoyo": true, "repeat": 1}}, {w(4, "energi") + k * 0.1});')
type_in("#p4-tt", w(4, "tantangan"), box=True)
panel("p4", *PX["p4"], p4)

# ---------------------------------------------------------------- P5 ask what the worst case is
p5 = (div("p5-t", 90, 190, "satu pertanyaan..", "tag", "font-size:36px")
      + div("p5-q", 140, 280, "Apa hal <b>terburuk</b><br/>kalo gagal?", "qcard")
      + sticker("p5-clap", "clap_cutout.png", 80, 580, 270, -6)
      + div("p5-mm", 390, 600, "Malam Minggu Miko", "lab", "font-size:44px")
      + div("p5-bp", 390, 720, "belum pernah <b>nyutradarain</b>", "tag", "font-size:32px")
      + svg(f'<g id="p5-door"><rect x="100" y="900" width="230" height="330" rx="10" fill="#c98a55" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="150" y="940" width="130" height="80" rx="10" fill="{BLUE}" stroke="{INK}" stroke-width="6"/>'
            f'<text x="215" y="998" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="48" fill="#fff">WC</text>'
            f'<circle cx="300" cy="1080" r="13" fill="{YELLOW}" stroke="{INK}" stroke-width="5"/></g>', "p5-ds")
      + div("p5-bb", 390, 880, "master shot <b>dulu</b>?", "bub2")
      + div("p5-se", 390, 1030, '<span class="mag">⌕</span><div id="p5-st">master shot itu apa</div>', "search")
      + svg(monster("p5-mo", 260, 1480, 170), "p5-ms")
      + div("p5-ht", 480, 1330, "hal <b>terburuknya</b>?", "lab", "font-size:42px")
      + div("p5-kl", 480, 1450, "paling ngga dapet <b>kerjaan lagi</b>", "tag", "font-size:30px")
      + div("p5-sm", 90, 1690, "ngga semenakutkan itu", "stamp", f"font-size:52px;color:{GREEN};border-color:{GREEN}"))
type_in("#p5-t", w(5, "satu"), box=True)
type_in("#p5-q", w(5, "apa"), box=True)
fade("#p5-ms", w(5, "apa") + 0.3, 0.3)
tw("#p5-mo", {"scale": 0.6, "svgOrigin": "260 1480"}, {"scale": 1.15}, w(5, "apa") + 0.3, 1.2, "power2.out")
slap("#p5-clap", w(5, "serial"))
type_in("#p5-mm", w(5, "malam"), box=True)
type_in("#p5-bp", w(5, "belum"), box=True, sound=False); key(w(5, "belum"))
pop("#p5-bb", w(5, "master"), 0.4, 2); sfx(w(5, "master"), "pop.mp3", 0.28)
tw("#p5-ds", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, w(5, "wc") - 0.2, 0.35); key(w(5, "wc"))
fade("#p5-se", w(5, "googling") - 0.15, 0.15)
type_in("#p5-st", w(5, "googling"))
type_in("#p5-ht", w(5, "hal", 2), box=True, sound=False); key(w(5, "hal", 2))
to("#p5-mo", {"scale": 0.38}, w(5, "paling"), 0.9, "power2.inOut")
type_in("#p5-kl", w(5, "kerjaan") - 0.2, box=True)
stamp("#p5-sm", w(5, "semenakutkan"), -4); sfx(w(5, "semenakutkan"), "chime.mp3", 0.2)
panel("p5", *PX["p5"], p5, SRC)

# ---------------------------------------------------------------- P6 we choose the response
FS = [(540, 960), (540, 1090)]
FL = [(540, 1090), (420, 1170), (250, 1300)]
FR = [(540, 1090), (660, 1170), (830, 1300)]
p6 = (div("p6-h", 90, 190, "Dibilang <b>jelek</b>?", "hd", "font-size:96px;width:900px")
      + paper("p6-pp", 90, 340, 280, 380, 1, 2, -3)
      + div("p6-bb", 420, 360, "jelek banget..", "bub2")
      + div("p6-om", 420, 520, "omongan orang..<br/><b>ngga bisa diatur</b>", "tag", "font-size:36px")
      + div("p6-rs", 90, 790, "Responnya.. <b>kita yang nentuin</b>", "lab", f"font-size:46px;background:{YELLOW}")
      + svg(pline(FS, INK, 12, "p6-fs") + f'<g id="p6-lg">{pline(FL, INK, 12, "p6-fl")}</g>' + pline(FR, INK, 12, "p6-fr"), "p6-fk")
      + div("p6-sd", 140, 1100, "sedih", "tag", "font-size:34px")
      + div("p6-sn", 790, 1100, "seneng", "tag", f"font-size:34px;background:{GREEN}")
      + div("p6-nb", 90, 1340, "ngga bakat", "lab", "font-size:46px;background:#d9d3c7")
      + paper("p6-v2", 720, 1340, 200, 270, 2, 0, 3)
      + div("p6-lb", 300, 1660, "kesempatan bikin <b>lebih bagus</b>", "tag", "font-size:32px")
      + div("p6-ok", 570, 1420, "✓", "okc"))
type_in("#p6-h", w(6, "dibilang"))
slap("#p6-pp", w(6, "karyanya"), False)
pop("#p6-bb", w(6, "jelek"), 0.4, 2); sfx(w(6, "jelek"), "notification.mp3", 0.22)
type_in("#p6-om", w(6, "omongan"), box=True)
type_in("#p6-rs", w(6, "responnya"), box=True)
draw("p6-fs", w(6, "nentuin"), 0.4)
draw("p6-fl", w(6, "bisa", 2) - 0.1, 0.5)
type_in("#p6-sd", w(6, "sedih"), box=True, sound=False); key(w(6, "sedih"))
pop("#p6-nb", w(6, "bakat"), 0.4, 2); sfx(w(6, "bakat"), "error.mp3", 0.12)
draw("p6-fr", w(6, "atau"), 0.5)
type_in("#p6-sn", w(6, "seneng"), box=True, sound=False); key(w(6, "seneng"))
slap("#p6-v2", w(6, "kesempatan"))
type_in("#p6-lb", w(6, "lebih"), box=True)
to("#p6-lg, #p6-sd, #p6-nb", {"opacity": 0.3}, w(6, "bagus") + 0.2, 0.4)
pop("#p6-ok", w(6, "bagus") + 0.3, 0.35, 2.6); sfx(w(6, "bagus") + 0.3, "ui-action-complete.mp3", 0.26)
panel("p6", *PX["p6"], p6)

# ---------------------------------------------------------------- P7 go looking for criticism
HL = [(40, 140, 430), (40, 315, 380), (40, 445, 420)]   # x, y, width of the highlighted lines on the script
p7 = (div("p7-h", 90, 190, "Kritik bisa <b>dicari</b>", "hd", "font-size:96px;width:900px")
      + div("p7-pw", 90, 360, paper("p7-pp", 0, 0, 520, 620, 1, 1, -2)
            + "".join(f'<div id="p7-hl{k}" class="hl" style="left:{x}px;top:{y - 22}px;width:{wd}px"></div>' for k, (x, y, wd) in enumerate(HL))
            + '<div class="cap">materi stand-up</div>', "", "width:520px;height:620px")
      + svg(person(800, 520, 0.6, BLUE) + f'<path id="p7-sw" d="M900 420 q14 24 0 34 q-14 -10 0 -34 Z" fill="#8fc6e8" stroke="{INK}" stroke-width="4"/>', "p7-ps")
      + div("p7-kb", 660, 720, "karyawan baru", "tag", "font-size:30px")
      + div("p7-tg", 660, 820, "tugasnya.. <b>satu</b>", "tag", "font-size:30px")
      + div("p7-nl", 660, 920, "ngga lucu", "stamp", f"font-size:44px;color:{RED};border-color:{RED}")
      + div("p7-sk", 760, 330, "sungkan", "tag", "font-size:30px")
      + div("p7-q", 90, 1080, "Justru itu alasan lo <b>ada di sini</b>", "hq", "width:900px")
      + div("p7-pj", 90, 1320, "cuma ngumpulin <b>pujian</b>", "lab", "font-size:46px")
      + svg(pline([(100, 1560), (980, 1560)], GREY, 12, "p7-fl")
            + f'<g id="p7-lp">{pline(ellipse(820, 1560, 90, 60, 0.0, 1.0, 30), INK, 8, "p7-lo")}</g>', "p7-fls")
      + div("p7-ss", 90, 1650, "di situ-situ aja", "stamp", f"font-size:52px;color:{INK};border-color:{INK}"))
type_in("#p7-h", w(7, "kritik"))
slap("#p7-pw", w(7, "materi"))
tw("#p7-ps", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, w(7, "karyawan"), 0.4)
type_in("#p7-kb", w(7, "karyawan") + 0.1, box=True, sound=False); key(w(7, "karyawan") + 0.1)
type_in("#p7-tg", w(7, "tugasnya"), box=True)
for k in range(3):
    clip_in(f"#p7-hl{k}", w(7, "tandain") + k * 0.35, 0.3, 8); key(w(7, "tandain") + k * 0.35)
stamp("#p7-nl", w(7, "lucu"), -5); sfx(w(7, "lucu"), "error.mp3", 0.12)
fade("#p7-sw", w(7, "sungkan"), 0.2)
JS.append(f'tl.fromTo("#p7-sw", {{"y": 0}}, {{"y": 30, "duration": 0.6, "ease": "power1.in"}}, {w(7, "sungkan") + 0.2});')
type_in("#p7-sk", w(7, "sungkan"), box=True, sound=False); key(w(7, "sungkan"))
type_in("#p7-q", w(7, "justru"), box=True)
pop("#p7-pj", w(7, "pujian"), 0.4, 2); key(w(7, "pujian"))
draw("p7-fl", w(7, "pujian") + 0.2, 0.7, "none")
draw("p7-lo", w(7, "situ-situ") - 0.2, 0.5)
JS.append(f'tl.to("#p7-lp", {{"rotation": 360, "svgOrigin": "820 1560", "duration": 1.2, "ease": "none"}}, {w(7, "situ-situ") + 0.3});')
stamp("#p7-ss", w(7, "situ-situ"), -3); key(w(7, "situ-situ"))
panel("p7", *PX["p7"], p7, SRC)

# ---------------------------------------------------------------- P8 four practices
RY = [400, 760, 1120, 1480]
p8 = (div("p8-h", 90, 190, "Mulai dari <b>empat hal</b>", "hd", "font-size:88px;width:900px")
      + num("p8-n0", 1, 90, RY[0], w(8, "satu"))
      + div("p8-t0", 240, RY[0] + 8, "Rilis <b>versi satu</b>", "hd", "font-size:64px;width:560px")
      + div("p8-x0", 240, RY[0] + 110, "keluarin <b>bentuk kecil</b>", "tag", "font-size:32px")
      + paper("p8-pp", 800, RY[0] - 20, 170, 220, 1, 2, 4)
      + div("p8-rl", 770, RY[0] + 60, "RILIS", "stamp", f"font-size:44px;color:{GREEN};border-color:{GREEN}")
      + num("p8-n1", 2, 90, RY[1], w(8, "dua"))
      + div("p8-t1", 240, RY[1] + 8, "Tanya <b>hal terburuk</b>", "hd", "font-size:64px;width:560px")
      + svg(monster("p8-mo", 880, RY[1] + 70, 70), "p8-ms")
      + num("p8-n2", 3, 90, RY[2], w(8, "tiga"))
      + div("p8-t2", 240, RY[2] + 8, "Cari yang berani<br/>bilang <b>jelek</b>", "hd", "font-size:60px;width:560px")
      + div("p8-x2", 240, RY[2] + 160, "terus <b>dengerin</b>", "tag", "font-size:32px")
      + sticker("p8-hl", "highlighter.png", 790, RY[2] - 10, 190, -12)
      + num("p8-n3", 4, 90, RY[3], w(8, "empat", 2))
      + div("p8-t3", 240, RY[3] + 8, "Nabung ide<br/><b>tiap hari</b>", "hd", "font-size:60px;width:520px")
      + "".join(div(f"p8-nt{k}", 800 + k * 40, RY[3] - 60, "", "note") for k in range(3))
      + sticker("p8-pg", "piggy_cutout.png", 770, RY[3] + 20, 220, 0)
      + div("p8-x3", 240, RY[3] + 160, "tabungan ide.. <b>numpuk</b>", "tag", "font-size:32px"))
type_in("#p8-h", w(8, "buat"))
for k, word in enumerate(("rilis", "tanya", "cari", "nabung")):
    type_in(f"#p8-t{k}", w(8, word))
slap("#p8-pp", w(8, "menu"))
type_in("#p8-x0", w(8, "keluarin"), box=True, sound=False); key(w(8, "keluarin"))
stamp("#p8-rl", w(8, "kecil"), -10); key(w(8, "kecil"))
fade("#p8-ms", w(8, "terburuknya") - 0.1, 0.25)
tw("#p8-mo", {"scale": 1.4, "svgOrigin": f"880 {RY[1] + 70}"}, {"scale": 0.75}, w(8, "terburuknya") - 0.1, 0.8, "power2.inOut")
slap("#p8-hl", w(8, "berani"))
type_in("#p8-x2", w(8, "dengerin"), box=True, sound=False); key(w(8, "dengerin"))
slap("#p8-pg", w(8, "nabung"))
for k in range(3):
    t = w(8, "nulis") + k * 0.45
    tw(f"#p8-nt{k}", {"opacity": 0, "y": -90}, {"opacity": 1, "y": 40}, t, 0.45, "power2.in")
    to(f"#p8-nt{k}", {"opacity": 0}, t + 0.4, 0.15, "none")
    key(t + 0.35)
type_in("#p8-x3", w(8, "tabungan"), box=True)
sfx(w(8, "numpuk"), "cha-ching-cut.mp3", 0.18)
panel("p8", *PX["p8"], p8)

# ---------------------------------------------------------------- P9 closing: the staircase of drafts
SX = [(90 + k * 230, 860 - k * 100) for k in range(4)]
HOP = [(x + 85, y - 20) for x, y in SX]
p9 = (div("p9-ms", 90, 200, "Menurut saya..", "tag", "font-size:38px")
      + div("p9-h", 90, 290, "Karya bagus itu <b>bukan yang langsung jadi</b>", "hd", "font-size:72px;width:900px")
      + div("p9-br", 90, 480, "berani <b>jelek duluan</b>", "lab", f"font-size:46px;background:{YELLOW}")
      + "".join(paper(f"p9-v{k}", x, y, 170, 220, k + 1, max(0, 2 - k), (-4, 2, -2, 3)[k]) for k, (x, y) in enumerate(SX))
      + svg(f'<g id="p9-man">{person(0, 0, 0.32, ORANGE)}</g>', "p9-mans")
      + div("p9-q", 140, 1140, "Versi satu apa yang udah lama <b>kamu tunda</b>?", "qcard", "font-size:62px")
      + div("p9-ph", 110, 1460, '<img src="assets/images/vatih-foto.jpg" alt="" />', "photo")
      + div("p9-end", 530, 1560, "Semoga<br/>bermanfaat.", "hd", "font-size:70px;width:460px"))
type_in("#p9-ms", w(9, "menurut"), box=True, sound=False)
type_in("#p9-h", w(9, "karya"))
type_in("#p9-br", w(9, "berani"), box=True)
slap("#p9-v0", w(9, "jelek"))
for k in range(1, 4):
    slap(f"#p9-v{k}", w(9, "diperbaiki") + (k - 1) * 0.35, False); key(w(9, "diperbaiki") + (k - 1) * 0.35)
mx, my = HOP[0]
tw("#p9-man", {"x": mx, "y": my - 80, "opacity": 0}, {"x": mx, "y": my - 80, "opacity": 1}, w(9, "jelek") + 0.2, 0.2)
for k in range(1, 4):
    t = w(9, "diperbaiki") + (k - 1) * 0.35 + 0.2
    to("#p9-man", {"x": HOP[k][0], "y": HOP[k][1] - 80}, t, 0.3, "power1.out")
sfx(w(9, "berkali-kali") + 0.4, "ui-action-complete.mp3", 0.24)
type_in("#p9-q", w(9, "versi"), box=True)
pop("#p9-ph", w(9, "tunda") + 0.1, 0.45, 1.8)
type_in("#p9-end", w(9, "semoga"))
panel("p9", *PX["p9"], p9)

# ================================================================== HUD
HUD.append('<div id="hud-tag" class="rubrik">GROWTH MINDSET</div>')
pop("#hud-tag", 0.05, 0.4, 2)
to("#hud-tag", {"opacity": 0}, 2.2, 0.4, "power1.in")

# ================================================================== camera path
cam_start(fit("p1"))
go("p2", 2)
go("p3", 3)
go("p4", 4, 1.8, -0.6, 0.65)
go("p5", 5)
go("p6", 6)
go("p7", 7, 1.8, -0.6, 0.65)
go("p8", 8)
go("p9", 9)

# ================================================================== write
write(f"""
.src {{ right: 50px; bottom: 30px; z-index: 50; padding: 2px 12px; border-radius: 10px; background: rgba(253,249,218,.92); font: 600 24px "Open Sans"; color: rgba(43,33,24,.6); }}
.src b {{ font-weight: 800; color: rgba(43,33,24,.75); }}
.stk img {{ display: block; width: 100%; filter: drop-shadow(10px 12px 0 rgba(43,33,24,.18)); }}
.num {{ width: 120px; height: 120px; border-radius: 30px; background: {RUST}; color: #fff; border: 7px solid {INK}; font: 900 80px/104px "Rubik"; text-align: center;
  box-shadow: 8px 8px 0 rgba(43,33,24,.18); }}
.lab s, .tag s {{ text-decoration-thickness: 5px; }}
.paper {{ position: absolute; background: #fff; border: 7px solid {INK}; border-radius: 12px; box-shadow: 12px 12px 0 rgba(43,33,24,.16); }}
.paper .ver {{ position: absolute; right: -18px; top: -22px; padding: 2px 16px; border: 6px solid {INK}; border-radius: 14px; font: 900 40px/1.1 "Rubik"; color: {INK}; }}
.cur {{ width: 10px; height: 54px; background: {INK}; opacity: 0; }}
.bub2 {{ padding: 18px 26px; border: 6px solid {INK}; border-radius: 26px 26px 26px 6px; background: #fff; font: 800 42px "Rubik"; white-space: nowrap; }}
.bub2 b {{ color: {RUST}; }}
.qcard {{ width: 800px; padding: 40px 50px; border: 8px solid {INK}; border-radius: 34px; background: {YELLOW}; font: 900 72px/1.05 "Rubik"; rotate: -1.5deg; }}
.qcard b {{ color: {RED}; }}
.fact {{ white-space: normal; }}
.fact div {{ font: 900 54px/1.1 "Rubik"; }}
.fact span {{ font: 600 32px/1.3 "Open Sans", sans-serif; color: rgba(43,33,24,.7); }}
.search {{ width: 590px; height: 96px; padding: 0 28px 0 84px; border: 6px solid {INK}; border-radius: 48px; background: #fff; font: 700 38px/84px "Open Sans"; white-space: nowrap; }}
.search .mag {{ position: absolute; left: 26px; top: 0; font: 900 52px/84px "Rubik"; color: {BLUE}; }}
.hl {{ position: absolute; height: 44px; background: rgba(255,200,61,.75); border-radius: 8px; mix-blend-mode: multiply; }}
.cap {{ position: absolute; left: 30px; bottom: 22px; font: 800 32px "Rubik"; color: rgba(43,33,24,.6); }}
.note {{ width: 90px; height: 70px; background: #fff3a8; border: 5px solid {INK}; border-radius: 6px; opacity: 0; }}
.photo {{ width: 380px; height: 380px; border-radius: 50%; overflow: hidden; border: 10px solid {INK}; box-shadow: 12px 12px 0 rgba(43,33,24,.16); }}
.photo img {{ width: 100%; height: 100%; object-fit: cover; }}
.okc {{ width: 120px; height: 120px; border-radius: 50%; background: {GREEN}; color: #fff; border: 8px solid {INK}; font: 900 80px/104px "Rubik"; text-align: center;
  box-shadow: 8px 8px 0 rgba(43,33,24,.2); }}
""")

"""Episode 06 "Perjalanan Uang Rp100.000": every scene, keyed to the spoken words in tools/timing.json.

  python tools/assemble.py   (VO 1.2x + timing)
  python tools/build.py      (index.html + compositions/s1..s12.html)

The banknote is a generic red drawing (no portrait, emblem or real-note design).
"""
from art import (BLUE, GREEN, GROUND, INK, ORANGE, PAPER, RED, RUST, WATER, YELLOW, check, eye, factory, office, person, pin, stamp,
                 truck)
from art6 import atm, bank_bi, bolt, bundle, cotton, doc, lens, note, plane, press, ship, shredder, sorter
from hf import ANIM, TOTAL, Scene, T, key, line, sfx, svg, tx, typing, write_root  # noqa: F401

END = TOTAL
GROUND_SVG = f'<rect x="-100" y="1500" width="1300" height="500" fill="{GROUND}"/><rect x="-100" y="1494" width="1300" height="12" fill="{INK}"/>'


def w(n, word, occ=1):
    """Start of the occ-th word in line n equal to `word` once punctuation is stripped (case-insensitive)."""
    k = 0
    for x in T["lines"][n - 1]["words"]:
        if x["w"].lower().strip(",.?!:") == word.lower():
            k += 1
            if k == occ:
                return x["start"]
    raise KeyError(f"{word!r} #{occ} not in line {n}")


def before(n, pad=0.2):
    return round(line(n)["start"] - pad, 2)


def cut(n, word, occ=1):
    return round(w(n, word, occ) - 0.15, 2)


def chip_title(sid, n, text, top=200):
    return (f'<div id="{sid}" style="position:absolute;left:90px;top:{top}px;width:900px;display:flex;align-items:center;gap:22px">'
            f'<div id="{sid}-n" class="chip" style="flex:none">{n}</div><div id="{sid}-t" class="lab" style="font-size:54px;max-width:740px">{text}</div></div>')


def lab(id_, left, top, html, size=50, bg=PAPER, extra=""):
    return f'<div id="{id_}" class="lab" style="position:absolute;left:{left}px;top:{top}px;font-size:{size}px;background:{bg};{extra}">{html}</div>'


def tag(id_, left, top, text, size=36, bg=INK, extra=""):
    return f'<div id="{id_}" class="tag" style="left:{left}px;top:{top}px;font-size:{size}px;background:{bg};{extra}">{text}</div>'


def arrow(aid, x1, y1, x2, y2, color=INK, dash=True):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    hx1, hy1 = x2 - 34 * math.cos(a - 0.5), y2 - 34 * math.sin(a - 0.5)
    hx2, hy2 = x2 - 34 * math.cos(a + 0.5), y2 - 34 * math.sin(a + 0.5)
    da = ' stroke-dasharray="22 14"' if dash else ""
    return (f'<g id="{aid}"><path d="M{x1} {y1} L{x2} {y2}" stroke="{color}" stroke-width="10" stroke-linecap="round"{da}/>'
            f'<path d="M{hx1:.0f} {hy1:.0f} L{x2} {y2} L{hx2:.0f} {hy2:.0f}" fill="none" stroke="{color}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g>')


def fade(s, sel, g, dur=0.35):
    s.tw(sel, {"opacity": 0}, {"opacity": 1}, g, dur)


ISLANDS = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8bb174" stroke="{INK}" stroke-width="6" transform="rotate({r} {x} {y})"/>'
                  for x, y, rx, ry, r in ((200, 900, 150, 70, -20), (430, 1020, 170, 55, 8), (640, 860, 120, 90, 0), (850, 1000, 110, 60, 15),
                                          (620, 1180, 230, 40, 0), (930, 1200, 90, 40, -10)))

B = [0.0] + [before(n) for n in range(2, 13)] + [END]
S = []

# ================================================================ S1 hook
s = Scene("s1", B[0], B[1])
s1 = (note("s1-n", 540, 900, 2.0, rot=-6)
      + f'<path id="s1-path" d="M170 1360 C 360 1240, 720 1480, 910 1360" fill="none" stroke="{INK}" stroke-width="10" stroke-dasharray="24 18" stroke-linecap="round"/>'
      + f'<g transform="translate(170,1360)"><g id="s1-a"><circle r="44" fill="{GREEN}" stroke="{INK}" stroke-width="6"/></g></g>'
      + f'<g transform="translate(910,1360)"><g id="s1-b"><circle r="44" fill="{RED}" stroke="{INK}" stroke-width="6"/></g></g>')
s.shot("hook", B[0], B[1], f"""{svg(s1)}
{tx("s1-t", "Perjalanan<br />uang <b>Rp100.000</b>", 200, 96)}
{tag("s1-l1", 90, 1440, "lahir", 40, GREEN)}
{tag("s1-l2", 670, 1440, "dimusnahkan", 40, RED)}""", "sh grid")
s.pop("#s1-n", w(1, "uang"), 0.5, 2); sfx(w(1, "uang"), "pop.mp3", 0.3)
s.rise("#s1-t", w(1, "jalan")); typing(w(1, "jalan"))
s.tw("#s1-path", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1}, w(1, "perjalanannya"), 0.6, "power2.out")
s.pop("#s1-a", w(1, "lahir"), 0.35); s.rise("#s1-l1", w(1, "lahir")); key(w(1, "lahir"))
s.pop("#s1-b", w(1, "dimusnahkan"), 0.35); s.rise("#s1-l2", w(1, "dimusnahkan")); key(w(1, "dimusnahkan"))
s.write(); S.append(s)

# ================================================================ S2 regulation
s = Scene("s2", B[1], B[2])
h2b = cut(2, "makanya")
s.shot("who", B[1], h2b, f"""{svg(GROUND_SVG + bank_bi("s2-bi", 330, 1500, 1.15) + doc("s2-uu", 830, 1300, 0.95))}
{tx("s2-t", "Yang berhak cuma <b>satu</b>..", 200, 76)}
<div style="position:absolute;left:90px;top:430px;width:900px;display:flex;flex-direction:column;align-items:center;gap:26px">
<div id="s2-v0" class="tag" style="position:relative;font-size:44px">mengeluarkan</div>
<div id="s2-v1" class="tag" style="position:relative;font-size:44px">mengedarkan</div>
<div id="s2-v2" class="tag" style="position:relative;font-size:44px;background:{RUST}">memusnahkan</div></div>
<div style="position:absolute;left:90px;top:790px;width:900px;text-align:center">{lab("s2-b", 0, 0, "Bank <b>Indonesia</b>", 68, YELLOW, "position:relative")}</div>""", "sh grid")
s.rise("#s2-t", w(2, "berhak")); typing(w(2, "berhak"))
for k, kw in enumerate(("mengeluarkan", "mengedarkan", "memusnahkan")):
    s.pop(f"#s2-v{k}", w(2, kw), 0.35); key(w(2, kw))
s.pop("#s2-bi", w(2, "bank"), 0.45, 2); s.pop("#s2-b", w(2, "bank") + 0.1, 0.4, 2); sfx(w(2, "bank"), "pop.mp3", 0.3)
s.drop("#s2-uu", w(2, "undang-undang")); key(w(2, "undang-undang"))

sig = (note("s2-n", 540, 1000, 2.2)
       + f'<path id="s2-s1" d="M200 1260 c40 -60 70 40 110 -10 s50 -40 80 10" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
       + f'<path id="s2-s2" d="M680 1260 c30 -50 60 30 100 -20 s60 -30 90 20" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
s.shot("sign", h2b, B[2], f"""{svg(sig)}
{tx("s2-t2", "Makanya ada<br /><b>tanda tangan</b>", 200, 84)}
{tag("s2-g", 130, 1310, "Gubernur BI", 38)}
{tag("s2-m", 600, 1310, "Menteri Keuangan", 38)}""", "sh grid")
s.rise("#s2-t2", w(2, "makanya")); typing(w(2, "makanya"))
s.pop("#s2-n", w(2, "kertas"), 0.45, 2)
s.tw("#s2-s1", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1}, w(2, "gubernur"), 0.4)
s.rise("#s2-g", w(2, "gubernur")); key(w(2, "gubernur"))
s.tw("#s2-s2", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1}, w(2, "menteri"), 0.4)
s.rise("#s2-m", w(2, "menteri")); key(w(2, "menteri"))
s.write(); S.append(s)

# ================================================================ S3 planning
s = Scene("s3", B[2], B[3])
s.css = f""".out {{ position: absolute; width: 430px; height: 330px; border-radius: 36px; border: 6px solid {INK}; background: {PAPER}; box-shadow: 14px 14px 0 rgba(43,33,24,.14); text-align: center; }}
.out .h {{ margin-top: 34px; font: 900 52px Rubik; color: {INK}; }}
.out .a {{ margin-top: 18px; font: 900 110px/1 Rubik; }}
.out .d {{ margin-top: 14px; font: 700 36px "Open Sans"; color: {INK}; }}"""
s.shot("plan", B[2], B[3], f"""{tx("s3-t", "Berapa banyak<br /><b>yang dicetak?</b>", 200, 84)}
{lab("s3-no", 270, 470, "<s>asal cetak</s>", 52)}
{tag("s3-f0", 90, 680, "pertumbuhan ekonomi", 34)}
{tag("s3-f1", 560, 680, "inflasi", 34)}
{tag("s3-f2", 730, 680, "uang lusuh", 34)}
<div id="s3-o1" class="out" style="left:90px;top:900px"><div class="h">Kebanyakan</div><div class="a" style="color:{RED}">↑</div><div class="d">harga naik</div></div>
<div id="s3-o2" class="out" style="left:560px;top:900px"><div class="h">Kekurangan</div><div class="a" style="color:{BLUE}">■</div><div class="d">transaksi macet</div></div>
{lab("s3-bi", 260, 1360, "BI <b>hitung dulu</b>", 60, YELLOW)}""", "sh grid")
s.rise("#s3-t", w(3, "berapa")); typing(w(3, "berapa"))
s.pop("#s3-no", w(3, "ngga"), 0.35); key(w(3, "ngga"))
s.pop("#s3-bi", w(3, "bi"), 0.4, 2); key(w(3, "bi"))
for k, kw in enumerate(("pertumbuhan", "inflasi", "lusuh")):
    s.rise(f"#s3-f{k}", w(3, kw)); key(w(3, kw))
s.tw("#s3-o1", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0}, w(3, "kebanyakan"), 0.35); key(w(3, "kebanyakan"))
s.tw("#s3-o2", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0}, w(3, "kekurangan"), 0.35); key(w(3, "kekurangan"))
sfx(w(3, "naik"), "error.mp3", 0.18)
s.write(); S.append(s)

# ================================================================ S4 printer and material
s = Scene("s4", B[3], B[4])
h4b = cut(4, "bahannya")
s.shot("peruri", B[3], h4b, f"""{svg(GROUND_SVG + factory("s4-fa", 540, 1500, 2.0))}
{tx("s4-t", "Dicetak di <b>dalam negeri</b>", 200, 80)}
{tag("s4-b", 380, 440, "BUMN yang ditunjuk", 40)}
{lab("s4-p", 330, 560, "<b>PERURI</b>", 96, YELLOW)}""", "sh grid")
s.rise("#s4-t", w(4, "wajib")); typing(w(4, "wajib"))
s.pop("#s4-fa", w(4, "negeri"), 0.45, 2); sfx(w(4, "negeri"), "pop.mp3", 0.3)
s.rise("#s4-b", w(4, "bumn")); key(w(4, "bumn"))
s.pop("#s4-p", w(4, "peruri"), 0.45, 2); key(w(4, "peruri"), 0.45)

mat = cotton("s4-co", 300, 980, 1.8) + note("s4-n", 760, 1000, 1.25) + arrow("s4-ar", 440, 1000, 580, 1000)
s.shot("cotton", h4b, B[4], f"""{svg(mat)}
{tx("s4-t2", "Bukan kertas biasa", 200, 80)}
{lab("s4-k", 280, 420, "serat <b>kapas</b>", 80)}
{tag("s4-s1", 170, 1380, "lebih kuat", 44)}
{tag("s4-s2", 580, 1380, "beda diraba", 44, RUST)}""", "sh grid")
s.rise("#s4-t2", w(4, "bahannya")); typing(w(4, "bahannya"))
s.pop("#s4-co", w(4, "serat"), 0.45, 2); s.pop("#s4-k", w(4, "kapas"), 0.4, 2); key(w(4, "kapas"))
s.tw("#s4-ar", {"opacity": 0}, {"opacity": 1}, w(4, "kapas") + 0.3, 0.3); s.pop("#s4-n", w(4, "kapas") + 0.4, 0.4)
s.rise("#s4-s1", w(4, "kuat")); key(w(4, "kuat"))
s.rise("#s4-s2", w(4, "diraba")); key(w(4, "diraba"))
s.write(); S.append(s)

# ================================================================ S5 printing process (two shots)
s = Scene("s5", B[4], B[5])
h5b = cut(5, "ditambah")
steps = [("Offset <b>dua sisi</b> sekaligus", "dicetak"), ("Intaglio, <b>tinta timbul</b>", "intaglio"), ("Nomor seri <b>unik</b>", "nomor")]
rows = "".join(f'<div id="s5-r{k}" style="position:absolute;left:90px;top:{1120 + k * 140}px;display:flex;align-items:center;gap:22px">'
               f'<div class="chip" style="flex:none;width:96px;height:96px;font-size:62px;line-height:84px">{k + 1}</div>'
               f'<div class="lab" style="font-size:50px">{t}</div></div>' for k, (t, _) in enumerate(steps))
s.shot("press", B[4], h5b, f"""{svg(press("s5-pr", 540, 1000, 1.4) + note("s5-sheet", 540, 1000, 0.9))}
{tx("s5-t", "Prosesnya <b>berlapis</b>", 200, 84)}
{tag("s5-tr", 300, 440, "saling isi kalo diterawang", 36, RUST)}
{rows}""", "sh grid")
s.rise("#s5-t", w(5, "prosesnya")); typing(w(5, "prosesnya"))
s.pop("#s5-pr", w(5, "berlapis"), 0.45, 2); sfx(w(5, "berlapis"), "pop.mp3", 0.3)
for k in range(3):
    s.tw(f"#s5-pr-r{k}", {"rotation": 0, "transformOrigin": "50% 50%"}, {"rotation": 720}, w(5, "gambar"), (h5b - w(5, "gambar") - 0.2) / ANIM, "none")
s.tw("#s5-sheet", {"opacity": 0, "x": -400}, {"opacity": 1, "x": 0}, w(5, "dicetak"), 0.6, "power2.out")
for k, (_, kw) in enumerate(steps):
    s.tw(f"#s5-r{k}", {"opacity": 0, "x": -80}, {"opacity": 1, "x": 0}, w(5, kw), 0.35); key(w(5, kw))
s.rise("#s5-tr", w(5, "saling")); key(w(5, "saling"))

sec = (note("s5-big", 540, 1000, 2.4)
       + f'<g id="s5-wm"><circle cx="340" cy="1000" r="70" fill="#fff" opacity=".7" stroke="{INK}" stroke-width="5" stroke-dasharray="10 8"/></g>'
       + f'<g id="s5-th"><rect x="610" y="820" width="14" height="360" fill="{INK}" opacity=".7"/></g>'
       + f'<g id="s5-ink"><circle cx="820" cy="1100" r="34" fill="{GREEN}" stroke="{INK}" stroke-width="5"/></g>'
       + f'<g id="s5-bl">' + "".join(f'<circle cx="{230 + k * 34}" cy="1130" r="12" fill="{INK}"/>' for k in range(3)) + '</g>'
       + stamp("s5-st", 540, 1560, "SUSAH DIPALSUKAN", RED, 760, -5, 64))
s.shot("security", h5b, B[5], f"""{svg(sec)}
{tx("s5-t2", "Fitur <b>pengaman</b>", 200, 84)}
{tag("s5-c0", 150, 640, "tanda air", 38)}
{tag("s5-c1", 520, 640, "benang pengaman", 38)}
{tag("s5-c2", 560, 1260, "tinta berubah warna", 34, GREEN)}
{tag("s5-c3", 150, 1260, "kode tunanetra", 36)}""", "sh grid")
s.rise("#s5-t2", w(5, "ditambah")); typing(w(5, "ditambah"))
s.pop("#s5-big", w(5, "ditambah"), 0.4)
for k, (sel, kw) in enumerate((("#s5-wm", "tanda"), ("#s5-th", "benang"), ("#s5-ink", "tinta"), ("#s5-bl", "kode"))):
    s.pop(sel, w(5, kw), 0.4); s.rise(f"#s5-c{k}", w(5, kw)); key(w(5, kw))
s.tw("#s5-ink circle", {"fill": GREEN}, {"fill": BLUE}, w(5, "berubah"), 0.5, "sine.inOut")
s.tw("#s5-st", {"opacity": 0, "scale": 2, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, w(5, "susah"), 0.3, "power4.in"); key(w(5, "susah"), 0.5)
s.write(); S.append(s)

# ================================================================ S6 inspect, cut, pack, ship
s = Scene("s6", B[5], B[6])
insp = (note("s6-bad", 300, 820, 1.0, worn=True) + note("s6-good", 780, 820, 1.0) + lens("s6-lens", 540, 820, 1.2)
        + f'<g id="s6-x"><path d="M230 750 L370 890 M370 750 L230 890" stroke="{RED}" stroke-width="18" stroke-linecap="round"/></g>'
        + check("s6-ok", 780, 820, 60) + bundle("s6-bd", 300, 1290, 1.1) + truck("s6-tr", 560, 1500, 0.8)
        + bank_bi("s6-bi", 900, 1500, 0.55, "BI") + GROUND_SVG)
s.shot("check", B[5], B[6], f"""{svg(insp)}
{tx("s6-t", "Diperiksa, <b>dikemas</b>", 200, 84)}
{tag("s6-l1", 200, 950, "cacat → musnah", 36, RED)}
{tag("s6-l2", 650, 950, "sempurna", 36, GREEN)}
{tag("s6-l3", 160, 1100, "dipotong per lembar", 36)}""", "sh grid")
s.rise("#s6-t", w(6, "diperiksa")); typing(w(6, "diperiksa"))
s.pop("#s6-bad", w(6, "lembarannya"), 0.35); s.pop("#s6-good", w(6, "lembarannya") + 0.1, 0.35)
s.tw("#s6-lens", {"opacity": 0, "x": -200}, {"opacity": 1, "x": 0}, w(6, "diperiksa"), 0.5)
s.pop("#s6-x", w(6, "cacat"), 0.35); s.rise("#s6-l1", w(6, "cacat")); sfx(w(6, "cacat"), "error.mp3", 0.2)
s.tw("#s6-bad", {"opacity": 1}, {"opacity": 0.25}, w(6, "dimusnahkan"), 0.3, later=True)
s.pop("#s6-ok", w(6, "sempurna"), 0.35); s.rise("#s6-l2", w(6, "sempurna")); sfx(w(6, "sempurna"), "ui-action-complete.mp3", 0.28)
s.rise("#s6-l3", w(6, "dipotong")); key(w(6, "dipotong"))
s.pop("#s6-bd", w(6, "dikemas"), 0.4, 2); key(w(6, "dikemas"))
s.pop("#s6-bi", w(6, "dikirim"), 0.4)
s.tw("#s6-tr", {"opacity": 0, "x": -300}, {"opacity": 1, "x": 0}, w(6, "dikirim"), 0.6, "power2.out"); sfx(w(6, "dikirim"), "whoosh.mp3", 0.22)
s.write(); S.append(s)

# ================================================================ S7 distribution
s = Scene("s7", B[6], B[7])
h7b = cut(7, "lalu")
sea = f'<rect x="0" y="560" width="1080" height="900" fill="{WATER}" opacity="0.55"/>' + ISLANDS
pins = "".join(pin(f"s7-p{k}", x, y) for k, (x, y) in enumerate(((160, 880), (420, 1000), (640, 840), (860, 980), (520, 1170), (930, 1190), (80, 930), (1000, 1150))))
mode = truck("s7-v0", 220, 1640, 0.55) + ship("s7-v1", 540, 1610, 0.6) + plane("s7-v2", 860, 1580, 0.55)
s.shot("map", B[6], h7b, f"""{svg(sea + pins + mode)}
{tx("s7-t", "Disebar ke <b>seluruh Indonesia</b>", 200, 76)}
{lab("s7-e", 150, 400, "ekspedisi kas + <b>TNI AL</b>", 50, YELLOW)}""", "sh grid")
s.rise("#s7-t", w(7, "disebar")); typing(w(7, "disebar"))
for k in range(6):
    s.drop(f"#s7-p{k}", w(7, "seluruh") + k * 0.12)
sfx(w(7, "seluruh"), "pop.mp3", 0.25)
for k, kw in enumerate(("truk", "kapal", "pesawat")):
    s.pop(f"#s7-v{k}", w(7, kw), 0.4, 2); key(w(7, kw))
s.drop("#s7-p6", w(7, "terluar")); s.drop("#s7-p7", w(7, "terluar") + 0.15); sfx(w(7, "terluar"), "pop.mp3", 0.25)
s.rise("#s7-e", w(7, "ekspedisi")); key(w(7, "ekspedisi"))

bk = (GROUND_SVG + office("s7-bk", 270, 1500, 1.1, PAPER, "BANK") + atm("s7-atm", 760, 1500, 0.95)
      + arrow("s7-a1", 420, 1250, 600, 1250))
s.shot("bank", h7b, B[7], f"""{svg(bk)}
{tx("s7-t2", "Bank ambil uangnya", 200, 80)}
{tag("s7-tl", 640, 1540, "ATM &amp; teller", 40)}""", "sh grid")
s.rise("#s7-t2", w(7, "bank-bank")); typing(w(7, "bank-bank"))
s.pop("#s7-bk", w(7, "bank-bank"), 0.45, 2)
s.tw("#s7-a1", {"opacity": 0}, {"opacity": 1}, w(7, "uangnya"), 0.3)
s.pop("#s7-atm", w(7, "atm"), 0.45, 2); key(w(7, "atm"))
s.rise("#s7-tl", w(7, "teller")); key(w(7, "teller"))
s.write(); S.append(s)

# ================================================================ S8 circulation loop
s = Scene("s8", B[7], B[8])
CX, CY, R = 540, 1050, 340
import math
nodes = [("ATM", "atm"), ("Kamu", "kamu"), ("Warung", "warung"), ("Distributor", "distributor"), ("Produsen", "produsen"), ("Karyawan", "karyawan")]
pos = [(round(CX + R * math.sin(2 * math.pi * k / 6)), round(CY - R * math.cos(2 * math.pi * k / 6))) for k in range(6)]
occ = {"atm": 1, "kamu": 1, "warung": 1, "distributor": 1, "produsen": 1, "karyawan": 1}
ring = f'<circle id="s8-ring" cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{INK}" stroke-width="8" stroke-dasharray="20 16" opacity=".5"/>'
dots = "".join(f'<g transform="translate({x},{y})"><g id="s8-d{k}"><circle r="74" fill="{[BLUE, ORANGE, YELLOW, PAPER, GREEN, RUST][k]}" stroke="{INK}" stroke-width="6"/></g></g>'
               for k, (x, y) in enumerate(pos))
labels = "".join(f'<div id="s8-l{k}" style="position:absolute;left:{x - 150}px;top:{y - 26}px;width:300px;text-align:center;font:900 40px Rubik;color:{INK};'
                 f'-webkit-text-stroke:8px {PAPER};paint-order:stroke fill">{t}</div>' for k, ((t, _), (x, y)) in enumerate(zip(nodes, pos)))
s.shot("loop", B[7], B[8], f"""{svg(ring + dots)}
<div id="s8-rot" style="position:absolute;left:{CX - 1}px;top:{CY - 1}px;width:2px;height:2px">
<div id="s8-n" style="position:absolute;left:-99px;top:-188px;width:198px;height:106px">{svg(note("s8-nn", 0, 0, 1.0), "-160 -85 320 170", cls="", extra='style="width:198px;height:106px;display:block"')}</div></div>
{tx("s8-t", "Baru deh sampai <b>ke kamu</b>", 200, 76)}
{labels}
<div style="position:absolute;left:90px;top:1530px;width:900px;text-align:center">{lab("s8-m", 0, 0, "satu lembar, <b>muter berkali-kali</b>", 48, YELLOW, "position:relative")}</div>""", "sh grid")
s.rise("#s8-t", w(8, "baru")); typing(w(8, "baru"))
s.tw("#s8-ring", {"opacity": 0}, {"opacity": 0.5}, w(8, "baru"), 0.4)
words8 = [w(8, "atm"), w(8, "kamu", 2), w(8, "warung"), w(8, "distributor"), w(8, "produsen"), w(8, "karyawan")]
for k, t0 in enumerate(words8):
    t1 = t0 - (0.55 if k else 0.1)
    s.pop(f"#s8-d{k}", t1, 0.35, 2); s.rise(f"#s8-l{k}", t1 + 0.05); key(t1, 0.3)
s.pop("#s8-n", w(8, "dapet"), 0.4, 2); sfx(w(8, "dapet"), "cha-ching-cut.mp3", 0.22)
# the note orbits INSIDE the ring (radius 135, never over a node) and stays upright by counter-rotating;
# each hop is one sixth of a turn, landing as the node is named, and the node it reaches gives a small pulse
# HTML wrappers (not SVG groups) so rotation has a fixed centre and never drifts when Studio scrubs back and forth


def hop(a0, a1, t0, dur):
    s.tw("#s8-rot", {"rotation": a0}, {"rotation": a1}, t0, dur, "power2.inOut", later=True)
    s.tw("#s8-n", {"rotation": -a0}, {"rotation": -a1}, t0, dur, "power2.inOut", later=True)


HOP = 0.5   # seconds on screen for one sixth of a turn; it lands exactly as the node is named
for k in range(1, 6):
    hop(60 * (k - 1), 60 * k, words8[k] - HOP, HOP / ANIM)
    s.tw(f"#s8-d{k}", {"scale": 1}, {"scale": 1.15}, words8[k], 0.2, "power2.out", later=True)
    s.tw(f"#s8-d{k}", {"scale": 1.15}, {"scale": 1}, words8[k] + 0.25, 0.25, "power2.in", later=True)
hop(300, 420, w(8, "belanja", 3) - 0.3, 0.7 / ANIM)                # karyawan spends again: back to "Kamu"
hop(420, 780, w(8, "satu"), (w(8, "berkali-kali") + 0.6 - w(8, "satu")) / ANIM)   # one full lap on "muter berkali-kali"
s.tw("#s8-ring", {"rotation": 0, "transformOrigin": "50% 50%"}, {"rotation": 180}, w(8, "satu"), 1.6, "power1.inOut", later=True)
s.rise("#s8-m", w(8, "muter")); sfx(w(8, "muter"), "whoosh.mp3", 0.22)
s.write(); S.append(s)

# ================================================================ S9 back to BI and sorting
s = Scene("s9", B[8], B[9])
h9b = cut(9, "di")
back = (GROUND_SVG + office("s9-bank", 250, 1500, 1.0, PAPER, "BANK") + bank_bi("s9-bi", 790, 1500, 0.85, "BI")
        + arrow("s9-ar", 400, 1200, 600, 1200, GREEN))
s.shot("back", B[8], h9b, f"""{svg(back)}
{tx("s9-t", "Balik lagi ke <b>BI</b>", 200, 84)}
{tag("s9-k", 520, 1080, "kelebihan uang tunai", 36, GREEN)}
{svg(note("s9-n", 250, 1050, 0.6), extra='style="z-index:20" data-layout-allow-occlusion')}""", "sh grid")
s.rise("#s9-t", w(9, "sampai")); typing(w(9, "sampai"))
s.pop("#s9-bank", w(9, "bank"), 0.45, 2); s.drop("#s9-n", w(9, "disetor")); key(w(9, "disetor"))
s.rise("#s9-k", w(9, "kelebihan")); key(w(9, "kelebihan"))
s.pop("#s9-bi", w(9, "disetor", 2), 0.45, 2); s.tw("#s9-ar", {"opacity": 0}, {"opacity": 1}, w(9, "balik"), 0.3)
s.tw("#s9-n", {"x": 0, "y": 0}, {"x": 900, "y": 575}, w(9, "balik"), 0.7, "power2.inOut", later=True); sfx(w(9, "balik"), "whoosh.mp3", 0.22)

srt = sorter("s9-sm", 540, 1050, 1.3)
grid = (f'<div id="s9-g0" class="card" style="left:90px;top:1150px;width:430px;height:170px;text-align:center;font:900 54px/170px Rubik;color:#2a7a4b">Asli ✓</div>'
        f'<div id="s9-g1" class="card" style="left:560px;top:1150px;width:430px;height:170px;text-align:center;font:900 54px/170px Rubik;color:{RED}">Palsu ✗</div>'
        f'<div id="s9-g2" class="card" style="left:90px;top:1370px;width:430px;height:170px;text-align:center;font:900 50px/170px Rubik;color:{INK};background:{YELLOW}">Layak edar</div>'
        f'<div id="s9-g3" class="card" style="left:560px;top:1370px;width:430px;height:170px;text-align:center;font:900 50px/170px Rubik;color:#6f6455">Lusuh</div>')
s.shot("sort", h9b, B[9], f"""{svg(srt)}
{tx("s9-t2", "Dicek <b>mesin sortir</b>", 200, 84)}
{grid}""", "sh grid")
s.rise("#s9-t2", w(9, "di")); typing(w(9, "di"))
s.pop("#s9-sm", w(9, "mesin"), 0.45, 2); sfx(w(9, "mesin"), "pop.mp3", 0.3)
for k, kw in enumerate(("asli", "palsu", "layak", "lusuh")):
    s.tw(f"#s9-g{k}", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, w(9, kw), 0.3); key(w(9, kw))
s.write(); S.append(s)

# ================================================================ S10 destruction and recycling
s = Scene("s10", B[9], B[10])
h10b = cut(10, "serpihannya")
pieces = "".join(f'<rect id="s10-c{k}" x="{390 + (k * 47) % 300}" y="{1300 + (k * 29) % 120}" width="26" height="14" rx="3" fill="{["#e8706a", "#d9a39d", "#b8403a"][k % 3]}" '
                 f'stroke="{INK}" stroke-width="2" transform="rotate({(k * 37) % 90 - 45} {403 + (k * 47) % 300} {1307 + (k * 29) % 120})"/>' for k in range(18))
shred = (note("s10-good", 260, 760, 0.9) + arrow("s10-back", 440, 760, 620, 760, GREEN) + note("s10-worn", 540, 980, 1.0, worn=True)
         + shredder("s10-sh", 540, 1480, 1.2) + pieces)
s.shot("shred", B[9], h10b, f"""{svg(shred)}
{tx("s10-t", "Lusuh? <b>Pensiun.</b>", 200, 84)}
{tag("s10-ed", 650, 730, "diedarkan lagi", 36, GREEN)}""", "sh grid")
s.pop("#s10-good", w(10, "bagus"), 0.35); s.tw("#s10-back", {"opacity": 0}, {"opacity": 1}, w(10, "diedarkan"), 0.3)
s.rise("#s10-ed", w(10, "diedarkan")); key(w(10, "diedarkan"))
s.rise("#s10-t", w(10, "lusuh")); typing(w(10, "lusuh"))
s.pop("#s10-worn", w(10, "rusak"), 0.4); sfx(w(10, "pensiun"), "error.mp3", 0.18)
s.pop("#s10-sh", w(10, "bi"), 0.45, 2)
s.tw("#s10-worn", {"y": 0, "opacity": 1}, {"y": 260, "opacity": 0}, w(10, "racik"), 0.6, "power2.in", later=True); sfx(w(10, "racik"), "whoosh.mp3", 0.22)
for k in range(18):
    s.tw(f"#s10-c{k}", {"opacity": 0, "y": -140}, {"opacity": 1, "y": 0}, w(10, "serpihan") + k * 0.03, 0.4, "bounce.out")
sfx(w(10, "serpihan"), "pop.mp3", 0.25)

rec = (f'<g transform="translate(350,1060)"><g id="s10-pp"><rect x="-150" y="-300" width="300" height="300" rx="14" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
       f'<rect x="-90" y="-500" width="60" height="210" fill="#9a8f80" stroke="{INK}" stroke-width="6"/></g></g>'
       + bolt("s10-bolt", 350, 900, 1.0) + note("s10-new", 780, 960, 1.0)
       + f'<g id="s10-cyc"><path d="M350 1175 C350 1370 780 1370 780 1195" fill="none" stroke="{GREEN}" stroke-width="12" stroke-linecap="round" stroke-dasharray="26 16"/>'
       f'<path d="M748 1222 L780 1178 L812 1222" fill="none" stroke="{GREEN}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></g>')
s.shot("recycle", h10b, B[10], f"""{svg(rec)}
{tx("s10-t2", "Serpihannya <b>diolah lagi</b>", 200, 80)}
{tag("s10-pl", 90, 1090, "bahan bakar pembangkit listrik", 30)}
{tag("s10-nw", 690, 1090, "uang baru", 34, RUST)}
<div style="position:absolute;left:90px;top:1420px;width:900px;text-align:center">{lab("s10-sk", 0, 0, "siklus <b>mulai lagi</b>", 56, YELLOW, "position:relative")}</div>""", "sh grid")
s.rise("#s10-t2", w(10, "serpihannya")); typing(w(10, "serpihannya"))
s.pop("#s10-pp", w(10, "bahan"), 0.45, 2); key(w(10, "bahan")); s.pop("#s10-bolt", w(10, "listrik"), 0.45, 3); s.rise("#s10-pl", w(10, "pembangkit")); key(w(10, "pembangkit")); sfx(w(10, "listrik"), "sparkle.mp3", 0.22)
s.pop("#s10-new", w(10, "baru"), 0.45, 2); s.rise("#s10-nw", w(10, "baru")); key(w(10, "baru"))
s.tw("#s10-cyc", {"opacity": 0, "y": -30}, {"opacity": 1, "y": 0}, w(10, "siklusnya"), 0.5)
s.pop("#s10-sk", w(10, "siklusnya"), 0.4, 2); key(w(10, "siklusnya"))
s.write(); S.append(s)

# ================================================================ S11 what you should know
s = Scene("s11", B[10], B[11])
h11b = cut(11, "uang", 2)
SK = "#e8b48a"
def _hand_shapes(fill, extra=""):
    fingers = "".join(f'<rect x="{x - 15}" y="{top}" width="30" height="{20 - top}" rx="15" fill="{fill}" {extra}/>'
                      for x, top in ((-46, -112), (-15, -132), (16, -126), (47, -104)))
    return (fingers + f'<rect x="-62" y="-30" width="124" height="112" rx="38" fill="{fill}" {extra}/>'
            f'<rect x="-18" y="-92" width="36" height="104" rx="18" fill="{fill}" {extra} transform="translate(-46 46) rotate(-38)"/>')


HAND = (f'<rect x="-44" y="70" width="88" height="40" rx="8" fill="{BLUE}" stroke="{INK}" stroke-width="6"/>'
        + _hand_shapes(INK, f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"') + _hand_shapes(SK))
three = (eye("s11-i0", 225, 900, 0.6) + lens("s11-i2", 845, 900, 0.9)
         + f'<g transform="translate(540,880)"><g id="s11-i1">{HAND}</g></g>')
s.shot("3d", B[10], h11b, f"""{svg(three)}
{tx("s11-t", "Cek dengan <b>3D</b>", 200, 96)}
<div style="position:absolute;left:55px;top:1080px;width:340px;text-align:center">{tag("s11-l0", 0, 0, "Dilihat", 38, extra="position:relative;display:inline-block")}</div>
<div style="position:absolute;left:370px;top:1080px;width:340px;text-align:center">{tag("s11-l1", 0, 0, "Diraba", 38, extra="position:relative;display:inline-block")}</div>
<div style="position:absolute;left:685px;top:1080px;width:340px;text-align:center">{tag("s11-l2", 0, 0, "Diterawang", 38, extra="position:relative;display:inline-block")}</div>""", "sh grid")
s.rise("#s11-t", w(11, "cek")); typing(w(11, "cek"))
for k, kw in enumerate(("dilihat", "diraba", "diterawang")):
    s.pop(f"#s11-i{k}", w(11, kw), 0.4, 2); s.rise(f"#s11-l{k}", w(11, kw)); key(w(11, kw))

tor = (f'<g transform="translate(540,960)"><g id="s11-tn">{note("s11-nn", 0, 0, 2.0, worn=True)}</g></g>'
       f'<g id="s11-bar"><rect x="240" y="1170" width="400" height="34" rx="10" fill="{GREEN}" stroke="{INK}" stroke-width="5"/>'
       f'<rect x="640" y="1170" width="200" height="34" rx="10" fill="{PAPER}" stroke="{INK}" stroke-width="5"/></g>'
       + stamp("s11-st", 540, 1560, "ADA PIDANANYA", RED, 640, -6, 66))
s.shot("rules", h11b, B[11], f"""{svg(tor)}
{tx("s11-t2", "Uang rusak <b>bisa ditukar</b>", 200, 80)}
{lab("s11-23", 330, 1240, "&gt; <b>2/3</b> ukuran asli", 54, YELLOW)}
{tag("s11-sj", 300, 1380, "sengaja merusak Rupiah?", 38, RED)}""", "sh grid")
s.rise("#s11-t2", w(11, "uang", 2)); typing(w(11, "uang", 2))
s.pop("#s11-tn", w(11, "rusak"), 0.45, 2)
s.tw("#s11-bar", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1}, w(11, "lebih"), 0.5)
s.pop("#s11-23", w(11, "dua"), 0.4, 2); key(w(11, "dua"), 0.45)
s.rise("#s11-sj", w(11, "sengaja")); key(w(11, "sengaja")); sfx(w(11, "merusak"), "error.mp3", 0.2)
s.tw("#s11-st", {"opacity": 0, "scale": 2, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, w(11, "ancaman"), 0.3, "power4.in"); key(w(11, "ancaman"), 0.5)
s.write(); S.append(s)

# ================================================================ S12 closing
s = Scene("s12", B[11], B[12])
h12b = cut(12, "mau")
stops = "".join(f'<g transform="translate({x},1200)"><g id="s12-p{k}"><circle r="{30 if k != 3 else 46}" fill="{RUST if k == 3 else PAPER}" stroke="{INK}" stroke-width="6"/></g></g>'
                for k, x in enumerate((150, 310, 470, 630, 790, 950)))
s.shot("you", B[11], h12b, f"""{svg(f'<path d="M150 1200 H950" stroke="{INK}" stroke-width="8" stroke-dasharray="20 14"/>' + stops + note("s12-n", 540, 880, 1.4))}
{tx("s12-t", "Dia udah <b>jalan jauh</b>.", 200, 84)}
{tag("s12-y", 560, 1270, "kamu", 40, RUST)}
<div style="position:absolute;left:90px;top:1420px;width:900px;text-align:center">{lab("s12-s", 0, 0, "cuma salah satu <b>persinggahannya</b>", 46, YELLOW, "position:relative")}</div>""", "sh grid")
s.pop("#s12-n", w(12, "pegang"), 0.45, 2); sfx(w(12, "pegang"), "pop.mp3", 0.3)
s.rise("#s12-t", w(12, "dia")); typing(w(12, "dia"))
for k in range(6):
    s.pop(f"#s12-p{k}", w(12, "jalan") + k * 0.1, 0.3, 2)
s.rise("#s12-y", w(12, "kamu")); key(w(12, "kamu"))
s.rise("#s12-s", w(12, "salah")); key(w(12, "salah"))

s.css = f"""#s12-photo {{ position: absolute; left: 380px; top: 640px; width: 320px; height: 320px; border-radius: 36px; overflow: hidden; border: 8px solid {INK}; box-shadow: 16px 16px 0 {RUST}; }}
#s12-photo img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
#s12-cta {{ position: absolute; left: 140px; top: 1220px; width: 800px; padding: 26px 0 30px; border-radius: 26px; background: {YELLOW}; color: {INK}; border: 6px solid {INK}; text-align: center; font: 800 44px/1.2 "Open Sans"; }}"""
s.shot("end", h12b, B[12], f"""{tx("s12-q", "Mau kita bahas<br /><b>apa lagi?</b>", 260, 84)}
<div id="s12-photo"><img src="assets/images/vatih-foto.jpg" alt="Ibrahim Vatih" /></div>
{tx("s12-nm", "Ibrahim Vatih", 1000, 54)}
<div id="s12-h" class="tx" style="top:1075px;font:700 42px 'Open Sans';color:{RUST}">@vatih</div>
<div id="s12-cta">Tulis di komentar</div>
<div id="s12-sm" class="tx" style="top:1420px;font:700 44px 'Open Sans'">Semoga bermanfaat.</div>""", "sh grid")
s.rise("#s12-q", w(12, "mau")); typing(w(12, "mau"))
s.tw("#s12-photo", {"opacity": 0, "rotation": -8, "scale": 0.6}, {"opacity": 1, "rotation": 0, "scale": 1}, w(12, "mau") + 0.3, 0.5, "back.out(2)")
s.rise("#s12-nm", w(12, "apa") + 0.1); s.rise("#s12-h", w(12, "apa") + 0.2)
s.rise("#s12-cta", w(12, "tulis")); sfx(w(12, "tulis"), "notification.mp3", 0.3)
s.rise("#s12-sm", w(12, "semoga")); typing(w(12, "semoga"), 0.5)
s.write(); S.append(s)

write_root(S)

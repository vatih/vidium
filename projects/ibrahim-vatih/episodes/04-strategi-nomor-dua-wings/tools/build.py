"""Episode 04 "Strategi Nomor Dua Wings": every scene, keyed to the spoken words in tools/timing.json.

  python tools/assemble.py   (VO 1.2x + timing)
  python tools/build.py      (index.html + compositions/s1..s10.html)

Products are generic drawings (no real logos or packaging); brand names only appear as plain text labels.
"""
from art import (BLUE, DEEP, GREEN, GROUND, INK, ORANGE, PAPER, RED, RUST, WATER, YELLOW, bottle, bubble, car, check, coin, cup,
                 factory, numchip, pack, person, pin, plant, podium, pouch, shop, stamp, truck)
from hf import ANIM, TOTAL, Scene, key, line, sfx, svg, tx, typing, w, write_root  # noqa: F401

END = TOTAL
GROUND_SVG = f'<rect x="-100" y="1500" width="1300" height="500" fill="{GROUND}"/><rect x="-100" y="1494" width="1300" height="12" fill="{INK}"/>'


def chip_title(sid, n, text, top=200):
    # max-width keeps the label box inside the 90 px side margins, so a long title wraps instead of touching the edge
    return (f'<div id="{sid}" style="position:absolute;left:90px;top:{top}px;width:900px;display:flex;align-items:center;gap:22px">'
            f'<div id="{sid}-n" class="chip" style="flex:none">{n}</div><div id="{sid}-t" class="lab" style="font-size:54px;max-width:740px">{text}</div></div>')


def before(n, pad=0.2):
    return round(line(n)["start"] - pad, 2)


def cone(cid, x, top):
    return f'<polygon id="{cid}" points="{x-60},-20 {x+60},-20 {x+150},{top} {x-150},{top}" fill="{YELLOW}" opacity="0.35"/>'


B = [0.0] + [before(n, 0.15 if n == 2 else 0.25 if n == 10 else 0.2) for n in range(2, 11)] + [END]
S = []

# ================================================================ S1 hook
s = Scene("s1", B[0], B[1])
pod = GROUND_SVG + cone("s1-c1", 540, 1120) + cone("s1-c2", 300, 1240) + podium("s1") + person("s1-two", 300, 1240, YELLOW, 0.9)
s.shot("hook", B[0], B[1], f"""{svg(pod)}
{tx("s1-a", "Ngga harus jadi <b>nomor satu</b>.", 190, 76)}
{tx("s1-b", "Ngga harus punya <b>ide baru</b>.", 380, 76)}
<div id="s1-g" class="lab" style="position:absolute;left:560px;top:860px;font-size:48px">tetap <b>gede</b></div>""", "sh grid")
typing(0.05)
s.tw("#s1-c1", {"opacity": 0}, {"opacity": 0.35}, w(1, "nomor"), 0.3)
s.rise("#s1-b", w(1, "ngga", 2)); typing(w(1, "ngga", 2))
s.tw("#s1-c1", {"opacity": 0.35}, {"opacity": 0}, w(1, "perusahaan"), 0.3, later=True)
s.tw("#s1-c2", {"opacity": 0}, {"opacity": 0.35}, w(1, "perusahaan"), 0.3)
s.pop("#s1-two", w(1, "perusahaan"), 0.45, 2); sfx(w(1, "perusahaan"), "pop.mp3", 0.3)
s.rise("#s1-g", w(1, "gede")); key(w(1, "gede"))
s.write(); S.append(s)

# ================================================================ S2 who is Wings
s = Scene("s2", B[1], B[2])
pairs = [("Indomie", "Mie Sedaap", pack, RED, YELLOW, "MIE", ("indomie", "mie")),
         ("Rinso", "Daia", pouch, BLUE, "#e85a9b", "DETERJEN", ("rinso", "daia")),
         ("Sunlight", "Mama Lime", bottle, YELLOW, GREEN, "SABUN", ("sunlight", "mama"))]
cards = ""
for r, (a, b, fn, ca, cb, lab, _) in enumerate(pairs):
    top = 330 + r * 420
    for side, name, col, x0 in (("l", a, ca, 90), ("r", b, cb, 560)):
        icon = svg(fn(f"s2-i{r}{side}", 210, 300, 1.0, col, lab), "0 0 420 320", extra='style="width:200px;height:170px;left:110px;top:16px"')
        cards += (f'<div id="s2-{r}{side}" class="card" style="left:{x0}px;top:{top}px;width:430px;height:360px">{icon}'
                  f'<div style="position:absolute;left:0;width:430px;top:250px;text-align:center;font:900 52px Rubik;color:{INK}">{name}</div></div>')
    cards += f'<div id="s2-w{r}" class="tag" style="left:{820}px;top:{top - 22}px;background:{RUST};font-size:36px">WINGS</div>'
s.shot("pairs", B[1], B[2], f"""{tx("s2-h", "Pernah perhatiin ngga?", 200, 72)}
{cards}""", "sh grid")
s.rise("#s2-h", w(2, "pernah")); typing(w(2, "pernah"))
for r, (*_, (ka, kb)) in enumerate(pairs):
    s.tw(f"#s2-{r}l", {"opacity": 0, "x": -60}, {"opacity": 1, "x": 0}, w(2, ka), 0.35); key(w(2, ka))
    s.tw(f"#s2-{r}r", {"opacity": 0, "x": 60}, {"opacity": 1, "x": 0}, w(2, kb), 0.35); key(w(2, kb))
    s.tw(f"#s2-{r}l", {"opacity": 1}, {"opacity": 0.35}, w(2, "kedua") + r * 0.1, 0.3, later=True)
    s.pop(f"#s2-w{r}", w(2, "grup") + r * 0.1, 0.4); key(w(2, "grup") + r * 0.1, 0.35)
s.write(); S.append(s)

# ================================================================ S3 thesis
s = Scene("s3", B[2], B[3])
mapcard = (f'<g transform="translate(470,960)"><g id="s3-map"><rect x="-110" y="-80" width="220" height="160" rx="12" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
           f'<path d="M-80 40 Q-30 -40 10 10 T80 -40" fill="none" stroke="{RUST}" stroke-width="10" stroke-dasharray="18 12" stroke-linecap="round"/>'
           f'<circle cx="80" cy="-40" r="14" fill="{RED}" stroke="{INK}" stroke-width="4"/></g></g>')
pod3 = GROUND_SVG + cone("s3-c2", 300, 1240) + podium("s3") + person("s3-two", 300, 1240, YELLOW, 0.9) + mapcard + stamp("s3-st", 780, 760, "TERENCANA", RUST, 440, -8, 60)
s.shot("plan", B[2], B[3], f"""{svg(pod3)}
{tx("s3-a", "Bukan <s>gagal</s> jadi nomor satu.", 190, 72)}
{tx("s3-b", "Nomor dua = <b>strategi</b>.", 380, 84)}""", "sh grid")
s.rise("#s3-a", w(3, "bukan")); typing(w(3, "bukan"))
s.rise("#s3-b", w(3, "tapi")); typing(w(3, "tapi"))
s.pop("#s3-map", w(3, "strateginya"), 0.45); sfx(w(3, "strateginya"), "pop.mp3", 0.3)
s.tw("#s3-st", {"opacity": 0, "scale": 2, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, w(3, "terencana"), 0.3, "power4.in")
key(w(3, "terencana"), 0.5)
s.write(); S.append(s)

# ================================================================ S4 let others educate the market
s = Scene("s4", B[3], B[4])
board = (f'<rect x="200" y="1000" width="16" height="500" fill="{INK}"/><rect x="420" y="1000" width="16" height="500" fill="{INK}"/>'
         f'<g id="s4-bb"><rect x="120" y="760" width="400" height="260" rx="16" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
         f'<text x="320" y="870" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="54" fill="{RUST}">PRODUK</text>'
         f'<text x="320" y="940" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="54" fill="{RUST}">BARU!</text></g>')
coins = "".join(coin(f"s4-co{k}", 230 + (k % 3) * 90, 700 - (k // 3) * 80) for k in range(6))
crowd = "".join(person(f"s4-cr{k}", 560 + k * 85, 1500, [ORANGE, PAPER, YELLOW, RUST][k], 0.75) for k in range(4))
s4 = GROUND_SVG + board + coins + person("s4-lead", 120, 1500, RUST, 0.9) + crowd + person("s4-two", 960, 1500, YELLOW, 0.9)
tags = "".join(f'<div id="s4-g{k}" class="tag" style="left:{x}px;top:640px;font-size:36px">{t}</div>' for k, (t, x) in enumerate((("Iklan", 520), ("Promo", 690), ("Waktu", 880))))
s.shot("edu", B[3], B[4], f"""{svg(s4)}
{chip_title("s4-t", 1, "Biarin yang lain edukasi pasar")}
{tags}
<div id="s4-two-lab" class="tag" style="left:860px;top:1140px;background:{RUST};font-size:36px">baru masuk</div>""", "sh grid")
s.pop("#s4-t-n", w(4, "pertama"), 0.4); key(w(4, "pertama")); s.rise("#s4-t-t", w(4, "biarin")); typing(w(4, "biarin"))
for k in range(6):
    s.tw(f"#s4-co{k}", {"opacity": 0, "y": -200}, {"opacity": 1, "y": 0}, w(4, "mahal", 1) + k * 0.08, 0.35, "bounce.out")
    s.tw(f"#s4-co{k}", {"opacity": 1}, {"opacity": 0}, w(4, "mahal", 2) + k * 0.05, 0.2, later=True)
sfx(w(4, "mahal", 1), "cha-ching-cut.mp3", 0.28)
for k, kw in enumerate(("iklannya", "promonya", "waktunya")):
    s.pop(f"#s4-g{k}", w(4, kw), 0.35); key(w(4, kw))
for k in range(4):
    s.pop(f"#s4-cr{k}", w(4, "terbentuk") + k * 0.12 * ANIM, 0.35)
sfx(w(4, "terbentuk"), "pop.mp3", 0.3)
s.tw("#s4-two", {"opacity": 0, "x": 300}, {"opacity": 1, "x": 0}, w(4, "baru", 2), 0.5, "power3.out"); sfx(w(4, "baru", 2), "whoosh.mp3", 0.25)
s.rise("#s4-two-lab", w(4, "masuk")); key(w(4, "masuk"))
s.write(); S.append(s)

# ================================================================ S5 ATM
s = Scene("s5", B[4], B[5])
atm = "".join(numchip(f"s5-l{k}", 270 + k * 270, 600, L, 1.25) for k, L in enumerate("ATM"))
prods = GROUND_SVG + pack("s5-c1", 320, 1500, 1.05, RED, "MIE") + pack("s5-c2", 760, 1500, 1.05, YELLOW, "MIE")
star = (f'<g transform="translate(920,1270)"><g id="s5-star"><path d="M0 -60 L16 -18 L60 -18 L24 8 L38 52 L0 26 L-38 52 L-24 8 L-60 -18 L-16 -18Z" '
        f'fill="{YELLOW}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></g></g>')
words = "".join(f'<div id="s5-w{k}" class="tag" style="left:{165 + k * 270}px;top:700px;width:210px;font-size:34px">{t}</div>' for k, t in enumerate(["Amati", "Tiru", "Modifikasi"]))
s.shot("atm", B[4], B[5], f"""{svg(atm + prods + star)}
{chip_title("s5-t", 2, "ATM")}
{words}
<div id="s5-ml" class="tag" style="left:200px;top:1540px;font-size:34px">market leader</div>
<div id="s5-q" class="lab" style="position:absolute;left:560px;top:880px;font-size:40px">kualitas <b>bersaing</b></div>
<div id="s5-h" class="lab" style="position:absolute;left:560px;top:975px;font-size:40px">harga <b>bersahabat</b></div>
<div id="s5-p" class="tag" style="left:640px;top:1540px;background:{RUST};font-size:34px">lebih pas</div>""", "sh grid")
s.pop("#s5-t-n", w(5, "kedua"), 0.4); key(w(5, "kedua")); s.rise("#s5-t-t", w(5, "atm")); typing(w(5, "atm"), 0.4)
for k, kw in enumerate(("amati", "tiru", "modifikasi")):
    s.pop(f"#s5-l{k}", w(5, kw), 0.4); s.rise(f"#s5-w{k}", w(5, kw) + 0.08); key(w(5, kw))
s.pop("#s5-c1", w(5, "produknya"), 0.4); s.rise("#s5-ml", w(5, "market")); key(w(5, "market"))
s.pop("#s5-c2", w(5, "alternatif"), 0.4); sfx(w(5, "alternatif"), "pop.mp3", 0.3)
s.rise("#s5-q", w(5, "kualitasnya")); key(w(5, "kualitasnya"))
s.rise("#s5-h", w(5, "harganya")); key(w(5, "harganya")); sfx(w(5, "bersahabat"), "cha-ching-cut.mp3", 0.22)
s.pop("#s5-star", w(5, "dibikin"), 0.45, 3); s.rise("#s5-p", w(5, "pas")); sfx(w(5, "dibikin"), "sparkle.mp3", 0.25)
s.write(); S.append(s)

# ================================================================ S6 distribution (four shots)
s = Scene("s6", B[5], B[6])
h6b, h6c, h6d = round(w(6, "coba") - 0.15, 2), round(w(6, "bahkan") - 0.15, 2), round(w(6, "itu") - 0.15, 2)
road = (GROUND_SVG + f'<rect x="-100" y="1380" width="1300" height="70" fill="#b9a98a"/>'
        f'<path d="M-100 1415 H1200" stroke="{PAPER}" stroke-width="8" stroke-dasharray="40 30"/>')
warungs = "".join(f'<g transform="translate({x - 165},{1380 - 1500 * 0.3 + 0})"><g id="s6-wr{k}"><g transform="scale(0.3)">{shop(f"s6w{k}", closing=False)}</g></g></g>'
                  for k, x in enumerate((260, 560, 860)))
pins = "".join(pin(f"s6-pn{k}", x, 1100) for k, x in enumerate((260, 560, 860)))
s.shot("truck", B[5], h6b, f"""{svg(road + warungs + pins + truck("s6-tr", -300, 1450, 0.8))}
{chip_title("s6-t", 3, "Distribusi")}
<div id="s6-x" class="lab" style="position:absolute;left:250px;top:520px;font-size:46px"><s>ngejar gengsi</s> → masuk <b>warung</b></div>
<div id="s6-d" class="tag" style="left:380px;top:640px;font-size:38px">sampai pelosok desa</div>""", "sh grid")
s.pop("#s6-t-n", w(6, "ketiga"), 0.4); key(w(6, "ketiga")); s.rise("#s6-t-t", w(6, "distribusi", 1)); typing(w(6, "distribusi", 1), 0.5)
s.rise("#s6-x", w(6, "daripada")); typing(w(6, "daripada"))
s.tw("#s6-tr", {"x": 0}, {"x": 1700}, w(6, "fokusnya"), (h6b - w(6, "fokusnya")) / ANIM, "power1.inOut"); sfx(w(6, "fokusnya"), "whoosh.mp3", 0.25)
for k in range(3):
    t0 = w(6, "warung-warung") + k * 0.35
    s.pop(f"#s6-wr{k}", t0, 0.4); s.drop(f"#s6-pn{k}", t0 + 0.15); key(t0, 0.3)
s.rise("#s6-d", w(6, "kecil")); key(w(6, "kecil"))

beach = (f'<rect x="0" y="0" width="420" height="300" fill="#bfe3f2"/><rect x="0" y="200" width="420" height="100" fill="#f3d58a"/>'
         f'<path d="M0 190 Q60 170 120 190 T240 190 T360 190 T480 190 V215 H0Z" fill="{WATER}"/><circle cx="340" cy="70" r="40" fill="{YELLOW}" stroke="{INK}" stroke-width="5"/>'
         f'<path d="M90 200 V90" stroke="{INK}" stroke-width="6"/><path d="M20 100 Q90 30 160 100Z" fill="{RED}" stroke="{INK}" stroke-width="5"/>')
mount = (f'<rect x="0" y="0" width="420" height="300" fill="#d7ecd0"/><path d="M-20 300 L150 60 L240 180 L300 110 L460 300Z" fill="#8bb174" stroke="{INK}" stroke-width="5"/>'
         f'<path d="M150 60 L120 102 L180 102Z" fill="#fff"/><path d="M60 300 L120 210 L180 300Z" fill="{ORANGE}" stroke="{INK}" stroke-width="5"/>')
trip = (f'<rect x="0" y="0" width="420" height="300" fill="#f6e3c2"/><rect x="0" y="200" width="420" height="100" fill="#8a7d68"/>'
        f'<path d="M0 250 H420" stroke="{PAPER}" stroke-width="6" stroke-dasharray="30 20"/>'
        + f'<g transform="translate(150,270) scale(0.45)">{car("s6-car", 0, 0, BLUE).replace(chr(39), chr(34))}</g>')
locs = ""
for k, (name, art_) in enumerate((("Pantai", beach), ("Gunung", mount), ("Mudik", trip))):
    top = 330 + k * 430
    scene_svg = svg(art_, "0 0 420 300", par="xMidYMid slice", extra='style="width:520px;height:380px"')
    cup_svg = svg(pack(f"s6-cu{k}", 190, 290, 1.0, YELLOW, "MIE"), "0 0 380 380", extra='style="width:380px;height:380px;left:520px"')
    locs += (f'<div id="s6-loc{k}" class="card" style="left:90px;top:{top}px;width:900px;height:380px">{scene_svg}{cup_svg}'
             f'<div style="position:absolute;left:24px;top:20px" class="tag">{name}</div></div>')
s.shot("places", h6b, h6c, f"""{tx("s6-h", "Ke mana-mana, <b>ada</b>.", 200, 72)}
{locs}""", "sh grid")
s.rise("#s6-h", w(6, "coba")); typing(w(6, "coba"))
for k, (kp, oc) in enumerate((("pantai", 1), ("gunung", 2), ("mudik", 3))):
    s.tw(f"#s6-loc{k}", {"opacity": 0, "x": -80}, {"opacity": 1, "x": 0}, w(6, kp) - 0.1, 0.35); key(w(6, kp) - 0.1, 0.3)
    s.pop(f"#s6-cu{k}", w(6, "mie", oc), 0.4, 3); sfx(w(6, "mie", oc), "pop.mp3", 0.3)

counter = (GROUND_SVG + f'<rect x="560" y="1220" width="460" height="280" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
           f'<rect x="540" y="1200" width="500" height="34" rx="8" fill="{RUST}" stroke="{INK}" stroke-width="6"/>')
pm = (person("s6-seller", 820, 1300, YELLOW, 1.05, hair="#5a3a22") + counter + person("s6-buyer", 260, 1500, ORANGE, 1.15)
      + bubble("s6-bub", 400, 820, "Pop Mie satu, Bu!", 520, 46) + cup("s6-served", 680, 1200, 0.6, YELLOW, "MIE")
      + f'<text id="s6-qm" x="260" y="1060" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="150" fill="{RUST}" stroke="{INK}" stroke-width="5">?</text>')
s.shot("popmie", h6c, h6d, f"""{svg(pm)}
{tx("s6-p", "Sadar <b>ngga sih</b>?", 220, 84)}
<div id="s6-lho" class="lab" style="position:absolute;left:340px;top:960px;font-size:56px;background:{YELLOW}">lho?</div>""", "sh grid")
s.rise("#s6-p", w(6, "sadar")); typing(w(6, "sadar"), 0.5)
s.pop("#s6-bub", w(6, "mau"), 0.4, 2); key(w(6, "mau"))
s.tw("#s6-served", {"opacity": 0, "y": -120}, {"opacity": 1, "y": 0}, w(6, "disajikan"), 0.4, "bounce.out"); sfx(w(6, "disajikan"), "pop.mp3", 0.3)
s.pop("#s6-qm", w(6, "mie", 5), 0.4); s.pop("#s6-lho", w(6, "mie", 5) + 0.1, 0.4); sfx(w(6, "mie", 5), "error.mp3", 0.22)

isl = (f'<rect x="0" y="0" width="1080" height="1920" fill="{WATER}" opacity="0.55"/>'
       + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#8bb174" stroke="{INK}" stroke-width="6" transform="rotate({r} {x} {y})"/>'
                 for x, y, rx, ry, r in ((200, 900, 150, 70, -20), (430, 1020, 170, 55, 8), (640, 860, 120, 90, 0), (850, 1000, 110, 60, 15), (620, 1180, 230, 40, 0), (930, 1200, 90, 40, -10))))
mpins = "".join(pin(f"s6-mp{k}", x, y) for k, (x, y) in enumerate(((160, 880), (240, 920), (400, 1000), (480, 1030), (620, 840), (680, 890),
                                                                  (830, 980), (880, 1010), (520, 1180), (700, 1185), (900, 1195), (300, 870))))
s.shot("map", h6d, B[6], f"""{svg(isl + mpins)}
{tx("s6-m1", "Kekuatan <b>distribusi</b>.", 220, 84)}
<div id="s6-m2" class="lab" style="position:absolute;left:190px;top:1420px;font-size:50px">Satu jalur, <b>banyak produk</b></div>
{tx("s6-m3", "Ada di mana-mana.", 1560, 64, INK)}""", "sh grid")
s.rise("#s6-m1", w(6, "itu")); typing(w(6, "itu"))
s.rise("#s6-m2", w(6, "satu", 2)); key(w(6, "satu", 2))
span = w(6, "mana-mana") + 0.3 - w(6, "dipakai")
for k in range(12):
    s.drop(f"#s6-mp{k}", w(6, "dipakai") + k * span / 12)
    if k % 4 == 0:
        sfx(w(6, "dipakai") + k * span / 12, "pop.mp3", 0.22)
s.rise("#s6-m3", w(6, "banyak")); typing(w(6, "banyak"), 0.5)
s.write(); S.append(s)

# ================================================================ S7 finances
s = Scene("s7", B[6], B[7])
chain = (GROUND_SVG + plant("s7-pl", 200, 1250, 1.1) + factory("s7-fa", 540, 1250, 1.0) + pack("s7-cu", 880, 1250, 0.72, YELLOW, "MIE")
         + "".join(f'<g id="s7-ar{k}"><path d="M{x} 1150 H{x + 70}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
                   f'<path d="M{x + 50} 1125 L{x + 80} 1150 L{x + 50} 1175" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></g>'
                   for k, x in enumerate((300, 650)))
         + "".join(coin(f"s7-co{k}", 440 + k * 100, 840, 40) for k in range(3))
         + f'<g id="s7-line"><path d="M140 1440 L340 1400 L540 1420 L740 1380 L940 1390" fill="none" stroke="{GREEN}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></g>')
labs = "".join(f'<div id="s7-lb{k}" class="tag" style="left:{x}px;top:1290px;font-size:32px">{t}</div>' for k, (t, x) in enumerate((("bahan baku", 110), ("pabrik", 470), ("produk", 810))))
s.shot("fin", B[6], B[7], f"""{svg(chain)}
{chip_title("s7-t", 4, "Keuangan tahan banting")}
{labs}
<div id="s7-u" class="lab" style="position:absolute;left:220px;top:520px;font-size:48px">hati-hati soal <b>utang</b></div>
<div id="s7-r" class="tag" style="left:330px;top:660px;font-size:38px">rantai pasok dari hulu</div>
<div id="s7-ok" class="lab" style="position:absolute;left:600px;top:1520px;font-size:46px;background:{YELLOW}">sehat &amp; <b>untung</b></div>""", "sh grid")
s.pop("#s7-t-n", w(7, "keempat"), 0.4); key(w(7, "keempat")); s.rise("#s7-t-t", w(7, "keuangan")); typing(w(7, "keuangan"), 0.5)
for k in range(3):
    s.pop(f"#s7-co{k}", w(7, "banting") + k * 0.15, 0.35)
    s.out(f"#s7-co{k}", w(7, "menguasai") - 0.2)
sfx(w(7, "banting"), "cha-ching-cut.mp3", 0.22)
s.rise("#s7-u", w(7, "hati-hati")); key(w(7, "hati-hati"))
s.rise("#s7-r", w(7, "menguasai")); key(w(7, "menguasai"))
for k, (sel, kw) in enumerate((("#s7-pl", "rantai"), ("#s7-fa", "pasok"), ("#s7-cu", "hulu"))):
    s.pop(sel, w(7, kw), 0.4); s.rise(f"#s7-lb{k}", w(7, kw) + 0.08); sfx(w(7, kw), "pop.mp3", 0.25)
    if k < 2:
        s.tw(f"#s7-ar{k}", {"opacity": 0, "x": -30}, {"opacity": 1, "x": 0}, w(7, kw) + 0.3, 0.3)
s.tw("#s7-line", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1}, w(7, "bisnisnya"), 0.8, "power2.out")
s.rise("#s7-ok", w(7, "untung")); sfx(w(7, "untung"), "cha-ching-cut.mp3", 0.3)
s.write(); S.append(s)

# ================================================================ S8 lesson
s = Scene("s8", B[7], B[8])
h8b = round(w(8, "kadang") - 0.15, 2)
s.shot("no", B[7], h8b, f"""{tx("s8-a", "Pelajarannya buat kita:", 300, 64)}
{tx("s8-b", "Ngga harus jadi <b>nomor satu</b>.", 520, 84)}
{tx("s8-c", "Ngga harus punya <b>ide baru</b>.", 720, 84)}
<div id="s8-d" class="tag" style="left:290px;top:1000px;font-size:42px">bisnis ngga harus besar</div>""", "sh grid")
s.rise("#s8-a", w(8, "nah")); typing(w(8, "nah"))
s.rise("#s8-b", w(8, "ngga", 1)); typing(w(8, "ngga", 1))
s.rise("#s8-c", w(8, "ngga", 2)); typing(w(8, "ngga", 2))
s.rise("#s8-d", w(8, "mirip")); key(w(8, "mirip"))
checks = "".join(check(f"s8-k{k}", 180, 760 + k * 230, 70) for k in range(3))
rowsl = "".join(f'<div id="s8-r{k}" class="lab" style="position:absolute;left:290px;top:{715 + k * 230}px;font-size:60px">{t}</div>'
                for k, t in enumerate(["Produknya <b>pas</b>", "Harganya <b>masuk</b>", "Gampang <b>dicari</b>"]))
s.shot("ready", h8b, B[8], f"""{svg(checks)}
{tx("s8-e", "Yang menang:<br />bukan yang paling dulu,", 230, 64)}
{tx("s8-f", "tapi yang <b>paling siap</b>.", 410, 84)}
{rowsl}""", "sh grid")
s.rise("#s8-e", w(8, "kadang")); typing(w(8, "kadang"))
s.rise("#s8-f", w(8, "tapi")); typing(w(8, "tapi"), 0.5); sfx(w(8, "siap"), "chime.mp3", 0.25)
for k, kw in enumerate(("produknya", "harganya", "barangnya")):
    s.pop(f"#s8-k{k}", w(8, kw), 0.4); s.rise(f"#s8-r{k}", w(8, kw) + 0.05); sfx(w(8, kw), "ui-action-complete.mp3", 0.3)
s.write(); S.append(s)

# ================================================================ S9 screenshot card
s = Scene("s9", B[8], B[9])
s.css = f""".q {{ position: absolute; left: 130px; width: 820px; padding: 22px 32px; border-radius: 24px; background: {PAPER}; border: 6px solid {INK}; font: 800 44px/1.15 "Rubik"; color: {INK}; box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
.q b {{ color: {RUST}; }}
#s9-shot {{ position: absolute; left: 270px; top: 1500px; width: 540px; padding: 20px 0 24px; border-radius: 999px; background: {YELLOW}; border: 6px solid {INK}; text-align: center; font: 900 50px "Rubik"; color: {INK}; }}"""
cam = (f'<svg viewBox="0 0 64 48" style="width:56px;height:42px;vertical-align:-6px;margin-right:12px"><rect x="3" y="10" width="58" height="35" rx="8" fill="{INK}"/>'
       f'<rect x="20" y="3" width="24" height="12" rx="4" fill="{INK}"/><circle cx="32" cy="27" r="11" fill="{YELLOW}" stroke="{PAPER}" stroke-width="4"/></svg>')
qs = "".join(f'<div id="s9-q{i}" class="q" style="top:{640 + i * 170}px">{i + 1}. {t}</div>' for i, t in enumerate(
    ["Pasarnya <b>udah terbentuk</b>?", "ATM: apa yang bisa <b>dimodifikasi</b>?", "Distribusi: di mana <b>pembelimu</b>?", "Keuangan <b>aman</b>?"]))
s.shot("card", B[8], B[9], f"""{tx("s9-a", "Cek bisnismu:", 260, 84)}
{qs}
<div id="s9-shot">{cam}Screenshot ini</div>""", "sh grid")
s.rise("#s9-a", w(9, "coba")); typing(w(9, "coba"))
for i in range(4):
    s.tw(f"#s9-q{i}", {"opacity": 0, "x": -80}, {"opacity": 1, "x": 0}, w(9, "ada") + i * 0.55, 0.35); key(w(9, "ada") + i * 0.55)
t_shot = line(9)["end"] + 0.3
s.pop("#s9-shot", t_shot, 0.5, 2.5)
s.js.append(f'tl.to("#s9-shot", {{ scale: 1.06, duration: 0.2, ease: "sine.inOut", yoyo: true, repeat: 3 }}, {s.L(t_shot + 0.5)});')
sfx(t_shot, "click.mp3", 0.45); sfx(t_shot + 0.05, "ping.mp3", 0.2)
s.write(); S.append(s)

# ================================================================ S10 closing
s = Scene("s10", B[9], B[10])
h10b = round(w(10, "oh") - 0.15, 2)
s.css = f"""#s10-photo {{ position: absolute; left: 380px; top: 640px; width: 320px; height: 320px; border-radius: 36px; overflow: hidden; border: 8px solid {INK}; box-shadow: 16px 16px 0 {RUST}; }}
#s10-photo img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
#s10-cta {{ position: absolute; left: 140px; top: 1220px; width: 800px; padding: 26px 0 30px; border-radius: 26px; background: {YELLOW}; color: {INK}; border: 6px solid {INK}; text-align: center; font: 800 44px/1.2 "Open Sans"; }}"""
pod10 = GROUND_SVG + cone("s10-c2", 300, 1240) + podium("s10") + person("s10-two", 300, 1240, YELLOW, 0.9)
s.shot("ready", B[9], h10b, f"""{svg(pod10)}
{tx("s10-a", "Ngga perlu jadi <b>yang pertama</b>.", 190, 72)}
{tx("s10-b", "Cukup jadi yang <b>paling siap</b>.", 380, 72)}""", "sh grid")
s.rise("#s10-a", w(10, "ngga")); typing(w(10, "ngga"))
s.rise("#s10-b", w(10, "cukup")); typing(w(10, "cukup"))
s.shot("end", h10b, B[10], f"""{tx("s10-q", "Mau kita bahas<br /><b>strategi bisnis apa lagi?</b>", 260, 76)}
<div id="s10-photo"><img src="assets/images/vatih-foto.jpg" alt="Ibrahim Vatih" /></div>
{tx("s10-n", "Ibrahim Vatih", 1000, 54)}
<div id="s10-h" class="tx" style="top:1075px;font:700 42px 'Open Sans';color:{RUST}">@vatih</div>
<div id="s10-cta">Tulis di komentar</div>
<div id="s10-s" class="tx" style="top:1420px;font:700 44px 'Open Sans'">Semoga bermanfaat.</div>""", "sh grid")
s.rise("#s10-q", w(10, "mau")); typing(w(10, "mau"))
s.tw("#s10-photo", {"opacity": 0, "rotation": -8, "scale": 0.6}, {"opacity": 1, "rotation": 0, "scale": 1}, w(10, "oh"), 0.5, "back.out(2)")
s.rise("#s10-n", w(10, "oh") + 0.3); s.rise("#s10-h", w(10, "oh") + 0.4)
s.rise("#s10-cta", w(10, "tulis")); sfx(w(10, "tulis"), "notification.mp3", 0.3)
s.rise("#s10-s", w(10, "semoga")); typing(w(10, "semoga"), 0.5)
s.write(); S.append(s)

write_root(S)

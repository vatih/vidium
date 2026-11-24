"""Episode 12 "Sekali Bikin, Dijual Berkali-kali" (Bedah Strategi, Reels 9:16).

One canvas, one camera (engine in tools/board.py, from episode 10). Top row: hook (P1), physical product cost stairs
(P2), digital product cost spike-then-flat (P3). Middle row: real example (P4), not all equally zero (P5), the price
(P6). Bottom row: the key (P7), options for business owners (P8), how to start (P9). In block 10 the camera pulls back
over P2+P3 as "two machines", then lands on the closing card (P10).

Photos are web images turned into cutout stickers (assets/images/st, sources in assets/SUMBER.md).

  python tools/assemble.py   (VO 1.2x + tools/timing.json)
  python tools/build.py      (index.html + compositions/board.html)
"""
from board import *  # noqa: F401,F403


# ------------------------------------------------------------------ helpers
def sticker(sid, name, x, y, wpx, rot=0):
    return div(sid, x, y, f'<img src="assets/images/st/{name}.png" alt="" />', "stk", f"width:{wpx}px;rotate:{rot}deg")


def slap(sel, t, snd=True):
    tw(sel, {"scale": 1.35, "opacity": 0, "rotation": 8, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "rotation": 0}, t, 0.4, "back.out(1.8)")
    if snd:
        sfx(t, "pop.mp3", 0.3)


def pulse(sel, t, s=1.08):
    JS.append(f'tl.to({json.dumps(sel)}, {{"scale": {s}, "duration": 0.2, "yoyo": true, "repeat": 1, "ease": "sine.inOut"}}, {round(t, 3)});')


def ico(iid, name, x, y, size):
    return div(iid, x, y, icon(name, size), "ic")


def axes(sid, x0, y0, x1, y1):
    """L-shaped graph axes (y axis up from (x0, y0) to y1, x axis right to x1)."""
    return svg(f'<polyline points="{x0},{y1} {x0},{y0} {x1},{y0}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity=".7"/>'
               + f'<path d="M{x1 - 24} {y0 - 16} L{x1} {y0} L{x1 - 24} {y0 + 16}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" opacity=".7"/>', sid)


def wipe(sel, t, n=10, dur=0.4):
    tw(sel, {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, t, dur, f"steps({n})")


def row_arrow(lid, x0, x1, y, t, color=INK):
    out = pline([(x0, y), (x1, y)], color, 9, lid) + pline([(x1 - 26, y - 20), (x1, y), (x1 - 26, y + 20)], color, 9, lid + "h")
    draw(lid, t, 0.25); draw(lid + "h", t + 0.2, 0.12)
    return out


PX = {"p1": (0, 0), "p2": (1400, 0), "p3": (2800, 0),
      "p4": (0, 2500), "p5": (1400, 2500), "p6": (2800, 2500),
      "p7": (0, 4900), "p8": (1400, 4900), "p9": (2800, 4900),
      "p10": (1400, 7300)}

# ================================================================== P1 hook
p1 = (div("p1-h", 90, 190, "Jual <b>100</b> kotak kue..", "hd", "font-size:88px;width:900px")
      + sticker("p1-k0", "cakebox", 80, 340, 250, -6)
      + sticker("p1-k1", "cakebox", 330, 360, 250, 3)
      + sticker("p1-k2", "cakebox", 580, 340, 250, -2)
      + div("p1-x", 850, 450, "×100", "lab", f"font-size:52px;background:{YELLOW}")
      + vstack("p1-v", 90, 700, [("p1-v0", "+ bahan", w(1, "bahan"), PAPER),
                                 ("p1-v1", "+ kemasan", w(1, "kemasan"), PAPER),
                                 ("p1-v2", "+ ongkir", w(1, "ongkir"), PAPER)], gap=20, width=420, size=44)
      + sticker("p1-fl", "flour", 520, 660, 330, 0)
      + sticker("p1-sc", "scooter", 720, 880, 280, 4)
      + div("p1-nb", 90, 1060, "semuanya <b>ikut nambah</b>", "tag", f"font-size:40px;background:{RED}")
      + divider_h("p1-div", 1220, w(1, "tapi") - 0.2)
      + sticker("p1-lp", "laptop", 70, 1290, 470, -3)
      + div("p1-c10", 600, 1300, "10", "big")
      + div("p1-c1k", 600, 1300, "10.000", "big")
      + div("p1-pb", 610, 1430, "pembeli", "note3")
      + div("p1-sk", 600, 1490, "bikinnya cukup<br/><b>sekali</b>", "lab", "font-size:40px")
      + div("p1-mc", 90, 1660, "MARGINAL COST", "hd", f"font-size:104px;width:920px;color:{RUST}"))
type_in("#p1-h", w(1, "jual"))
slap("#p1-k0", w(1, "seratus")); slap("#p1-k1", w(1, "kotak")); slap("#p1-k2", w(1, "kue"), False)
pop("#p1-x", w(1, "seratus", 2), 0.4, 2.4); key(w(1, "seratus", 2))
slap("#p1-fl", w(1, "bahan") + 0.15, False)
slap("#p1-sc", w(1, "ongkir") + 0.15, False)
type_in("#p1-nb", w(1, "semuanya"), box=True)
slap("#p1-lp", w(1, "jenis"))
pop("#p1-c10", w(1, "sepuluh"), 0.35, 2.4); key(w(1, "sepuluh"))
to("#p1-c10", {"opacity": 0}, w(1, "ribu") - 0.05, 0.1, "none")
pop("#p1-c1k", w(1, "ribu"), 0.4, 2.4); key(w(1, "ribu")); sfx(w(1, "ribu"), "cha-ching-cut.mp3", 0.2)
fade("#p1-pb", w(1, "sepuluh") + 0.1, 0.2)
type_in("#p1-sk", w(1, "bikinnya"), box=True)
pulse("#p1-lp", w(1, "sekali"))
type_in("#p1-mc", w(1, "marginal"))
panel("p1", *PX["p1"], p1)

# ================================================================== P2 physical: cost stairs
GX, GY = 120, 1340
STEPS = [(GX + 110 * k, GY - 80 * k) for k in range(8)]


def step_pts(k):
    (xa, ya), xb = STEPS[k], STEPS[k][0] + 110
    return [(xa, ya), (xb, ya), (xb, ya - 80)]


STEP_T = [w(2, "pesanan"), w(2, "bahan"), w(2, "tenaga"), w(2, "kurir"), w(2, "makin"), w(2, "makin", 2), w(2, "harus")]
STEP_LBL = ["pesanan baru", "+ bahan", "+ tenaga", "+ kurir"]
p2 = (div("p2-h", 90, 190, "Marginal cost..", "hd", "font-size:92px;width:900px")
      + div("p2-d", 90, 330, "biaya tambahan buat <b>1 unit lagi</b>", "lab", "font-size:48px")
      + div("p2-f", 90, 480, "produk fisik", "tag", f"background:{ORANGE}")
      + div("p2-nol", 470, 470, "ngga pernah nol", "stamp", f"font-size:52px;color:{RED};border-color:{RED}")
      + axes("p2-ax", 110, 1350, 990, 640)
      + div("p2-yl", 130, 640, "biaya", "note3")
      + div("p2-xl", 700, 1370, "jumlah terjual", "note3")
      + svg("".join(pline(step_pts(k), ORANGE, 14, f"p2-s{k}") for k in range(7)), "p2-g")
      + "".join(div(f"p2-t{k}", STEPS[k][0] + 130, STEPS[k][1] - 70, STEP_LBL[k], "tag", "font-size:30px") for k in range(4))
      + div("p2-br", 90, 1480, "Tumbuhnya jadi <b>berat</b>..", "lab", "font-size:50px")
      + div("p2-np", 90, 1620, "tiap langkah maju.. biayanya <b>ikut nempel</b>", "tag", "font-size:36px")
      + sticker("p2-pc", "parcel", 760, 1420, 230, 5))
type_in("#p2-h", w(2, "marginal"))
type_in("#p2-d", w(2, "biaya"), box=True)
fade("#p2-f", w(2, "fisik"), 0.2); key(w(2, "fisik"))
stamp("#p2-nol", w(2, "nol"), -4); sfx(w(2, "nol"), "error.mp3", 0.12)
wipe("#p2-ax", w(2, "tiap") - 0.3, 12, 0.4)
fade("#p2-yl, #p2-xl", w(2, "tiap"), 0.3)
for k in range(7):
    draw(f"p2-s{k}", STEP_T[k], 0.4, "power1.inOut")
    key(STEP_T[k] + 0.3)
    if k < 4:
        pop(f"#p2-t{k}", STEP_T[k] + 0.25, 0.35, 2)
type_in("#p2-br", w(2, "tumbuhnya"), box=True)
slap("#p2-pc", w(2, "langkah"))
type_in("#p2-np", w(2, "biayanya"), box=True)
panel("p2", *PX["p2"], p2)

# ================================================================== P3 digital: spike, then flat
DY = 1340
D1 = [(120, DY), (170, DY), (220, 880)]
D2 = [(220, 880), (270, DY - 30)]
D3 = [(270, DY - 30), (960, DY - 30)]
DOCS = ["file-mp4", "file-pdf", "file-text", "file", "file-pdf", "file-text"]
p3 = (div("p3-h", 90, 190, "Produk <b>digital</b>", "hd", "font-size:92px;width:900px")
      + vstack("p3-v", 90, 330, [("p3-v0", "Video kelas", w(3, "video"), PAPER),
                                 ("p3-v1", "E-book", w(3, "e-book"), PAPER),
                                 ("p3-v2", "Template", w(3, "template"), PAPER),
                                 ("p3-v3", "Rekaman pertunjukan", w(3, "rekaman"), PAPER)], gap=14, width=560, size=38)
      + sticker("p3-lp", "laptop", 600, 380, 400, 3)
      + axes("p3-ax", 110, 1350, 990, 800)
      + div("p3-yl", 130, 800, "biaya", "note3")
      + div("p3-xl", 700, 1370, "jumlah terjual", "note3")
      + svg(pline(D1, GREEN, 14, "p3-d1") + pline(D2, GREEN, 14, "p3-d2") + pline(D3, GREEN, 14, "p3-d3"), "p3-g")
      + div("p3-bk", 250, 860, "biaya di depan.. <b>waktu bikin</b>", "tag", "font-size:32px")
      + div("p3-sl", 470, 1140, "+1 salinan", "tag", f"font-size:32px;background:{GREEN}")
      + div("p3-hn", 520, 1000, "hampir nol", "stamp", f"font-size:56px;color:{GREEN};border-color:{GREEN}")
      + div("p3-pt", 90, 1440, "paling.. <b>potongan platform</b> + biaya bayar", "tag", "font-size:32px")
      + "".join(ico(f"p3-f{k}", DOCS[k], 90 + k * 78, 1600, 70) for k in range(6))
      + div("p3-mb", 90, 1700, "bisa <b>membesar</b>", "lab", "font-size:44px")
      + ico("p3-fac", "factory", 640, 1520, 240)
      + svg(f'<path id="p3-x" d="M650 1530 L890 1770 M890 1530 L650 1770" stroke="{RED}" stroke-width="18" stroke-linecap="round" fill="none"/>', "p3-xs"))
type_in("#p3-h", w(3, "beda"))
slap("#p3-lp", w(3, "digital"))
wipe("#p3-ax", w(3, "biaya") - 0.3, 12, 0.4)
fade("#p3-yl, #p3-xl", w(3, "biaya"), 0.3)
draw("p3-d1", w(3, "terbesarnya"), 0.7, "power2.out")
type_in("#p3-bk", w(3, "waktu"), box=True, sound=False); key(w(3, "waktu"))
draw("p3-d2", w(3, "setelah"), 0.4, "power1.in")
draw("p3-d3", w(3, "pembeli"), 2.6, "none")
type_in("#p3-sl", w(3, "salinan"), box=True, sound=False); key(w(3, "salinan"))
stamp("#p3-hn", w(3, "nol"), -4); sfx(w(3, "nol"), "sparkle.mp3", 0.16); key(w(3, "nol"))
type_in("#p3-pt", w(3, "paling"), box=True)
for k in range(6):
    pop(f"#p3-f{k}", w(3, "membesar") + k * 0.1, 0.3, 2.4); key(w(3, "membesar") + k * 0.1)
pop("#p3-mb", w(3, "membesar") + 0.3, 0.4, 2)
fade("#p3-fac", w(3, "pabrik") - 0.3, 0.25)
wipe("#p3-xs", w(3, "baru") - 0.1, 6, 0.3); sfx(w(3, "baru"), "error.mp3", 0.12)
panel("p3", *PX["p3"], p3)

# ================================================================== P4 real example
ROWS4 = [(760, "mic", "Stand-up", "Unduhan", w(4, "pertunjukan"), w(4, "unduhan")),
         (1010, "notebook", "Kelas nulis", "Kelas online", w(4, "kelas"), w(4, "online")),
         (1260, "laptop", "YouTube", "Membership", w(4, "sekarang"), w(4, "membership"))]
p4 = (div("p4-src", 90, 190, "Raditya Dika.. <b>di sebuah podcast</b>", "tag", "font-size:40px")
      + div("p4-h", 90, 300, "Tiap hal yang dikerjain..", "hd", "font-size:76px;width:900px")
      + div("p4-t", 90, 470, "punya <b>turunan digital</b>", "lab", f"font-size:52px;background:{YELLOW}"))
for k, (y, st, a, b, ta, tb) in enumerate(ROWS4):
    p4 += sticker(f"p4-s{k}", st, 80 if st == "mic" else 70, {"mic": y - 50, "notebook": y + 10, "laptop": y + 20}[st], {"mic": 110, "notebook": 150, "laptop": 160}[st], -4)
    p4 += div(f"p4-a{k}", 240, y + 20, a, "lab", "font-size:40px")
    p4 += svg(row_arrow(f"p4-r{k}", 560, 640, y + 62, tb - 0.35), f"p4-rs{k}")
    p4 += div(f"p4-b{k}", 660, y + 20, b, "lab", f"font-size:40px;background:{SOFTGREEN}")
    slap(f"#p4-s{k}", ta, False)
    pop(f"#p4-a{k}", ta + 0.1, 0.4, 2); key(ta + 0.1)
    pop(f"#p4-b{k}", tb, 0.4, 2); key(tb)
p4 += (div("p4-pd", 90, 1520, "hasilnya.. kata dia sendiri", "tag", "font-size:38px")
       + div("p4-gb", 90, 1630, "GEDE BANGET", "stamp", f"font-size:96px;color:{GREEN};border-color:{GREEN}"))
type_in("#p4-src", w(4, "raditya"), box=True)
type_in("#p4-h", w(4, "tiap"))
type_in("#p4-t", w(4, "turunan"), box=True)
type_in("#p4-pd", w(4, "hasilnya"), box=True)
stamp("#p4-gb", w(4, "gede"), -4); sfx(w(4, "gede"), "cha-ching-cut.mp3", 0.24)
panel("p4", *PX["p4"], p4, "Insight Berkelas (YouTube), obrolan dengan Raditya Dika")

# ================================================================== P5 not all equally zero
AXY = 880
p5 = (div("p5-h", 90, 190, "Ngga semua<br/><b>sama nolnya</b>", "hd", "font-size:84px;width:900px")
      + div("p5-ax-l", 90, 410, "seberapa banyak <b>nuker waktu kita</b>", "tag", "font-size:34px")
      + svg(pline([(110, AXY), (960, AXY)], INK, 9, "p5-ax") + pline([(934, AXY - 20), (960, AXY), (934, AXY + 20)], INK, 9, "p5-axh"), "p5-axs")
      + div("p5-lo", 110, AXY + 30, "hampir nol", "note3")
      + div("p5-hi", 830, AXY + 30, "banyak", "note3")
      + div("p5-pin0", 160, AXY - 30, "", "pin")
      + div("p5-pin1", 780, AXY - 30, "", "pin")
      + div("p5-pin2", 470, AXY - 30, "", "pin")
      + div("p5-c0", 90, 980, "Rekaman<br/><span>sekali jadi.. dijual terus</span>", "card3", "width:440px")
      + div("p5-c1", 560, 980, "Kelas tanya jawab<br/><span>tetap nuker waktu</span>", "card3", "width:430px")
      + div("p5-c2", 330, 560, "Membership<br/><span>konten rutin</span>", "card3", "width:420px")
      + "".join(ico(f"p5-ck{k}", "clock", 580 + k * 90, 1190, 76) for k in range(3))
      + div("p5-gp", 560, 1300, "lebih <b>gampang dibesarin</b>", "tag", "font-size:30px")
      + div("p5-mo", 90, 1420, "pemasukan.. <b>tiap bulan</b>", "lab", f"font-size:44px;background:{SOFTGREEN}")
      + svg(f'<line x1="110" y1="1760" x2="970" y2="1760" stroke="{INK}" stroke-width="6" opacity=".6"/>', "p5-base")
      + "".join(div(f"p5-bar{k}", 140 + k * 140, 1760 - (120 + k * 30), "", "bar", f"height:{120 + k * 30}px") for k in range(6)))
type_in("#p5-h", w(5, "tapi"))
type_in("#p5-ax-l", w(5, "produk"), box=True)
draw("p5-ax", w(5, "digital") - 0.1, 0.5); draw("p5-axh", w(5, "digital") + 0.35, 0.15)
fade("#p5-lo, #p5-hi", w(5, "sama"), 0.3)
drop("#p5-pin0", w(5, "rekaman")); key(w(5, "rekaman"))
pop("#p5-c0", w(5, "rekaman") + 0.2, 0.4, 2)
drop("#p5-pin1", w(5, "kelas")); key(w(5, "kelas"))
pop("#p5-c1", w(5, "kelas") + 0.2, 0.4, 2)
for k in range(3):
    pop(f"#p5-ck{k}", w(5, "nuker") + k * 0.15, 0.3, 2.4); key(w(5, "nuker") + k * 0.15)
type_in("#p5-gp", w(5, "gampang"), box=True, sound=False)
drop("#p5-pin2", w(5, "membership")); key(w(5, "membership"))
pop("#p5-c2", w(5, "membership") + 0.2, 0.4, 2)
fade("#p5-base", w(5, "kontennya"), 0.3)
type_in("#p5-mo", w(5, "pemasukannya"), box=True)
for k in range(6):
    grow_y(f"#p5-bar{k}", w(5, "datang") + k * 0.12, 0.35); key(w(5, "datang") + k * 0.12)
panel("p5", *PX["p5"], p5)

# ================================================================== P6 the price
p6 = (div("p6-h", 90, 190, "Tentu ada <b>harganya</b>", "hd", "font-size:88px;width:900px")
      # 1 upfront cost
      + div("p6-n1", 90, 400, "1", "num")
      + div("p6-1a", 240, 405, "Biaya di depan <b>nyata</b>", "lab", "font-size:46px")
      + ico("p6-cal", "calendar", 250, 530, 110)
      + div("p6-1b", 380, 555, "berminggu-minggu bikin..", "tag", "font-size:34px")
      + div("p6-1c", 300, 670, "belum tentu laku", "stamp", f"font-size:52px;color:{RED};border-color:{RED}")
      # 2 piracy
      + div("p6-n2", 90, 860, "2", "num")
      + div("p6-2a", 240, 865, "Gampang disalin..", "lab", "font-size:46px")
      + "".join(ico(f"p6-d{k}", "file-pdf", 250 + k * 95, 990, 84) for k in range(6))
      + div("p6-2b", 560, 1090, "dibajak", "stamp", f"font-size:60px;color:{RED};border-color:{RED}")
      # 3 crowded market
      + div("p6-n3", 90, 1260, "3", "num")
      + div("p6-3a", 240, 1265, "Siapa pun <b>bisa bikin</b>", "lab", "font-size:46px")
      + "".join(div(f"p6-p{k}", 250 + k * 145, 1390, ["e-book", "kelas", "video", "e-book", "kelas"][k], "prod") for k in range(5))
      + div("p6-3b", 470, 1470, "pasarnya rame", "stamp", f"font-size:52px;color:{RED};border-color:{RED}")
      + div("p6-3c", 90, 1640, "belum dipercaya.. <b>susah dilirik</b>", "tag", "font-size:40px"))
type_in("#p6-h", w(6, "tentu"))
pop("#p6-n1", w(6, "pertama"), 0.4, 2.4); key(w(6, "pertama"))
type_in("#p6-1a", w(6, "biaya"), box=True)
pop("#p6-cal", w(6, "berminggu-minggu"), 0.35, 2); key(w(6, "berminggu-minggu"))
type_in("#p6-1b", w(6, "berminggu-minggu") + 0.1, box=True, sound=False)
stamp("#p6-1c", w(6, "belum"), -4); sfx(w(6, "belum"), "error.mp3", 0.12)
pop("#p6-n2", w(6, "kedua"), 0.4, 2.4); key(w(6, "kedua"))
type_in("#p6-2a", w(6, "gampang"), box=True)
for k in range(6):
    pop(f"#p6-d{k}", w(6, "disalin") + k * 0.12, 0.3, 2.4); key(w(6, "disalin") + k * 0.12)
stamp("#p6-2b", w(6, "dibajak"), -6); sfx(w(6, "dibajak"), "error.mp3", 0.14)
pop("#p6-n3", w(6, "ketiga"), 0.4, 2.4); key(w(6, "ketiga"))
type_in("#p6-3a", w(6, "siapa"), box=True)
for k in range(5):
    pop(f"#p6-p{k}", w(6, "bikin", 2) + k * 0.1, 0.3, 2.2); key(w(6, "bikin", 2) + k * 0.1)
stamp("#p6-3b", w(6, "pasarnya"), -4); sfx(w(6, "pasarnya"), "error.mp3", 0.12)
type_in("#p6-3c", w(6, "produk"), box=True)
panel("p6", *PX["p6"], p6)

# ================================================================== P7 the key: skill
COIN0 = [w(7, "nilai"), w(7, "nilai") + 0.15]
COIN1 = [w(7, "besar") + k * 0.15 for k in range(4)]
FAN = [(560, 1240), (560, 1360), (560, 1480), (560, 1600)]
p7 = (div("p7-h", 90, 190, "Kuncinya..", "hd", "font-size:92px;width:900px")
      + div("p7-fm", 90, 330, "<s>formatnya</s>", "lab", "font-size:46px;background:#e6e0d4")
      + div("p7-kh", 400, 320, "keahlian yang <b>dihargai</b>", "lab", f"font-size:46px;background:{YELLOW}")
      + svg(f'<g id="p7-sc">'
            f'<line x1="540" y1="1050" x2="540" y2="720" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
            f'<line x1="430" y1="1050" x2="650" y2="1050" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
            f'<line x1="240" y1="720" x2="840" y2="720" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
            f'<circle cx="540" cy="720" r="18" fill="{RUST}" stroke="{INK}" stroke-width="6"/>'
            + "".join(f'<line x1="{x}" y1="720" x2="{x + d}" y2="900" stroke="{INK}" stroke-width="5"/>' for x in (240, 840) for d in (-90, 90))
            + "".join(f'<path d="M{x - 110} 900 Q{x} 970 {x + 110} 900 Z" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>' for x in (240, 840))
            + '</g>'
            + "".join(f'<ellipse id="p7-co{k}" cx="840" cy="{890 - k * 22}" rx="66" ry="16" fill="{YELLOW}" stroke="{INK}" stroke-width="5"/>' for k in range(6)), "p7-scs")
      + div("p7-sk", 120, 818, "keahlian", "lab", "font-size:40px")
      + div("p7-ul", 90, 1080, "Uang itu.. <b>alat tukar nilai</b>", "tag", "font-size:38px")
      + div("p7-1", 90, 1380, "1 keahlian", "lab", f"font-size:46px;background:{YELLOW}")
      + svg("".join(pline([(380, 1420), (x - 10, y + 40)], INK, 7, f"p7-a{k}") for k, (x, y) in enumerate(FAN)), "p7-as")
      + "".join(div(f"p7-x{k}", x, y, "ditukar", "lab", f"font-size:36px;background:{SOFTGREEN}") for k, (x, y) in enumerate(FAN))
      + div("p7-bk", 800, 1420, "berkali-<br/>kali", "note3", "font-size:40px;font-weight:800")
      + div("p7-th", 90, 1720, "tanpa harus hadir", "stamp", f"font-size:60px;color:{GREEN};border-color:{GREEN}"))
type_in("#p7-h", w(7, "kuncinya"))
pop("#p7-fm", w(7, "formatnya"), 0.4, 2); key(w(7, "formatnya"))
type_in("#p7-kh", w(7, "keahlian"), box=True)
fade("#p7-scs", w(7, "uang") - 0.3, 0.3)
pop("#p7-sk", w(7, "uang") - 0.1, 0.35, 2)
type_in("#p7-ul", w(7, "uang"), box=True)
for k, t in enumerate(COIN0 + COIN1):
    drop(f"#p7-co{k}", t); key(t)
pulse("#p7-sk", w(7, "jago"), 1.2)
pop("#p7-1", w(7, "satu", 2), 0.4, 2); key(w(7, "satu", 2))
for k in range(4):
    t = w(7, "ditukar", 2) + k * 0.18
    draw(f"p7-a{k}", t, 0.2); pop(f"#p7-x{k}", t + 0.15, 0.3, 2.2); key(t + 0.15)
fade("#p7-bk", w(7, "berkali-kali"), 0.3)
stamp("#p7-th", w(7, "tanpa"), -4); key(w(7, "tanpa"))
panel("p7", *PX["p7"], p7)

# ================================================================== P8 options for business owners
ROWS8 = [(560, "dish", "Katering", "Kelas resep", w(8, "usaha", 2), w(8, "kelas")),
         (800, "shop", "Toko bahan kue", "Kelas baking", w(8, "toko"), w(8, "baking")),
         (1040, "suitcase", "Konsultan", "Template", w(8, "konsultan"), w(8, "template"))]
p8 = (div("p8-h", 90, 190, "Coba liat lagi..", "hd", "font-size:88px;width:900px")
      + div("p8-s", 90, 320, "yang tiap hari <b>udah dikerjain</b>", "tag", "font-size:40px"))
for k, (y, ic, a, b, ta, tb) in enumerate(ROWS8):
    p8 += ico(f"p8-i{k}", ic, 80, y, 110)
    p8 += div(f"p8-a{k}", 210, y + 12, a, "lab", "font-size:38px")
    p8 += svg(row_arrow(f"p8-r{k}", 610, 680, y + 55, tb - 0.35), f"p8-rs{k}")
    p8 += div(f"p8-b{k}", 700, y + 12, b, "lab", f"font-size:36px;background:{SOFTGREEN}")
    pop(f"#p8-i{k}", ta, 0.35, 2)
    pop(f"#p8-a{k}", ta + 0.1, 0.4, 2); key(ta + 0.1)
    pop(f"#p8-b{k}", tb, 0.4, 2); key(tb)
p8 += (div("p8-l1", 90, 1300, "Produk utama.. <b>tetap jalan</b>", "layer", f"background:{ORANGE}")
       + div("p8-l2", 90, 1430, "+ turunan digital", "layer", f"background:{GREEN}")
       + div("p8-pt", 90, 1580, "pemasukan <b>tambahan</b>", "lab", f"font-size:48px;background:{YELLOW}")
       + div("p8-nn", 90, 1710, "biayanya <b>ngga ikut nambah</b>", "tag", "font-size:38px"))
type_in("#p8-h", w(8, "coba"))
type_in("#p8-s", w(8, "tiap"), box=True)
grow_x("#p8-l1", w(8, "produk"), 0.5); key(w(8, "produk"))
grow_x("#p8-l2", w(8, "turunan"), 0.5); key(w(8, "turunan"))
pop("#p8-pt", w(8, "pemasukan"), 0.4, 2); sfx(w(8, "pemasukan"), "cha-ching-cut.mp3", 0.2)
type_in("#p8-nn", w(8, "biayanya"), box=True)
panel("p8", *PX["p8"], p8)

# ================================================================== P9 how to start
SHELF = [(150, "e-book"), (430, "kelas"), (710, "template")]
p9 = (div("p9-h", 90, 190, "Mulai <b>kecil</b>", "hd", "font-size:92px;width:900px")
      + div("p9-m", 90, 320, "ngga harus mahal", "tag", "font-size:36px")
      + div("p9-q0", 90, 450, "caranya gimana?", "bub3")
      + div("p9-q1", 150, 560, "bisa diajarin?", "bub3")
      + div("p9-q2", 90, 670, "resepnya apa?", "bub3")
      + svg(row_arrow("p9-ar", 520, 610, 610, w(9, "bikin") - 0.3), "p9-ars")
      + sticker("p9-nb", "notebook", 630, 460, 330, 4)
      + div("p9-pk", 660, 740, "1 produk kecil", "lab", f"font-size:38px;background:{YELLOW}")
      + div("p9-ab", 90, 900, "ada yang beli?", "lab", "font-size:48px")
      + div("p9-ok", 480, 880, "✓", "okc")
      + div("p9-pb", 660, 905, "perbaiki", "tag", f"font-size:38px;background:{GREEN}")
      + div("p9-et", 90, 1120, "tambah <b>etalasenya</b> pelan-pelan", "lab", "font-size:46px")
      + "".join(div(f"p9-p{k}", x, 1300, lbl, "prod", "width:220px;height:260px;font-size:38px") for k, (x, lbl) in enumerate(SHELF))
      + svg(f'<line x1="110" y1="1575" x2="970" y2="1575" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>'
            f'<line x1="170" y1="1575" x2="170" y2="1700" stroke="{INK}" stroke-width="10"/><line x1="910" y1="1575" x2="910" y2="1700" stroke="{INK}" stroke-width="10"/>', "p9-sh"))
type_in("#p9-h", w(9, "mulainya"))
type_in("#p9-m", w(9, "ngga"), box=True, sound=False); key(w(9, "mahal"))
for k, word in enumerate(("pertanyaan", "sering", "pelanggan")):
    pop(f"#p9-q{k}", w(9, word), 0.35, 2); sfx(w(9, word), "notification.mp3", 0.18)
slap("#p9-nb", w(9, "produk"))
pop("#p9-pk", w(9, "kecil"), 0.4, 2); key(w(9, "kecil"))
pop("#p9-ab", w(9, "liat"), 0.4, 2); key(w(9, "liat"))
pop("#p9-ok", w(9, "ada", 2), 0.4, 2.6); sfx(w(9, "ada", 2), "ui-action-complete.mp3", 0.26)
pop("#p9-pb", w(9, "perbaiki"), 0.4, 2); key(w(9, "perbaiki"))
fade("#p9-sh", w(9, "terus", 2) - 0.2, 0.3)
type_in("#p9-et", w(9, "tambah"), box=True)
for k in range(3):
    drop(f"#p9-p{k}", w(9, "etalasenya") + k * 0.3); key(w(9, "etalasenya") + k * 0.3)
panel("p9", *PX["p9"], p9)

# ================================================================== P10 closing
p10 = (div("p10-cp", 90, 260, "Coba pikirin..", "tag", "font-size:40px")
       + div("p10-q", 140, 400, "Usahamu bisa punya<br/><b>turunan digital</b> apa?", "qcard")
       + sticker("p10-lp", "laptop", 300, 860, 480, -3)
       + div("p10-ph", 110, 1250, '<img src="assets/images/vatih-foto.jpg" alt="" />', "photo")
       + div("p10-end", 540, 1340, "Terima kasih<br/>udah nonton.", "hd", "font-size:66px;width:460px"))
type_in("#p10-cp", w(10, "coba"), box=True, sound=False)
type_in("#p10-q", w(10, "usahamu"), box=True)
slap("#p10-lp", w(10, "digital"))
pop("#p10-ph", w(10, "terima") - 0.2, 0.45, 1.8)
type_in("#p10-end", w(10, "terima"))
panel("p10", *PX["p10"], p10)

# ================================================================== block 10 overview HUD: two machines (P2 + P3)
OV_S = 0.40
OV_C = (2640, 960)
HUD.append(div("ov-ms", 90, 170, "Menurut saya..", "tag", "font-size:38px"))
HUD.append(div("ov-t", 90, 260, "Usaha yang tahan lama punya <b>dua mesin</b>", "hq", "width:900px;font-size:48px"))
HUD.append(div("ov-a", 44, 1400, "kerja <b>tiap hari</b>", "hq", f"width:432px;font-size:38px;background:{ORANGE}"))
HUD.append(div("ov-b", 604, 1400, "tetap jalan.. <b>walau ngga kerja</b>", "hq", f"width:432px;font-size:38px;background:{SOFTGREEN}"))
type_in("#ov-ms", w(10, "menurut"), box=True, sound=False)
type_in("#ov-t", w(10, "usaha"), box=True)
type_in("#ov-a", w(10, "satu"), box=True)
type_in("#ov-b", w(10, "satu", 2), box=True)
to("#ov-ms, #ov-t, #ov-a, #ov-b", {"opacity": 0}, w(10, "coba") - 0.55, 0.3, "power1.in")

HUD.append('<div id="hud-tag" class="rubrik">BEDAH STRATEGI</div>')
pop("#hud-tag", 0.05, 0.4, 2)
to("#hud-tag", {"opacity": 0}, 2.2, 0.4, "power1.in")
to("#p4, #p5, #p6", {"opacity": 0.12}, ls(10) - 0.5, 0.8, "power1.inOut")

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
move(ls(10) - 0.5, (OV_C[0], OV_C[1], math.log(OV_S)), 2.0, 0, "power2.inOut")
move(w(10, "coba") - 0.5, fit("p10"), 1.6, -0.3, "power2.inOut")

# ================================================================== write
write(f"""
.src {{ right: 50px; bottom: 30px; z-index: 50; padding: 2px 12px; border-radius: 10px; background: rgba(253,249,218,.92); font: 600 24px "Open Sans"; color: rgba(43,33,24,.6); }}
.src b {{ font-weight: 800; color: rgba(43,33,24,.75); }}
.stk img {{ display: block; width: 100%; filter: drop-shadow(10px 12px 0 rgba(43,33,24,.18)); }}
.ic img {{ display: block; }}
.num {{ width: 120px; height: 120px; border-radius: 30px; background: {RUST}; color: #fff; border: 7px solid {INK}; font: 900 80px/104px "Rubik"; text-align: center;
  box-shadow: 8px 8px 0 rgba(43,33,24,.18); }}
.big {{ font: 900 120px/1 "Rubik"; color: {GREEN}; letter-spacing: -.03em; }}
.note3 {{ font: 700 30px "Open Sans"; color: rgba(43,33,24,.6); white-space: nowrap; }}
.lab s, .tag s {{ text-decoration-thickness: 5px; }}
.card3 {{ padding: 20px 28px; border: 6px solid {INK}; border-radius: 24px; background: #fff; font: 800 42px/1.15 "Rubik"; box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
.card3 span {{ font: 600 30px/1.3 "Open Sans"; color: rgba(43,33,24,.75); }}
.pin {{ width: 60px; height: 60px; margin-left: -30px; border-radius: 50%; background: {RUST}; border: 7px solid {INK}; }}
.bar {{ width: 100px; top: auto; border: 6px solid {INK}; border-radius: 14px 14px 0 0; background: {GREEN}; }}
.prod {{ width: 125px; height: 150px; border: 6px solid {INK}; border-radius: 16px; background: #fff; font: 800 26px/1.1 "Rubik"; display: flex; align-items: flex-end;
  justify-content: center; padding-bottom: 14px; box-shadow: 8px 8px 0 rgba(43,33,24,.14);
  background-image: linear-gradient({SOFTGREEN} 0 45%, transparent 45%); }}
.layer {{ width: 900px; padding: 26px 34px; border: 7px solid {INK}; border-radius: 24px; color: #fff; font: 900 48px "Rubik"; white-space: nowrap; }}
.layer b {{ color: {YELLOW}; }}
.bub3 {{ padding: 18px 28px; border: 6px solid {INK}; border-radius: 28px 28px 28px 6px; background: #fff; font: 800 40px "Rubik"; white-space: nowrap;
  box-shadow: 8px 8px 0 rgba(43,33,24,.12); }}
.qcard {{ width: 800px; padding: 40px 50px; border: 8px solid {INK}; border-radius: 34px; background: {YELLOW}; font: 900 70px/1.05 "Rubik"; rotate: -1.5deg; }}
.qcard b {{ color: {RED}; }}
.photo {{ width: 380px; height: 380px; border-radius: 50%; overflow: hidden; border: 10px solid {INK}; box-shadow: 12px 12px 0 rgba(43,33,24,.16); }}
.photo img {{ width: 100%; height: 100%; object-fit: cover; }}
#ov-a {{ color: #fff; }}
#ov-a b {{ color: {YELLOW}; }}
.okc {{ width: 140px; height: 140px; border-radius: 50%; background: {GREEN}; color: #fff; border: 8px solid {INK}; font: 900 96px/124px "Rubik"; text-align: center;
  box-shadow: 8px 8px 0 rgba(43,33,24,.2); }}
""")

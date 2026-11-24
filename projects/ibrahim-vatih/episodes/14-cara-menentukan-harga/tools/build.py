"""Episode 14 "Cara Menentukan Harga Apa Pun" (Markethink, Reels 9:16).

One canvas, one camera (engine in tools/board.py, from episode 09/11). Four rows of three cards:
  P1 hook (gym)          P2 three pricing mistakes   P3 price is about the buyer
  P4 iced tea (in one)   P5 gym logic                P6 between buyers
  P7 formula + coffee    P8 the hill curve           P9 tiers too close
  P10 the 5x rule        P11 three steps             P12 closing
The thread is a hanging price tag (.pt) that keeps changing.

Photos are web images turned into cutout stickers (assets/images/st, sources in assets/SUMBER.md).

  python tools/assemble.py   (VO 1.2x + tools/timing.json)
  python tools/build.py      (index.html + compositions/board.html)
"""
from board import *  # noqa: F401,F403


# ------------------------------------------------------------------ helpers
def sticker(sid, name, x, y, wpx, rot=0, extra=""):
    return div(sid, x, y, f'<img src="assets/images/st/{name}.png" alt="" style="{extra}" />', "stk", f"width:{wpx}px;rotate:{rot}deg")


def slap(sel, t, snd=True):
    tw(sel, {"scale": 1.35, "opacity": 0, "rotation": 8, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "rotation": 0}, t, 0.4, "back.out(1.8)")
    if snd:
        sfx(t, "pop.mp3", 0.3)


def num(cid, n, t, x=90, y=190):
    pop(f"#{cid}", t, 0.4, 2.4); key(t)
    return div(cid, x, y, str(n), "num")


def htitle(pid, html, t, size=84):
    hid = f"{pid}-h"
    type_in(f"#{hid}", t + 0.15)
    return div(hid, 230, 196, html, "hd", f"font-size:{size}px;width:760px")


def ptag(pid, x, y, html, t, size=44, bg=YELLOW, rot=-4, snd=True, style=""):
    """Hanging price tag (the episode's thread)."""
    pop(f"#{pid}", t, 0.45, 2.2)
    if snd:
        key(t)
    return div(pid, x, y, html, "pt", f"font-size:{size}px;background:{bg};rotate:{rot}deg;{style}")


def strike(lid, x0, x1, y, t):
    out = pline([(x0 + (x1 - x0) * k / 6, y + (8 if k % 2 else -8)) for k in range(7)], RED, 9, lid)
    draw(lid, t, 0.3); sfx(t, "error.mp3", 0.1)
    return out


def xmark(xid, x, y, t, size=110):
    pop(f"#{xid}", t, 0.35, 2.6); sfx(t, "error.mp3", 0.14)
    return div(xid, x, y, f'<svg width="{size}" height="{size}" viewBox="0 0 100 100"><path d="M18 18 L82 82 M82 18 L18 82" stroke="{RED}" '
                          f'stroke-width="17" stroke-linecap="round" fill="none"/></svg>', "", f"width:{size}px;height:{size}px")


def check(cid, x, y, t, size=120, snd="key"):
    pop(f"#{cid}", t, 0.4, 2.6)
    if snd == "key":
        key(t)
    elif snd:
        sfx(t, snd, 0.28)
    return div(cid, x, y, f'<svg width="{size}" height="{size}" viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="{GREEN}" stroke="{INK}" stroke-width="7"/>'
                          f'<path d="M28 52 L44 67 L73 35" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>',
               "", f"width:{size}px;height:{size}px")


def bar(bid, x, y, wpx, hpx, color, label="", lsize=34):
    inner = f'<span class="bl">{label}</span>' if label else ""
    return div(bid, x, y, inner, "bar", f"width:{wpx}px;height:{hpx}px;background:{color}")


def catmull(pts, n=10):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def dots(sid, x0, y0, cols, rows, gap, r, lo_from=None, fill=GREY):
    """Grid of people-dots; dots with index >= lo_from get class .lo (for highlighting)."""
    c = []
    for k in range(cols * rows):
        cx, cy = x0 + (k % cols) * gap, y0 + (k // cols) * gap
        cls = ' class="lo"' if lo_from is not None and k >= lo_from else ""
        c.append(f'<circle{cls} cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="4"/>')
    return svg("".join(c), sid)


def stagger_in(sel, t, each=0.008, dur=0.25):
    JS.append(f'tl.fromTo("{sel}", {{"opacity": 0, "scale": 0, "transformOrigin": "50% 50%"}}, '
              f'{{"opacity": 1, "scale": 1, "duration": {round(dur * ANIM, 3)}, "stagger": {each}, "ease": "back.out(2)"}}, {round(t, 3)});')


def shake(sel, t, rot=5, n=5):
    JS.append(f'tl.to("{sel}", {{"rotation": {rot}, "duration": 0.08, "yoyo": true, "repeat": {n}, "ease": "sine.inOut"}}, {round(t, 3)});')


# ================================================================== panel layout
PX = {"p1": (0, 0), "p2": (1400, 0), "p3": (2800, 0),
      "p4": (0, 2500), "p5": (1400, 2500), "p6": (2800, 2500),
      "p7": (0, 5000), "p8": (1400, 5000), "p9": (2800, 5000),
      "p10": (0, 7500), "p11": (1400, 7500), "p12": (2800, 7500)}

# ---------------------------------------------------------------- P1 hook: the gym that charges most on day one
p1 = (sticker("p1-db", "dumbbell", 90, 250, 560, -8)
      + div("p1-q", 760, 190, "?", "qm")
      + div("p1-h", 90, 640, "Hari pertama..<br/><b>paling mahal</b>", "hd", "font-size:100px;width:900px")
      + ptag("p1-free", 90, 920, "trial <b>gratis</b>", w(1, "gratis"), 52, "#fff", -3)
      + svg(strike("p1-fs", 80, 520, 962, w(1, "tapi")), "p1-fss")
      + div("p1-log", 90, 1080, "logika di baliknya..", "tag", "font-size:40px")
      + div("p1-hr", 90, 1180, "cara nentuin <b>harga apa pun</b>", "lab", f"font-size:52px;background:{YELLOW}")
      + vstack("p1-who", 90, 1400, [("p1-w0", "Alex <b>Hormozi</b>", w(1, "alex"), PAPER),
                                    ("p1-w1", "pengusaha, Amerika", w(1, "pengusaha"), "#fff")], gap=22, size=50))
slap("#p1-db", w(1, "gym"))
type_in("#p1-h", w(1, "paling"))
pop("#p1-q", w(1, "kedengarannya"), 0.45, 2.4); key(w(1, "kedengarannya"))
shake("#p1-q", w(1, "kebalik"), 10, 3)
type_in("#p1-log", w(1, "logika"), box=True)
pop("#p1-hr", w(1, "harga"), 0.45, 2); key(w(1, "harga"))
panel("p1", *PX["p1"], p1, "How to Price Anything, Alex Hormozi (YouTube)")

# ---------------------------------------------------------------- P2 three pricing mistakes
COMP = ["12rb", "15rb", "9rb", "14rb", "10rb"]
p2 = (div("p2-h", 90, 190, "3 kesalahan saat<br/><b>menentukan harga</b>..", "hd", "font-size:84px;width:900px")
      # row 1: competitors' average
      + num("p2-n1", 1, w(2, "pertama"), 90, 470)
      + div("p2-l1", 240, 480, "Ikut rata-rata pesaing", "lab", "font-size:46px")
      + "".join(ptag(f"p2-c{k}", 240 + k * 150, 640, c, w(2, "pesaing") + 0.12 * k, 30, "#fff", (-6, 4, -3, 5, -5)[k], k == 0) for k, c in enumerate(COMP))
      + ptag("p2-avg", 240, 640, "rata-rata <b>12rb</b>", w(2, "rata-rata") + 0.3, 40, YELLOW, -3)
      + div("p2-pas", 650, 652, "barang pasaran", "tag", "font-size:34px")
      + xmark("p2-x1", 880, 470, w(2, "pasaran") + 0.5)
      # row 2: below average, more inside
      + num("p2-n2", 2, w(2, "kedua"), 90, 850)
      + div("p2-l2", 240, 860, "Lebih murah, isi lebih banyak", "lab", "font-size:42px")
      + ptag("p2-m1", 240, 1010, "12rb", w(2, "pasang"), 36, "#fff", -4)
      + svg(arrow_svg(420, 1048, 510, 1048, INK, 8), "p2-ma")
      + ptag("p2-m2", 530, 1010, "<b>10rb</b>", w(2, "bawah"), 36, YELLOW, 3)
      + div("p2-isi", 240, 1120, "+ isi lebih banyak", "tag", "font-size:34px")
      + div("p2-par", 600, 1105, "lebih parah", "stamp", f"font-size:44px;color:{RED};border-color:{RED}")
      + xmark("p2-x2", 880, 990, w(2, "banyak") + 0.3)
      # row 3: cost plus
      + num("p2-n3", 3, w(2, "ketiga"), 90, 1250)
      + div("p2-l3", 240, 1260, "Modal + untung", "lab", "font-size:46px")
      + sticker("p2-calc", "calc", 90, 1420, 420, -6)
      + vstack("p2-cv", 560, 1400, [("p2-k0", "modal <b>Rp10.000</b>", w(2, "sepuluh"), "#fff"),
                                   ("p2-k1", "untung <b>50%</b>", w(2, "lima"), "#fff"),
                                   ("p2-k2", "jual <b>Rp15.000</b>", w(2, "jual"), YELLOW)], gap=20, width=430, size=42)
      + xmark("p2-x3", 880, 1250, w(2, "jual") + 1.0))
type_in("#p2-h", w(2, "tiga"))
for k in range(5):  # each competitor tag slides into the first slot and fades, the average tag pops there
    to(f"#p2-c{k}", {"x": -k * 150, "opacity": 0}, w(2, "rata-rata") - 0.05, 0.35, "power2.in")
to("#p2-avg", {"backgroundColor": "#d8d0bf", "filter": "grayscale(1)"}, w(2, "pasaran"), 0.4)
type_in("#p2-pas", w(2, "pasaran"), box=True, sound=False)
pop("#p2-l1", w(2, "pertama") + 0.15, 0.4, 2)
pop("#p2-l2", w(2, "kedua") + 0.15, 0.4, 2)
tw("#p2-ma", {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, w(2, "bawah") - 0.25, 0.25, "steps(4)")
type_in("#p2-isi", w(2, "isinya"), box=True, sound=False); key(w(2, "isinya"))
stamp("#p2-par", w(2, "parah"), -6); key(w(2, "parah"))
pop("#p2-l3", w(2, "ketiga") + 0.15, 0.4, 2)
slap("#p2-calc", w(2, "modal", 1))
panel("p2", *PX["p2"], p2)

# ---------------------------------------------------------------- P3 price is about the buyer
LIM = 1380
p3 = (div("p3-ok", 90, 190, "Modal + untung", "lab", "font-size:40px")
      + div("p3-md", 470, 196, "paling mendingan", "tag", f"font-size:34px;background:{GREEN}")
      + div("p3-mg", 90, 292, "udah mikirin <b>margin</b>", "tag", "font-size:30px")
      + div("p3-kita", 90, 378, "tapi.. semuanya tentang <b>kita</b>", "tag", f"font-size:34px;background:{RED}")
      + div("p3-h", 90, 480, "Harga itu<br/><b>soal pembeli</b>", "hd", "font-size:96px;width:900px")
      + sticker("p3-calc", "calc", 90, 720, 230, -6)
      + div("p3-a", 360, 750, "yang mau <b>kita minta</b>", "lab", "font-size:46px")
      + svg(strike("p3-as", 350, 840, 782, w(3, "harga", 2) + 0.1), "p3-ass")
      + divider_h("p3-div", 955, w(3, "harga", 2) - 0.3)
      + sticker("p3-wal", "wallet", 90, 1000, 250, 4)
      + div("p3-b", 360, 1040, "yang <b>rela dibayar</b> pembeli", "lab", f"font-size:46px;background:{YELLOW}")
      + svg(f'<line id="p3-axis" x1="250" y1="1720" x2="250" y2="1220" stroke="{INK}" stroke-width="6" opacity=".45"/>', "p3-ax")
      + svg(f'<g id="p3-lim"><polyline points="{wobble_h(110, 990, LIM)}" fill="none" stroke="{RED}" stroke-width="7" stroke-dasharray="28 20"/></g>', "p3-lims")
      + div("p3-ll", 690, LIM - 76, "masih mau beli", "tag", f"font-size:32px;background:{RED}")
      + ptag("p3-mt", 300, 1640, "harga <b>ideal</b>", w(3, "ideal"), 46, YELLOW, -4)
      + div("p3-bu", 460, 1600, "berubah-ubah", "stamp", f"font-size:54px;color:{RUST};border-color:{RUST}"))
pop("#p3-ok", ls(3), 0.4, 2)
type_in("#p3-md", w(3, "mendingan"), box=True, sound=False); sfx(w(3, "mendingan"), "ui-action-complete.mp3", 0.2)
type_in("#p3-mg", w(3, "margin"), box=True, sound=False); key(w(3, "margin"))
type_in("#p3-kita", w(3, "tapi"), box=True, sound=False); key(w(3, "tapi"))
type_in("#p3-h", w(3, "padahal"))
slap("#p3-calc", w(3, "minta") - 0.6, False)
pop("#p3-a", w(3, "minta") - 0.4, 0.4, 2); key(w(3, "minta") - 0.4)
slap("#p3-wal", w(3, "rela"))
pop("#p3-b", w(3, "rela") + 0.2, 0.45, 2); key(w(3, "rela") + 0.2)
fade("#p3-ax", w(3, "ideal") - 0.2, 0.3)
to("#p3-mt", {"y": -(1640 - LIM) - 40}, w(3, "tertinggi"), 0.9, "power2.out"); sfx(w(3, "tertinggi"), "cha-ching-cut.mp3", 0.18)
tw("#p3-lims", {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, w(3, "masih") - 0.1, 0.5, "steps(16)")
type_in("#p3-ll", w(3, "masih"), box=True, sound=False)
JS.append(f'tl.to("#p3-lim, #p3-ll, #p3-mt", {{"y": "+=34", "duration": 0.22, "yoyo": true, "repeat": 5, "ease": "sine.inOut"}}, {w(3, "berubah-ubah")});')
stamp("#p3-bu", w(3, "berubah-ubah") + 0.2, -5); key(w(3, "berubah-ubah") + 0.2)
panel("p3", *PX["p3"], p3)

# ---------------------------------------------------------------- P4 value changes within one buyer (iced tea)
GX = [110, 345, 580, 815]
BH = [270, 170, 80]
BASE = 960
p4 = (num("p4-n", 1, ls(4)) + htitle("p4", "Berubah di dalam<br/><b>satu pembeli</b>", ls(4))
      + sticker("p4-sh", "shoe", 80, 420, 330, -6)
      + div("p4-haus", 460, 470, "haus <b>banget</b>", "lab", "font-size:52px")
      + div("p4-rb", 600, 600, "rela bayar", "tag", "font-size:32px")
      + "".join(bar(f"p4-b{k}", GX[k] + 20, BASE - BH[k], 140, BH[k], (ORANGE, YELLOW, "#f0d98a")[k]) for k in range(3))
      + "".join(sticker(f"p4-g{k}", "esteh", GX[k] + 25, 975, 130, (-3, 2, -2, 3)[k]) for k in range(4))
      + xmark("p4-x", GX[3] + 25, 820, w(4, "dibayar"), 130)
      + div("p4-ht", 90, 1270, "haus", "tag", "font-size:36px")
      + div("p4-hb", 230, 1270, '<div id="p4-hf" class="hfill"></div>', "hbar")
      + vstack("p4-v", 90, 1430, [("p4-v0", "es tehnya <b>sama</b>", w(4, "es", 2), "#fff"),
                                  ("p4-v1", "<b>kebutuhannya</b> yang berubah", w(4, "kebutuhan", 2), "#fff"),
                                  ("p4-v2", "paling rela <b>di awal</b>", w(4, "makanya"), YELLOW)], gap=22, size=50))
slap("#p4-sh", w(4, "lari"))
pop("#p4-haus", w(4, "haus"), 0.4, 2); key(w(4, "haus"))
fade("#p4-ht, #p4-hb", w(4, "haus"), 0.25)
to("#p4-hf", {"width": "100%"}, w(4, "haus") + 0.1, 0.5, "power2.out")
type_in("#p4-rb", w(4, "gelas", 1) - 0.1, box=True, sound=False)
for k in range(4):
    t = w(4, "gelas", k + 1)
    slap(f"#p4-g{k}", t, k == 0)
    key(t)
    if k < 3:
        grow_y(f"#p4-b{k}", t + 0.15, 0.5)
to("#p4-hf", {"width": "66%"}, w(4, "berkurang"), 0.5)
to("#p4-hf", {"width": "25%"}, w(4, "hilang"), 0.5)
to("#p4-hf", {"width": "0%"}, w(4, "terpenuhi"), 0.5)
panel("p4", *PX["p4"], p4)

# ---------------------------------------------------------------- P5 the gym logic
MOT = catmull([(130, 560), (260, 600), (420, 700), (620, 790), (820, 830), (960, 845)], 8)
p5 = (div("p5-h", 90, 190, "Logika <b>gym</b> tadi", "hd", "font-size:96px;width:640px")
      + sticker("p5-db", "dumbbell", 720, 190, 270, 8)
      + svg(f'<line x1="110" y1="900" x2="980" y2="900" stroke="{INK}" stroke-width="6" stroke-dasharray="22 16" opacity=".5"/>'
            + pline(MOT, RUST, 14, "p5-mot"), "p5-g")
      + div("p5-ml", 170, 470, "motivasi", "tag", f"font-size:32px;background:{RUST}")
      + div("p5-d1", 110, 920, "hari pertama", "note2", "text-align:left")
      + div("p5-fit", 330, 560, "lagi paling <b>ngga fit</b>", "tag", "font-size:30px")
      + ptag("p5-trial", 90, 1020, "trial <b>gratis</b>", w(5, "hormozi"), 44, "#fff", -3)
      + ptag("p5-pa", 90, 1010, "paket awal <b>mahal</b>", w(5, "paket"), 58, YELLOW, -4)
      + ptag("p5-iu", 640, 1135, "iuran <b>murah</b>", w(5, "iuran"), 32, "#fff", 4)
      + div("p5-a1", 90, 1270, "Alasan <b>beli</b>", "lab", "font-size:48px")
      + div("p5-s1", 470, 1280, "turun berat badan", "tag", "font-size:38px")
      + div("p5-a2", 90, 1410, "Alasan <b>bertahan</b>", "lab", "font-size:48px")
      + div("p5-s2", 610, 1420, "teman", "tag", "font-size:38px")
      + div("p5-bt", 90, 1580, "belum tentu sama", "stamp", f"font-size:58px;color:{RUST};border-color:{RUST}"))
type_in("#p5-h", w(5, "nah"))
slap("#p5-db", w(5, "gym"))
fade("#p5-g", w(5, "orang") - 0.2, 0.2)
draw("p5-mot", w(5, "termotivasi") - 0.3, 1.4, "power1.inOut")
type_in("#p5-ml", w(5, "termotivasi"), box=True, sound=False); key(w(5, "termotivasi"))
fade("#p5-d1", w(5, "termotivasi") + 0.2, 0.3)
type_in("#p5-fit", w(5, "fit") - 0.3, box=True, sound=False)
to("#p5-trial", {"rotationY": 90, "opacity": 0}, w(5, "membalik"), 0.35, "power2.in"); sfx(w(5, "membalik"), "whoosh-short.mp3", 0.2)
sfx(w(5, "paket"), "cha-ching-cut.mp3", 0.2)
pop("#p5-a1", w(5, "membeli"), 0.4, 2); key(w(5, "membeli"))
pop("#p5-a2", w(5, "bertahan", 1), 0.4, 2); key(w(5, "bertahan", 1))
stamp("#p5-bt", w(5, "belum"), -4); key(w(5, "belum"))
type_in("#p5-s1", w(5, "turun"), box=True, sound=False); key(w(5, "turun"))
type_in("#p5-s2", w(5, "temannya"), box=True, sound=False); key(w(5, "temannya"))
panel("p5", *PX["p5"], p5)

# ---------------------------------------------------------------- P6 value differs between buyers
p6 = (num("p6-n", 2, ls(6)) + htitle("p6", "Beda<br/><b>antar pembeli</b>", ls(6))
      + ptag("p6-t", 330, 430, "Rp2 juta", w(6, "dua"), 60, YELLOW, -3)
      + sticker("p6-w1", "wallet", 90, 640, 380, -4)
      + ptag("p6-t1", 160, 960, "Rp2 juta", w(6, "kerasa") - 0.3, 28, "#fff", -6, False)
      + div("p6-k1", 90, 1050, "ngga kerasa", "tag", "font-size:32px")
      + sticker("p6-w2", "wallet", 590, 720, 330, 5, "transform:scaleY(.42)")
      + ptag("p6-t2", 560, 900, "Rp2 juta", w(6, "tabungannya") - 0.3, 70, YELLOW, 4, False)
      + div("p6-k2", 560, 1040, "seluruh tabungan", "tag", f"font-size:32px;background:{RED}")
      + div("p6-sm", 90, 1150, "layanannya <b>sama persis</b>", "lab", "font-size:44px")
      + dots("p6-dots", 110, 1290, 10, 10, 38, 14, 50)
      + div("p6-sep", 90, 1680, "separuh <b>terbawah</b>", "tag", "font-size:32px")
      + div("p6-tot", 640, 1240, "total kekayaan", "note2", "text-align:left;width:330px")
      + div("p6-bar", 660, 1290, '<div id="p6-sl" class="sliver"></div>', "wbar")
      + div("p6-3", 600, 1680, "ngga sampai <b>3%</b>", "tag", f"font-size:34px;background:{RUST}"))
pop("#p6-w1", w(6, "satu"), 0.45, 2); sfx(w(6, "satu"), "pop.mp3", 0.3)
type_in("#p6-k1", w(6, "kerasa"), box=True, sound=False)
pop("#p6-w2", w(6, "orang", 2), 0.45, 2); sfx(w(6, "orang", 2), "pop.mp3", 0.3)
type_in("#p6-k2", w(6, "tabungannya"), box=True, sound=False); sfx(w(6, "tabungannya"), "error.mp3", 0.1)
pop("#p6-sm", w(6, "layanannya"), 0.4, 2); key(w(6, "layanannya"))
stagger_in("#p6-dots circle", w(6, "rata") - 0.3, 0.008)
key(w(6, "rata"))
fade("#p6-tot", w(6, "amerika"), 0.3)
grow_y("#p6-bar", w(6, "amerika"), 0.6)
JS.append(f'tl.to("#p6-dots .lo", {{"fill": "{ORANGE}", "duration": 0.2, "stagger": 0.006}}, {w(6, "separuh")});')
type_in("#p6-sep", w(6, "separuh") + 0.2, box=True, sound=False); key(w(6, "separuh") + 0.2)
tw("#p6-sl", {"opacity": 0}, {"opacity": 1}, w(6, "tiga") - 0.2, 0.2)
JS.append(f'tl.to("#p6-sl", {{"scaleX": 1.25, "duration": 0.16, "yoyo": true, "repeat": 3, "ease": "sine.inOut"}}, {w(6, "tiga")});')
type_in("#p6-3", w(6, "tiga"), box=True, sound=False); key(w(6, "tiga"))
panel("p6", *PX["p6"], p6, "Alex Hormozi; Distributional Financial Accounts, The Fed")

# ---------------------------------------------------------------- P7 the formula, with a coffee example
GL = 600 / 100   # px per gelas
p7 = (div("p7-h", 90, 190, "Rumusnya..", "hd", "font-size:96px;width:900px")
      + div("p7-f", 90, 320, "barang terjual <b>×</b><br/>untung per barang", "hd", f"font-size:66px;width:900px")
      + div("p7-mk", 90, 495, "untung per barang = <b>margin kotor</b>", "tag", "font-size:32px")
      + sticker("p7-cf", "coffee", 820, 500, 170, 6)
      + div("p7-wk", 90, 620, "warung kopi", "lab", "font-size:46px")
      + div("p7-md", 90, 735, "modal <b>Rp3.000</b> per gelas", "tag", "font-size:30px")
      # row 1
      + ptag("p7-p1", 90, 860, "Rp5.000", w(7, "harga", 2), 46, YELLOW, -4)
      + div("p7-u1", 420, 868, "untung <b>Rp2.000</b>", "lab", "font-size:42px")
      + bar("p7-b1", 90, 990, 100 * GL, 72, ORANGE, "100 gelas")
      + div("p7-t1", 90, 1090, "total <b>Rp200.000</b>", "lab", f"font-size:50px;background:#fff")
      # row 2
      + ptag("p7-p2", 90, 1250, "Rp8.000", w(7, "naikin"), 46, YELLOW, 4)
      + div("p7-u2", 420, 1258, "untung <b>Rp5.000</b>", "lab", "font-size:42px")
      + bar("p7-b2", 90, 1380, 60 * GL, 72, ORANGE, "60 gelas")
      + div("p7-t2", 90, 1480, "total <b>Rp300.000</b>", "lab", f"font-size:50px;background:{YELLOW}")
      + div("p7-sd", 90, 1640, "pembeli lebih sedikit", "tag", "font-size:36px")
      + div("p7-bs", 500, 1610, "untung lebih besar", "stamp", f"font-size:44px;color:{GREEN};border-color:{GREEN}"))
type_in("#p7-h", w(7, "rumusnya"))
type_in("#p7-f", w(7, "jumlah"))
type_in("#p7-mk", w(7, "untung", 1) + 0.4, box=True, sound=False); key(w(7, "untung", 1) + 0.4)
slap("#p7-cf", w(7, "warung"))
pop("#p7-wk", w(7, "warung") + 0.1, 0.4, 2)
type_in("#p7-md", w(7, "warung") + 0.5, box=True, sound=False)
pop("#p7-u1", w(7, "untung", 2), 0.4, 2); key(w(7, "untung", 2))
grow_x("#p7-b1", w(7, "laku"), 0.7); key(w(7, "seratus"))
pop("#p7-t1", w(7, "totalnya", 1), 0.45, 2); sfx(w(7, "totalnya", 1), "cha-ching-cut.mp3", 0.2)
pop("#p7-u2", w(7, "untung", 3), 0.4, 2); key(w(7, "untung", 3))
grow_x("#p7-b2", w(7, "turun"), 0.6); key(w(7, "enam"))
pop("#p7-t2", w(7, "totalnya", 2), 0.45, 2); sfx(w(7, "totalnya", 2), "cha-ching-cut.mp3", 0.24)
type_in("#p7-sd", w(7, "sedikit"), box=True, sound=False); key(w(7, "sedikit"))
stamp("#p7-bs", w(7, "besar"), -5); sfx(w(7, "besar"), "ui-action-complete.mp3", 0.22)
panel("p7", *PX["p7"], p7)

# ---------------------------------------------------------------- P8 don't keep raising: the hill
def gx(p):
    return 150 + (p - 3000) / 15000 * 800


def gy(tot):
    return 1440 - tot / 320000 * 560


HILL = catmull([(gx(3000), gy(0)), (gx(5000), gy(200000)), (gx(8000), gy(300000)), (gx(10500), gy(312000)),
                (gx(13000), gy(250000)), (gx(15000), gy(120000)), (gx(16500), gy(30000))], 10)
LVL = gy(200000)


def cross(level):
    xs = []
    for (x1, y1), (x2, y2) in zip(HILL, HILL[1:]):
        if (y1 - level) * (y2 - level) < 0:
            xs.append(x1 + (level - y1) / (y2 - y1) * (x2 - x1))
    return xs


XL, XR = cross(LVL)[0], cross(LVL)[-1]
PEAK = min(HILL, key=lambda p: p[1])
p8 = (div("p8-h", 90, 190, "Jangan naik <b>terus</b>", "hd", "font-size:92px;width:900px")
      + ptag("p8-p3", 90, 340, "Rp15.000", w(8, "harga", 1), 46, YELLOW, -4)
      + div("p8-u3", 440, 348, "untung <b>Rp12.000</b>", "lab", "font-size:42px")
      + bar("p8-b3", 90, 470, 10 * GL, 72, ORANGE)
      + div("p8-g3", 170, 480, "10 gelas", "note2", "text-align:left;color:" + INK)
      + div("p8-t3", 440, 465, "total <b>Rp120.000</b>", "lab", f"font-size:46px;background:{SOFTRED}")
      + svg(f'<path d="M150 760 L150 1440 L980 1440" fill="none" stroke="{INK}" stroke-width="6" opacity=".55"/>', "p8-ax")
      + div("p8-yl", 160, 700, "total untung", "note2", "text-align:left")
      + div("p8-xl", 760, 1458, "harga", "note2", "width:200px")
      + svg(pline(HILL, RUST, 14, "p8-hill"), "p8-hs")
      + svg("".join(f'<circle id="p8-d{k}" cx="{gx(p):.0f}" cy="{gy(t):.0f}" r="20" fill="{c}" stroke="{INK}" stroke-width="6"/>'
                    for k, (p, t, c) in enumerate(((5000, 200000, "#fff"), (8000, 300000, "#fff"), (15000, 120000, SOFTRED)))), "p8-ds")
      + div("p8-dl0", gx(5000) + 30, gy(200000) + 12, "200rb", "note2", "width:140px;text-align:left")
      + div("p8-dl1", gx(8000) - 70, gy(300000) - 76, "300rb", "note2", "width:140px;text-align:center")
      + div("p8-dl2", gx(15000) + 26, gy(120000) - 20, "120rb", "note2", "width:140px;text-align:left")
      + div("p8-pk", PEAK[0] - 90, PEAK[1] - 140, "puncak", "tag", f"font-size:32px;background:{RUST}")
      + svg(f'<line x1="150" y1="{LVL:.0f}" x2="980" y2="{LVL:.0f}" stroke="{INK}" stroke-width="6" stroke-dasharray="22 16" opacity=".6"/>', "p8-lv")
      + svg(f'<circle id="p8-xl0" cx="{XL:.0f}" cy="{LVL:.0f}" r="24" fill="{BLUE}" stroke="{INK}" stroke-width="6"/>'
            f'<circle id="p8-xr0" cx="{XR:.0f}" cy="{LVL:.0f}" r="24" fill="{ORANGE}" stroke="{INK}" stroke-width="6"/>', "p8-xs")
      + div("p8-sm", XR + 30, LVL - 96, "untung <b>sama</b>", "tag", "font-size:30px")
      + div("p8-lA", 90, 1530, f'<i class="dot" style="background:{BLUE}"></i>banyak pembeli, <b>harga murah</b>', "lab", "font-size:42px")
      + div("p8-lB", 90, 1640, f'<i class="dot" style="background:{ORANGE}"></i>sedikit pembeli, <b>harga mahal</b>', "lab", "font-size:42px")
      + div("p8-js", 90, 1760, "jasa.. melayani <b>yang sedikit</b> lebih ringan", "tag", "font-size:34px")
      + check("p8-ok", 870, 1600, w(8, "ringan"), 120, "ui-action-complete.mp3"))
type_in("#p8-h", w(8, "tapi"))
pop("#p8-u3", w(8, "untung", 1), 0.4, 2); key(w(8, "untung", 1))
grow_x("#p8-b3", w(8, "sepuluh"), 0.4); fade("#p8-g3", w(8, "sepuluh") + 0.2, 0.2); key(w(8, "sepuluh"))
pop("#p8-t3", w(8, "totalnya"), 0.45, 2); sfx(w(8, "totalnya"), "error.mp3", 0.14)
fade("#p8-ax, #p8-yl, #p8-xl", w(8, "digambar") - 0.4, 0.3)
for k in range(3):
    pop(f"#p8-d{k}", w(8, "digambar") + k * 0.18, 0.35, 2.6); key(w(8, "digambar") + k * 0.18)
    fade(f"#p8-dl{k}", w(8, "digambar") + k * 0.18 + 0.1, 0.2)
draw("p8-hill", w(8, "bukit") - 0.3, 1.3, "power1.inOut")
type_in("#p8-pk", w(8, "puncak", 1), box=True, sound=False); key(w(8, "puncak", 1))
tw("#p8-lv", {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, w(8, "kiri-kanan"), 0.5, "steps(16)")
pop("#p8-xl0", w(8, "titik"), 0.35, 2.6); key(w(8, "titik"))
pop("#p8-xr0", w(8, "titik") + 0.2, 0.35, 2.6); key(w(8, "titik") + 0.2)
type_in("#p8-sm", w(8, "untungnya", 2), box=True, sound=False)
pop("#p8-lA", w(8, "banyak"), 0.4, 2); key(w(8, "banyak"))
pop("#p8-lB", w(8, "sedikit", 1), 0.4, 2); key(w(8, "sedikit", 1))
type_in("#p8-js", w(8, "jasa"), box=True, sound=False); key(w(8, "jasa"))
panel("p8", *PX["p8"], p8)

# ---------------------------------------------------------------- P9 tiers, and tiers too close together
PPL = [(230, 1420), (540, 1420), (850, 1420)]
p9 = (div("p9-h", 90, 190, "Harga sempurna<br/><b>ngga ketemu</b>..", "hd", "font-size:84px;width:900px")
      + div("p9-sol", 90, 420, "solusinya.. <b>tingkatan paket</b>", "lab", f"font-size:50px;background:{YELLOW}")
      + div("p9-dk", 90, 560, "jarak terlalu <b>dekat</b>", "tag", f"font-size:36px;background:{RED}")
      + ptag("p9-a", 250, 700, "Rp129rb", w(9, "seratus", 1), 46, "#fff", -5)
      + ptag("p9-b", 520, 720, "Rp149rb", w(9, "seratus", 2), 46, "#fff", 4)
      + div("p9-bd", 520, 556, "beda cuma <b>Rp20rb</b>", "lab", "font-size:40px")
      + svg(f'<path id="p9-la" d="M380 800 L520 1290" stroke="{INK}" stroke-width="7" stroke-dasharray="20 14" stroke-linecap="round" fill="none"/>'
            f'<path id="p9-lb" d="M650 820 L560 1290" stroke="{INK}" stroke-width="7" stroke-dasharray="20 14" stroke-linecap="round" fill="none"/>', "p9-ls")
      + div("p9-same", 470, 1010, "pembeli yang sama", "stamp", f"font-size:40px;color:{RUST};border-color:{RUST}")
      + svg("".join(person(x, y, 0.6, c) for (x, y), c in zip(PPL, (GREY, ORANGE, GREY))), "p9-pp")
      + "".join(div(f"p9-r{k}", x - 80, 1620, "Rp" * (k + 1) if k < 2 else "RpRpRp", "tag", f"font-size:28px;width:160px;text-align:center")
                for k, (x, y) in enumerate(PPL))
      + div("p9-q0", PPL[0][0] - 40, 1180, "?", "qm", "font-size:130px")
      + div("p9-q2", PPL[2][0] - 40, 1180, "?", "qm", "font-size:130px"))
type_in("#p9-h", w(9, "karena"))
pop("#p9-sol", w(9, "solusinya"), 0.45, 2); key(w(9, "solusinya"))
tw("#p9-pp", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, w(9, "jenis"), 0.4); sfx(w(9, "jenis"), "pop.mp3", 0.28)
for k in range(3):
    pop(f"#p9-r{k}", w(9, "jenis") + 0.2 + k * 0.12, 0.35, 2.2); key(w(9, "jenis") + 0.2 + k * 0.12)
type_in("#p9-dk", w(9, "dekat"), box=True, sound=False); sfx(w(9, "dekat"), "error.mp3", 0.1)
pop("#p9-bd", w(9, "bedanya"), 0.4, 2); key(w(9, "bedanya"))
draw_dash = lambda sel, t: tw(sel, {"clipPath": "inset(0% 0% 100% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, t, 0.45, "steps(10)")
draw_dash("#p9-ls", w(9, "tertarik"))
stamp("#p9-same", w(9, "sama"), -5); key(w(9, "sama"))
pop("#p9-q0", w(9, "bingung"), 0.4, 2.4); key(w(9, "bingung"))
pop("#p9-q2", w(9, "baru"), 0.4, 2.4); key(w(9, "baru"))
panel("p9", *PX["p9"], p9)

# ---------------------------------------------------------------- P10 the 5x rule
OMZ = 300 / 1  # px per Rp10 juta
p10 = (div("p10-h", 90, 190, "Patokan <b>5x lipat</b>", "hd", "font-size:96px;width:900px")
       + sticker("p10-lp", "laptop", 80, 360, 320, -5)
       + ptag("p10-c", 440, 380, "kursus <b>Rp100rb</b>", w(10, "seratus", 1), 44, "#fff", -3)
       + ptag("p10-up", 420, 520, "pendampingan <b>Rp500rb</b>", w(10, "harganya"), 34, YELLOW, 3)
       + div("p10-5x", 860, 640, "5x", "badge")
       + dots("p10-dots", 110, 760, 10, 10, 34, 12)
       + div("p10-100", 90, 1110, "100 orang", "tag", "font-size:34px")
       + div("p10-20", 90, 1200, "20% = <b>20 orang</b>", "tag", f"font-size:34px;background:{RUST}")
       + div("p10-sm", 90, 1700, "dari <b>pembeli yang sama</b>", "lab", "font-size:40px")
       + bar("p10-o1", 560, 1560 - OMZ, 200, OMZ, ORANGE)
       + div("p10-o1l", 780, 1560 - OMZ / 2 - 26, "Rp10 juta", "note2", f"text-align:left;color:{INK};width:220px")
       + bar("p10-o2", 560, 1560 - 2 * OMZ, 200, OMZ, YELLOW)
       + div("p10-o2l", 780, 1560 - 1.5 * OMZ - 26, "+Rp10 juta", "note2", f"text-align:left;color:{INK};width:220px")
       + svg(f'<line x1="520" y1="1560" x2="990" y2="1560" stroke="{INK}" stroke-width="7"/>', "p10-base")
       + div("p10-om", 560, 1580, "omzet", "note2", "text-align:left")
       + div("p10-tot", 500, 840, "total <b>Rp20 juta</b>", "lab", f"font-size:46px;background:#fff")
       + div("p10-2x", 90, 1540, "2x lipat", "stamp", f"font-size:62px;color:{GREEN};border-color:{GREEN}"))
type_in("#p10-h", w(10, "hormozi"))
slap("#p10-lp", w(10, "kursus"))
stagger_in("#p10-dots circle", w(10, "dibeli") - 0.1, 0.007)
type_in("#p10-100", w(10, "orang", 1), box=True, sound=False); key(w(10, "orang", 1))
fade("#p10-base, #p10-om", w(10, "omzetnya", 1) - 0.3, 0.2)
grow_y("#p10-o1", w(10, "omzetnya", 1), 0.6); fade("#p10-o1l", w(10, "sepuluh", 1), 0.2); sfx(w(10, "sepuluh", 1), "cha-ching-cut.mp3", 0.18)
pop("#p10-5x", w(10, "lima"), 0.45, 2.6); key(w(10, "lima"))
JS.append(f'tl.to("#p10-dots circle:nth-child(-n+20)", {{"fill": "{RUST}", "duration": 0.15, "stagger": 0.03}}, {w(10, "dua", 1)});')
type_in("#p10-20", w(10, "berarti"), box=True, sound=False); key(w(10, "berarti"))
grow_y("#p10-o2", w(10, "tambahannya"), 0.6); fade("#p10-o2l", w(10, "tambahannya") + 0.3, 0.2); sfx(w(10, "tambahannya"), "cha-ching-cut.mp3", 0.22)
pop("#p10-tot", w(10, "omzetnya", 2), 0.45, 2); key(w(10, "omzetnya", 2))
stamp("#p10-2x", w(10, "dua", 4), -5); sfx(w(10, "dua", 4), "ui-action-complete.mp3", 0.24)
pop("#p10-sm", w(10, "pembeli"), 0.4, 2); key(w(10, "pembeli"))
panel("p10", *PX["p10"], p10)

# ---------------------------------------------------------------- P11 three steps
CY = [430, 850, 1270]
p11 = (div("p11-h", 90, 190, "Mulai dari <b>3 hal</b>", "hd", "font-size:96px;width:900px")
       + "".join(div(f"p11-c{k}", 90, y, "", "card3") for k, y in enumerate(CY))
       + num("p11-n0", 1, w(11, "satu"), 130, CY[0] + 40)
       + num("p11-n1", 2, w(11, "dua"), 130, CY[1] + 40)
       + num("p11-n2", 3, w(11, "tiga", 2), 130, CY[2] + 40)
       + div("p11-t0", 290, CY[0] + 46, "Mulai dari<br/><b>nilai pembeli</b>", "hd", "font-size:62px;width:420px")
       + div("p11-s0", 290, CY[0] + 230, "bukan nyontek pesaing", "tag", "font-size:30px")
       + sticker("p11-w", "wallet", 740, CY[0] + 60, 200, 6)
       + div("p11-t1", 290, CY[1] + 46, "Harga lebih tinggi<br/><b>di awal</b>", "hd", "font-size:62px;width:560px")
       + div("p11-s1", 290, CY[1] + 230, "biaya pendaftaran", "tag", "font-size:30px")
       + ptag("p11-b1", 620, CY[1] + 222, "<b>$$$</b>", w(11, "tinggi"), 36, YELLOW, -6, False)
       + div("p11-t2", 290, CY[2] + 46, "Paket tambahan<br/><b>sekitar 5x</b>", "hd", "font-size:56px;width:520px")
       + div("p11-s2", 290, CY[2] + 230, "layak dikasih apa?", "tag", "font-size:30px")
       + ptag("p11-p1", 830, CY[2] + 150, "inti", w(11, "inti"), 30, "#fff", 4, False)
       + ptag("p11-p2", 810, CY[2] + 40, "<b>5x</b>", w(11, "lima"), 46, YELLOW, -5, False)
       + check("p11-k0", 880, CY[0] + 250, w(11, "pembeli") + 0.3, 100)
       + check("p11-k1", 880, CY[1] + 250, w(11, "besar") + 0.2, 100)
       + check("p11-k2", 880, CY[2] + 250, w(11, "itu") + 0.2, 100, "ui-action-complete.mp3"))
type_in("#p11-h", w(11, "praktiknya"))
for k, word in enumerate(("satu", "dua", ("tiga", 2))):
    t = w(11, *word) if isinstance(word, tuple) else w(11, word)
    fade(f"#p11-c{k}", t - 0.15, 0.2)
type_in("#p11-t0", w(11, "berhenti"), sound=True)
type_in("#p11-s0", w(11, "nyontek"), box=True, sound=False)
slap("#p11-w", w(11, "nilai"))
type_in("#p11-t1", w(11, "taruh"))
type_in("#p11-s1", w(11, "biaya"), box=True, sound=False); key(w(11, "biaya"))
type_in("#p11-t2", w(11, "bikin"))
type_in("#p11-s2", w(11, "pikirkan"), box=True, sound=False); key(w(11, "pikirkan"))
panel("p11", *PX["p11"], p11)

# ---------------------------------------------------------------- P12 closing
p12 = (div("p12-ms", 90, 200, "Menurut saya..", "tag", "font-size:38px")
       + div("p12-h", 90, 290, "Harga itu <b>bukan</b>..", "hd", "font-size:96px;width:900px")
       + div("p12-md", 90, 430, "angka dari <b>modal</b>", "lab", "font-size:52px")
       + svg(strike("p12-mx", 80, 560, 470, w(12, "modal") + 0.2), "p12-mxs")
       + div("p12-q", 120, 600, "Harga itu cermin seberapa besar <b>masalah pembeli</b> yang kita selesaikan", "qcard")
       + div("p12-ph", 110, 1230, '<img src="assets/images/vatih-foto.jpg" alt="" />', "photo")
       + div("p12-end", 530, 1310, "Sampai jumpa<br/>di video<br/>berikutnya.", "hd", "font-size:62px;width:460px"))
type_in("#p12-ms", w(12, "menurut"), box=True, sound=False)
type_in("#p12-h", w(12, "harga", 1))
pop("#p12-md", w(12, "angka"), 0.4, 2); key(w(12, "angka"))
type_in("#p12-q", w(12, "cermin") - 0.2, box=True)
sfx(w(12, "masalah"), "chime.mp3", 0.2)
pop("#p12-ph", w(12, "selesaikan"), 0.45, 1.8)
type_in("#p12-end", w(12, "sampai"))
panel("p12", *PX["p12"], p12)

# ================================================================== HUD
HUD.append('<div id="hud-tag" class="rubrik">MARKETHINK</div>')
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
go("p10", 10, 1.8, -0.6, 0.65)
go("p11", 11)
go("p12", 12)

# ================================================================== write
write(f"""
.src {{ right: 50px; bottom: 30px; z-index: 50; padding: 2px 12px; border-radius: 10px; background: rgba(253,249,218,.92); font: 600 24px "Open Sans"; color: rgba(43,33,24,.6); }}
.src b {{ font-weight: 800; color: rgba(43,33,24,.75); }}
.stk img {{ display: block; width: 100%; filter: drop-shadow(10px 12px 0 rgba(43,33,24,.18)); }}
.num {{ width: 120px; height: 120px; border-radius: 30px; background: {RUST}; color: #fff; border: 7px solid {INK}; font: 900 80px/104px "Rubik"; text-align: center;
  box-shadow: 8px 8px 0 rgba(43,33,24,.18); }}
.note2 {{ width: 250px; text-align: right; font: 700 28px "Open Sans"; color: rgba(43,33,24,.6); }}
.pt {{ padding: 14px 32px 16px 74px; border: 6px solid {INK}; border-radius: 18px 18px 18px 18px; font: 900 44px/1.1 "Rubik"; color: {INK}; white-space: nowrap;
  box-shadow: 8px 8px 0 rgba(43,33,24,.16); }}
.pt::before {{ content: ""; position: absolute; left: 22px; top: 50%; width: 18px; height: 18px; margin-top: -15px; border-radius: 50%; border: 6px solid {INK}; background: #ede3c8; }}
.pt b {{ color: {RUST}; }}
.qm {{ font: 900 280px/1 "Rubik"; color: {RUST}; -webkit-text-stroke: 10px {INK}; paint-order: stroke fill; rotate: 10deg; }}
.bar {{ border: 6px solid {INK}; border-radius: 14px; box-shadow: 6px 6px 0 rgba(43,33,24,.14); }}
.bar .bl {{ position: absolute; left: 20px; top: 50%; transform: translateY(-50%); font: 900 34px "Rubik"; color: {INK}; white-space: nowrap; }}
.hbar {{ width: 760px; height: 62px; border: 6px solid {INK}; border-radius: 16px; background: #fff; overflow: hidden; }}
.hfill {{ position: absolute; left: 0; top: 0; height: 100%; width: 0%; background: {BLUE}; }}
.wbar {{ width: 200px; height: 360px; border: 6px solid {INK}; border-radius: 12px; background: #d8cdb4; overflow: hidden; }}
.sliver {{ position: absolute; left: 0; bottom: 0; width: 100%; height: 12px; background: {ORANGE}; border-top: 4px solid {INK}; transform-origin: 50% 100%; }}
.lab i.dot {{ display: inline-block; width: 30px; height: 30px; border-radius: 50%; border: 5px solid {INK}; margin-right: 16px; vertical-align: -3px; }}
.badge {{ width: 130px; height: 130px; border-radius: 50%; background: {RUST}; color: #fff; border: 8px solid {INK}; font: 900 62px/114px "Rubik"; text-align: center;
  box-shadow: 8px 8px 0 rgba(43,33,24,.2); rotate: -8deg; }}
.card3 {{ width: 900px; height: 380px; border: 7px solid {INK}; border-radius: 30px; background: #fff; box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
.qcard {{ width: 840px; padding: 44px 50px; border: 8px solid {INK}; border-radius: 34px; background: {YELLOW}; font: 900 66px/1.08 "Rubik"; rotate: -1.5deg; }}
.qcard b {{ color: {RED}; }}
.photo {{ width: 380px; height: 380px; border-radius: 50%; overflow: hidden; border: 10px solid {INK}; box-shadow: 12px 12px 0 rgba(43,33,24,.16); }}
.photo img {{ width: 100%; height: 100%; object-fit: cover; }}
""")

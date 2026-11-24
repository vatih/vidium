"""Episode 11 "Bikin Otak Ketagihan Belajar" (Growth Mindset, Reels 9:16).

One canvas, one camera (engine in tools/board.py, from episode 10). Top row: hook (P1), how dopamine works (P2),
scroll vs belajar (P3). Below it a 3x2 grid of the six habits (P4-P9). In block 10 the camera pulls back over the
grid and every habit gets a check, then it lands on the closing card (P10).

Photos are web images turned into cutout stickers (assets/images/st, sources in assets/SUMBER.md).

  python tools/assemble.py   (VO 1.2x + tools/timing.json)
  python tools/build.py      (index.html + compositions/board.html)
"""
from board import *  # noqa: F401,F403


# ------------------------------------------------------------------ helpers
def sticker(sid, name, x, y, wpx, rot=0):
    return div(sid, x, y, f'<img src="assets/images/st/{name}" alt="" />', "stk", f"width:{wpx}px;rotate:{rot}deg")


def book(sid, name, x, y, wpx, rot=3):
    return div(sid, x, y, f'<img src="assets/images/st/cover-{name}.jpg" alt="" />', "bk", f"width:{wpx}px;rotate:{rot}deg")


def slap(sel, t, snd=True):
    tw(sel, {"scale": 1.35, "opacity": 0, "rotation": 8, "transformOrigin": "50% 50%"}, {"scale": 1, "opacity": 1, "rotation": 0}, t, 0.4, "back.out(1.8)")
    if snd:
        sfx(t, "pop.mp3", 0.3)


def num(cid, n, t):
    pop(f"#{cid}", t, 0.4, 2.4); key(t)
    return div(cid, 90, 190, str(n), "num")


def htitle(pid, html, t, size=84):
    hid = f"{pid}-h"
    type_in(f"#{hid}", t + 0.15)
    return div(hid, 230, 196, html, "hd", f"font-size:{size}px;width:760px")


def strike(lid, x0, x1, y, t):
    out = pline([(x0 + (x1 - x0) * k / 6, y + (8 if k % 2 else -8)) for k in range(7)], RED, 9, lid)
    draw(lid, t, 0.3); sfx(t, "error.mp3", 0.1)
    return out


def wobble_line(lid, pts, color, sw=12):
    return pline(pts, color, sw, lid)


def baseline(sid, y, x0=100, x1=980, label="titik normal"):
    return (svg(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{INK}" stroke-width="6" stroke-dasharray="22 16" opacity=".55"/>', sid)
            + div(f"{sid}-l", x1 - 250, y - 58, label, "note2"))


# ================================================================== panel layout
PX = {"p1": (0, 0), "p2": (1400, 0), "p3": (2800, 0),
      "p4": (0, 2500), "p5": (1400, 2500), "p6": (2800, 2500),
      "p7": (0, 4900), "p8": (1400, 4900), "p9": (2800, 4900),
      "p10": (1400, 7300)}

# ---------------------------------------------------------------- P1 hook
p1 = (sticker("p1-ph", "phone.png", 70, 230, 460, -6)
      + sticker("p1-bk", "book.png", 540, 300, 470, 4)
      + div("p1-l1", 90, 640, "2 jam.. <b>ngga berasa</b>", "lab", "font-size:40px")
      + div("p1-l2", 560, 640, "10 menit.. <b>nyerah</b>", "lab", "font-size:40px")
      + divider_h("p1-div", 800, w(1, "biasanya") - 0.2)
      + div("p1-q1", 90, 870, "Kurang disiplin?", "lab", "font-size:52px")
      + div("p1-q2", 90, 1000, "Ngga bisa fokus?", "lab", "font-size:52px")
      + svg(strike("p1-s1", 75, 560, 916, w(1, "padahal") + 0.1) + strike("p1-s2", 75, 580, 1046, w(1, "padahal") + 0.35), "p1-ss")
      + div("p1-same", 90, 1200, "otak digerakin <b>zat yang sama</b>..", "tag", "font-size:40px")
      + div("p1-dop", 90, 1310, "DOPAMIN", "hd", f"font-size:190px;width:900px;color:{RUST}"))
slap("#p1-ph", w(1, "scroll"))
type_in("#p1-l1", w(1, "dua"), box=True)
slap("#p1-bk", w(1, "buka"))
type_in("#p1-l2", w(1, "sepuluh"), box=True)
pop("#p1-q1", w(1, "kurang"), 0.4, 2); key(w(1, "kurang"))
pop("#p1-q2", w(1, "ngga", 2), 0.4, 2); key(w(1, "ngga", 2))
JS.append(f'tl.to("#p1-ph", {{"scale": 1.08, "duration": 0.2, "yoyo": true, "repeat": 1, "ease": "sine.inOut"}}, {w(1, "scroll", 2)});')
JS.append(f'tl.to("#p1-bk", {{"scale": 1.08, "duration": 0.2, "yoyo": true, "repeat": 1, "ease": "sine.inOut"}}, {w(1, "belajar")});')
key(w(1, "scroll", 2)); key(w(1, "belajar"))
type_in("#p1-same", w(1, "zat"), box=True)
type_in("#p1-dop", w(1, "namanya"))
panel("p1", *PX["p1"], p1)

# ---------------------------------------------------------------- P2 how dopamine works
G1 = [(110, 960), (260, 960), (340, 820), (440, 640)]
G2 = [(440, 640), (530, 960), (610, 1120)]
G3 = [(610, 1120), (760, 1090), (960, 965)]
p2 = (div("p2-h", 90, 190, "Dopamin itu..", "hd", "font-size:92px;width:900px")
      + div("p2-a", 90, 380, "<s>zat senang</s>", "lab", "font-size:48px;background:#e6e0d4")
      + div("p2-b", 470, 360, "zat <b>pengen</b>", "lab", f"font-size:72px;background:{YELLOW}")
      + baseline("p2-base", 960)
      + svg(pline(G1, RUST, 14, "p2-g1") + pline(G2, RUST, 14, "p2-g2") + pline(G3, RUST, 14, "p2-g3"), "p2-g")
      + div("p2-wait", 110, 610, "nunggu..", "tag")
      + div("p2-low", 520, 1160, "di bawah <b>titik normal</b>", "tag", "font-size:32px")
      + div("p2-t1", 90, 1330, "makin tinggi <b>naiknya</b>", "tag", "font-size:38px")
      + div("p2-t2", 90, 1430, "makin dalam <b>jatuhnya</b>", "tag", f"font-size:38px;background:{RED}")
      + book("p2-cv", "dopamine", 690, 1290, 290, 4))
type_in("#p2-h", w(2, "dopamin"))
pop("#p2-a", w(2, "senang"), 0.4, 2); key(w(2, "senang"))
pop("#p2-b", w(2, "pengen"), 0.45, 2.4); key(w(2, "pengen")); sfx(w(2, "pengen"), "sparkle.mp3", 0.16)
tw("#p2-base", {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, w(2, "dia") - 0.1, 0.5, "steps(14)")
draw("p2-g1", w(2, "nunggu") - 0.2, 0.9)
type_in("#p2-wait", w(2, "nunggu"), box=True, sound=False)
slap("#p2-cv", w(2, "dopamine"))
fade("#p2-base-l", w(2, "titik"), 0.3)
draw("p2-g2", w(2, "turun") - 0.1, 0.7, "power1.in")
type_in("#p2-low", w(2, "bawah"), box=True, sound=False)
draw("p2-g3", w(2, "pelan-pelan") - 0.1, 1.2, "power1.out")
type_in("#p2-t1", w(2, "tinggi"), box=True)
type_in("#p2-t2", w(2, "dalam"), box=True)
panel("p2", *PX["p2"], p2, "Dopamine Nation, Anna Lembke (2021)")

# ---------------------------------------------------------------- P3 scroll vs belajar
SB = 720   # scroll graph baseline
S1 = [(110, SB)] + [p for k in range(5) for p in ((160 + k * 100, 420 + (k % 2) * 40), (210 + k * 100, SB - 60))]
S2 = [S1[-1], (720, 960), (800, 940)]
S3 = [(800, 940), (900, 880), (970, 830)]
LB = 1290  # belajar graph baseline (after the scroll baseline sank)
B1 = [(110, LB), (250, LB), (340, LB - 70), (430, LB), (520, LB + 20), (600, LB), (700, LB - 60), (790, LB), (870, LB + 15), (960, LB)]
p3 = (div("p3-h", 90, 190, "Scroll vs <b>belajar</b>", "hd", "font-size:92px;width:900px")
      + div("p3-sl", 90, 330, "scroll", "tag", f"background:{RED}")
      + baseline("p3-base", SB)
      + svg(pline(S1, RED, 12, "p3-s1") + pline(S2, RED, 12, "p3-s2") + pline(S3, RED, 12, "p3-s3"), "p3-sg")
      + div("p3-hampa", 560, 990, "hampa..", "tag", "font-size:36px")
      + div("p3-bl", 90, 1110, "belajar", "tag", f"background:{GREEN}")
      + svg(f'<line x1="100" y1="{LB}" x2="980" y2="{LB}" stroke="{INK}" stroke-width="6" stroke-dasharray="22 16" opacity=".55"/>', "p3-base2")
      + svg(pline(B1, GREEN, 12, "p3-b1"), "p3-bg")
      + div("p3-hambar", 620, 1340, "hambar..", "tag", "font-size:36px")
      + div("p3-bm", 90, 1470, "bukan malas", "stamp", f"font-size:72px;color:{GREEN};border-color:{GREEN}")
      + div("p3-kal", 90, 1620, "kalibrasinya yang <b>geser</b>", "lab", "font-size:46px")
      + "".join(div(f"p3-n{k}", 90 + k * 150, 1760, str(k + 1), "num", "width:110px;height:110px;font-size:70px;line-height:96px") for k in range(6)))
type_in("#p3-h", w(3, "scroll"))
fade("#p3-sl", w(3, "scroll") + 0.1, 0.2)
tw("#p3-base", {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, w(3, "scroll"), 0.5, "steps(14)")
fade("#p3-base-l", w(3, "scroll") + 0.3, 0.2)
draw("p3-s1", w(3, "naik"), 1.5, "none")
for k in range(5):
    key(w(3, "naik") + 0.15 + k * 0.28)
draw("p3-s2", w(3, "jatuhnya"), 0.5, "power1.in")
draw("p3-s3", w(3, "makanya"), 0.9, "power1.out")
type_in("#p3-hampa", w(3, "hampa"), box=True, sound=False); sfx(w(3, "hampa"), "error.mp3", 0.12)
to("#p3-base, #p3-base-l", {"y": 110}, w(3, "turun"), 0.8, "power2.inOut")
fade("#p3-bl", w(3, "belajar"), 0.2)
fade("#p3-base2", w(3, "belajar"), 0.3)
draw("p3-b1", w(3, "naiknya"), 1.6, "none")
type_in("#p3-hambar", w(3, "hambar"), box=True, sound=False)
stamp("#p3-bm", w(3, "bukan"), -4); key(w(3, "bukan"))
type_in("#p3-kal", w(3, "kalibrasinya"), box=True)
for k in range(6):
    pop(f"#p3-n{k}", w(3, "enam") + k * 0.1, 0.35, 2.4); key(w(3, "enam") + k * 0.1)
panel("p3", *PX["p3"], p3)

# ---------------------------------------------------------------- P4 habit 1: reset
p4 = (num("p4-n", 1, ls(4)) + htitle("p4", "Reset dulu<br/><b>sebelum mulai</b>", ls(4))
      + div("p4-30", 420, 470, "30 menit pertama..<br/><b>tanpa layar</b>", "tag", "font-size:38px")
      + sticker("p4-al", "alarm.png", 90, 420, 290, -5)
      + sticker("p4-ph", "phone.png", 690, 610, 240, 8)
      + svg(f'<path id="p4-x" d="M700 640 L920 840 M920 640 L700 840" stroke="{RED}" stroke-width="18" stroke-linecap="round" fill="none"/>', "p4-xs")
      + div("p4-cl", 90, 900, "Bayangin.. <b>selesai dengan puas</b>", "cloud2")
      + svg(pline([(700, 1150), (770, 1140), (840, 1090), (930, 1010)], RUST, 12, "p4-up"), "p4-ups")
      + sticker("p4-tm", "tomato.png", 80, 1250, 360, -4)
      + div("p4-f", 480, 1260, "25 menit <b>fokus</b>", "lab", "font-size:46px")
      + div("p4-r", 480, 1370, "5 menit <b>istirahat</b>", "lab", "font-size:46px")
      + div("p4-o0", 480, 1500, "minum", "tag", f"background:{GREEN}")
      + div("p4-o1", 480, 1590, "peregangan", "tag", f"background:{GREEN}")
      + div("p4-o2", 480, 1680, "<s>buka hape</s>", "tag", f"background:{RED}"))
type_in("#p4-30", w(4, "tiga"), box=True)
slap("#p4-al", w(4, "bangun"))
slap("#p4-ph", w(4, "jauhin"), False)
tw("#p4-xs", {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, w(4, "layar"), 0.3, "steps(6)"); sfx(w(4, "layar"), "error.mp3", 0.14)
pop("#p4-cl", w(4, "bayangin"), 0.45, 1.8); sfx(w(4, "bayangin"), "pop.mp3", 0.28)
draw("p4-up", w(4, "naik"), 0.6)
slap("#p4-tm", w(4, "pomodoro"))
pop("#p4-f", w(4, "dua"), 0.4, 2); key(w(4, "dua"))
pop("#p4-r", w(4, "lima", 2), 0.4, 2); key(w(4, "lima", 2))
for k, word in enumerate(("minum", "peregangan", "bukan")):
    pop(f"#p4-o{k}", w(4, word), 0.35, 2); key(w(4, word))
panel("p4", *PX["p4"], p4, "Teknik Pomodoro, Francesco Cirillo")

# ---------------------------------------------------------------- P5 habit 2: specific reason
p5 = (num("p5-n", 2, ls(5)) + htitle("p5", "Alasan yang<br/><b>spesifik</b>", ls(5))
      + book("p5-cv", "drive", 690, 400, 290, 4)
      + vstack("p5-v", 90, 430, [("p5-v0", "Punya <b>kendali</b>", w(5, "kendali"), PAPER),
                                 ("p5-v1", "Makin <b>jago</b>", w(5, "jago"), PAPER),
                                 ("p5-v2", "Tahu <b>buat apa</b>", w(5, "tahu"), PAPER)], gap=22, width=560, size=46)
      + div("p5-a", 90, 960, "Penting buat bisnis", "card2 fuzzy")
      + div("p5-um", 620, 990, "terlalu umum", "tag", "font-size:36px")
      + div("p5-b", 90, 1130, "Bulan depan bisa baca<br/><b>laporan keuangan</b> sendiri", "card2")
      + svg("".join(f'<circle cx="790" cy="1560" r="{r}" fill="{c}" stroke="{INK}" stroke-width="6"/>' for r, c in ((170, "#fff"), (120, RED), (70, "#fff"), (26, RED)))
            + f'<g id="p5-dart">{arrow_svg(520, 1420, 770, 1545, INK, 12)}</g>', "p5-tg")
      + div("p5-j", 90, 1500, "target <b>jelas</b>", "lab", f"font-size:52px;background:{YELLOW}"))
slap("#p5-cv", w(5, "drive"))
pop("#p5-a", w(5, '"penting'), 0.4, 2); key(w(5, '"penting'))
type_in("#p5-um", w(5, "terlalu"), box=True, sound=False); sfx(w(5, "terlalu"), "error.mp3", 0.12)
pop("#p5-b", w(5, '"biar'), 0.45, 2); key(w(5, '"biar'))
fade("#p5-tg", w(5, "nah") - 0.2, 0.3)
tw("#p5-dart", {"x": -260, "y": -130, "opacity": 0}, {"x": 0, "y": 0, "opacity": 1}, w(5, "target"), 0.35, "power3.in"); sfx(w(5, "target") + 0.3, "key-press.mp3", 0.45)
type_in("#p5-j", w(5, "jelas"), box=True)
panel("p5", *PX["p5"], p5, "Drive, Daniel H. Pink (2009)")

# ---------------------------------------------------------------- P6 habit 3: the place
p6 = (num("p6-n", 3, ls(6)) + htitle("p6", "Atur<br/><b>tempatnya</b>", ls(6))
      + book("p6-cv", "atomic", 690, 380, 290, 4)
      + div("p6-q", 90, 450, "lingkungan..<br/><b>tangan tak kelihatan</b>", "tag", "font-size:38px")
      + sticker("p6-bed", "bed.png", 80, 800, 400, -3)
      + div("p6-b1", 520, 850, "sinyal <b>istirahat</b>", "bub2")
      + sticker("p6-sofa", "sofa.png", 80, 1060, 400, 2)
      + div("p6-b2", 520, 1100, "sinyal <b>ngobrol</b>", "bub2")
      + sticker("p6-lamp", "lamp.png", 700, 1300, 260, 0)
      + div("p6-f", 90, 1340, "satu tempat..<br/>cuma buat <b>fokus</b>", "lab", "font-size:46px;white-space:normal;width:560px")
      + sticker("p6-ph", "phone.png", 90, 1560, 250, -8)
      + div("p6-s", 370, 1600, "walau udah <b>di-silent</b>", "tag", "font-size:34px")
      + div("p6-il", 370, 1700, "fokusnya ilang", "stamp", f"font-size:52px;color:{RED};border-color:{RED}"))
slap("#p6-cv", w(6, "atomic"))
type_in("#p6-q", w(6, "lingkungan"), box=True)
slap("#p6-bed", w(6, "kasur"))
type_in("#p6-b1", w(6, "istirahat"), box=True, sound=False); key(w(6, "istirahat"))
slap("#p6-sofa", w(6, "ruang"))
type_in("#p6-b2", w(6, "ngobrol"), box=True, sound=False); key(w(6, "ngobrol"))
slap("#p6-lamp", w(6, "pilih"))
type_in("#p6-f", w(6, "satu"), box=True)
slap("#p6-ph", w(6, "hape"))
type_in("#p6-s", w(6, "walau"), box=True, sound=False); key(w(6, "walau"))
JS.append(f'tl.to("#p6-ph", {{"rotation": 6, "duration": 0.08, "yoyo": true, "repeat": 5, "ease": "sine.inOut"}}, {w(6, "gerakan")});')
stamp("#p6-il", w(6, "ilang"), -4); sfx(w(6, "ilang"), "error.mp3", 0.16)
panel("p6", *PX["p6"], p6, "Atomic Habits, James Clear (2018)")

# ---------------------------------------------------------------- P7 habit 4: rival
p7 = (num("p7-n", 4, ls(7)) + htitle("p7", "Rival yang<br/><b>sehat</b>", ls(7))
      + book("p7-cv", "topdog", 690, 380, 290, 4)
      + div("p7-k", 90, 430, "Ngalahin diri sendiri yang <b>kemarin</b>", "lab", "font-size:44px;white-space:normal;width:560px")
      + div("p7-t", 90, 620, "gampang ditawar..", "tag", "font-size:36px")
      + div("p7-r1", 90, 940, '<div class="bl">kamu</div><div id="p7-f1" class="fill" style="background:' + ORANGE + '"></div>', "race")
      + div("p7-r2", 90, 1060, '<div class="bl">rival</div><div id="p7-f2" class="fill" style="background:' + BLUE2 + '"></div>', "race")
      + sticker("p7-tr", "trophy.png", 860, 900, 130, 0)
      + div("p7-pt", 90, 1200, "ada <b>patokan</b> yang nyata", "lab", "font-size:46px")
      + svg(person(330, 1560, 0.75, ORANGE) + person(620, 1560, 0.75, BLUE2), "p7-pp")
      + div("p7-m", 90, 1370, "level mirip.. <b>belajar bareng</b>", "tag", "font-size:38px"))
slap("#p7-cv", w(7, "top"))
type_in("#p7-k", w(7, "ngalahin"), box=True)
type_in("#p7-t", w(7, "gampang"), box=True, sound=False); key(w(7, "gampang"))
JS.append(f'tl.to("#p7-t", {{"rotation": -4, "duration": 0.12, "yoyo": true, "repeat": 5, "ease": "sine.inOut"}}, {w(7, "ditawar")});')
fade("#p7-r1, #p7-r2", w(7, "punya"), 0.3)
for k, (sel, pct) in enumerate((("#p7-f1", 45), ("#p7-f2", 55), ("#p7-f1", 70), ("#p7-f2", 78), ("#p7-f1", 88))):
    to(sel, {"width": f"{pct}%"}, w(7, "rival", 2) + k * 0.35, 0.4, "power2.out")
slap("#p7-tr", w(7, "patokan"))
pop("#p7-pt", w(7, "patokan") + 0.2, 0.4, 2); key(w(7, "patokan") + 0.2)
tw("#p7-pp", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, w(7, "orang"), 0.4)
type_in("#p7-m", w(7, "mirip"), box=True)
panel("p7", *PX["p7"], p7, "Top Dog, Po Bronson &amp; Ashley Merryman (2013)")

# ---------------------------------------------------------------- P8 habit 5: recall
p8 = (num("p8-n", 5, ls(8)) + htitle("p8", "Ingat ulang..<br/><b>bukan baca ulang</b>", ls(8), 76)
      + sticker("p8-hl", "highlighter.png", 80, 430, 250, -10)
      + div("p8-fm", 380, 470, "familiar", "lab", "font-size:52px")
      + div("p8-ne", 670, 470, "≠ paham", "lab", f"font-size:52px;background:{SOFTRED}")
      + svg(strike("p8-sx", 70, 330, 600, w(8, "dikira") + 0.4), "p8-xs")
      + sticker("p8-fc", "flash.png", 80, 760, 420, -4)
      + book("p8-cv", "stick", 690, 740, 270, 4)
      + vstack("p8-v", 90, 1260, [("p8-v0", "Uji diri sendiri", w(8, "uji"), PAPER),
                                  ("p8-v1", "Kasih jeda beberapa hari", w(8, "kasih"), PAPER),
                                  ("p8-v2", "Jelasin pakai kata sendiri", w(8, "jelasin"), PAPER)], gap=24, width=900, size=50))
slap("#p8-hl", w(8, "baca"))
pop("#p8-fm", w(8, "familiar"), 0.4, 2); key(w(8, "familiar"))
pop("#p8-ne", w(8, "dikira"), 0.4, 2); key(w(8, "dikira"))
slap("#p8-cv", w(8, "make"))
slap("#p8-fc", w(8, "tiga"))
panel("p8", *PX["p8"], p8, "Make It Stick, Brown, Roediger &amp; McDaniel (2014)")

# ---------------------------------------------------------------- P9 habit 6: track progress
BOX = [(90 + k * 130, 1120) for k in range(7)]
CK0 = w(9, "centang")
STAIR = [(110, 1700)] + [p for k in range(7) for p in ((130 + k * 120, 1700 - k * 34), (230 + k * 120, 1700 - (k + 1) * 34))]
p9 = (num("p9-n", 6, ls(9)) + htitle("p9", "Catat<br/><b>progresnya</b>", ls(9))
      + div("p9-jt", 90, 440, "jalan di tempat?", "lab", f"font-size:38px;background:{SOFTRED}")
      + div("p9-tr", 520, 400, '<img src="assets/images/st/tracker.jpg" alt="" />', "bk", "width:470px;rotate:-3deg")
      + "".join(div(f"p9-b{k}", x, y, "", "cbx") + div(f"p9-c{k}", x, y, "✓", "cbx on") for k, (x, y) in enumerate(BOX))
      + div("p9-bk", 90, 1270, "tiap centang.. <b>bukti kecil</b>", "tag", "font-size:38px")
      + svg(pline(STAIR, GREEN, 12, "p9-st"), "p9-sts")
      + div("p9-mj", 620, 1420, "kita maju", "stamp", f"font-size:56px;color:{GREEN};border-color:{GREEN}"))
pop("#p9-jt", w(9, "ngerasa"), 0.4, 2); key(w(9, "ngerasa"))
slap("#p9-tr", w(9, "habit"))
for k in range(7):
    pop(f"#p9-b{k}", w(9, "tiap") - 0.3 + k * 0.05, 0.25, 2)
    t = CK0 + k * 0.72
    pop(f"#p9-c{k}", t, 0.3, 2.6); key(t)
sfx(CK0 + 6 * 0.72, "ui-action-complete.mp3", 0.28)
draw("p9-st", CK0, 0.72 * 7, "none")
type_in("#p9-bk", w(9, "bukti"), box=True, sound=False)
stamp("#p9-mj", w(9, "maju"), -5); key(w(9, "maju"))
panel("p9", *PX["p9"], p9, "Atomic Habits, James Clear (2018)")

# ---------------------------------------------------------------- P10 closing
p10 = (div("p10-ms", 90, 200, "Menurut saya..", "tag", "font-size:38px")
       + div("p10-h", 90, 290, "Skill paling <b>mahal</b>..", "hd", "font-size:96px;width:900px")
       + div("p10-k", 90, 420, "belajar hal baru <b>dengan cepat</b>", "lab", f"font-size:50px;background:{YELLOW}")
       + div("p10-q", 140, 590, "Mana yang mau<br/>dicoba <b>duluan</b>?", "qcard")
       + "".join(div(f"p10-n{k}", 120 + k * 145, 880, str(k + 1), "num", "width:110px;height:110px;font-size:70px;line-height:96px") for k in range(6))
       + div("p10-cm", 250, 1030, "Tulis nomornya di komentar", "tag", "font-size:40px")
       + div("p10-ph", 110, 1220, '<img src="assets/images/vatih-foto.jpg" alt="" />', "photo")
       + div("p10-end", 530, 1300, "Sampai jumpa<br/>di video<br/>berikutnya.", "hd", "font-size:62px;width:460px"))
type_in("#p10-ms", w(10, "menurut"), box=True, sound=False)
type_in("#p10-h", w(10, "skill"))
type_in("#p10-k", w(10, "kemampuan"), box=True)
type_in("#p10-q", w(10, "mana"), box=True)
for k in range(6):
    pop(f"#p10-n{k}", w(10, "duluan") + k * 0.1, 0.35, 2.4); key(w(10, "duluan") + k * 0.1)
type_in("#p10-cm", w(10, "tulis"), box=True, sound=False); sfx(w(10, "tulis"), "notification.mp3", 0.28)
pop("#p10-ph", w(10, "komentar"), 0.45, 1.8)
type_in("#p10-end", w(10, "sampai"))
panel("p10", *PX["p10"], p10)

# ================================================================== block 10 overview HUD (six habits checked)
OV_S = 0.24
OV_C = (1940, 2500 + (960 - 520) / OV_S)


def scr(wx, wy):
    return 540 + (wx - OV_C[0]) * OV_S, 960 + (wy - OV_C[1]) * OV_S


HUD.append(div("ov-t1", 90, 200, "Bukan <b>malas</b>..", "hq", "width:900px"))
HUD.append(div("ov-t2", 90, 330, "desain kebiasaannya <b>belum pas</b>", "hq", "width:900px;font-size:44px"))
type_in("#ov-t1", w(10, "bukan"), box=True)
type_in("#ov-t2", w(10, "desain"), box=True)
for k, p in enumerate(("p4", "p5", "p6", "p7", "p8", "p9")):
    x, y = PX[p]
    sx, sy = scr(x + W, y)
    HUD.append(div(f"ov-c{k}", round(sx - 70), round(sy - 40), "✓", "okc"))
    pop(f"#ov-c{k}", w(10, "desain") + 0.2 + k * 0.12, 0.35, 2.6); key(w(10, "desain") + 0.2 + k * 0.12)
sfx(w(10, "desain") + 0.9, "ui-action-complete.mp3", 0.3)
to("#ov-t1, #ov-t2, " + ", ".join(f"#ov-c{k}" for k in range(6)), {"opacity": 0}, w(10, "menurut") - 0.5, 0.3, "power1.in")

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
move(ls(10) - 0.3, (OV_C[0], OV_C[1], math.log(OV_S)), 2.0, 0, "power2.inOut")
move(w(10, "menurut") - 0.45, fit("p10"), 1.5, -0.3, "power2.inOut")

# ================================================================== write
write(f"""
.src {{ right: 50px; bottom: 30px; z-index: 50; padding: 2px 12px; border-radius: 10px; background: rgba(253,249,218,.92); font: 600 24px "Open Sans"; color: rgba(43,33,24,.6); }}
.src b {{ font-weight: 800; color: rgba(43,33,24,.75); }}
.stk img {{ display: block; width: 100%; filter: drop-shadow(10px 12px 0 rgba(43,33,24,.18)); }}
.bk {{ border: 6px solid {INK}; border-radius: 10px; overflow: hidden; background: #fff; box-shadow: 14px 14px 0 rgba(43,33,24,.18); }}
.bk img {{ display: block; width: 100%; }}
.num {{ width: 120px; height: 120px; border-radius: 30px; background: {RUST}; color: #fff; border: 7px solid {INK}; font: 900 80px/104px "Rubik"; text-align: center;
  box-shadow: 8px 8px 0 rgba(43,33,24,.18); }}
.note2 {{ width: 250px; text-align: right; font: 700 28px "Open Sans"; color: rgba(43,33,24,.6); }}
.lab s, .tag s {{ text-decoration-thickness: 5px; }}
.cloud2 {{ width: 560px; padding: 44px 48px; border: 7px solid {INK}; border-radius: 50%; background: #fff; font: 800 44px/1.15 "Rubik"; text-align: center;
  box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
.cloud2 b {{ color: {RUST}; }}
.card2 {{ width: 900px; padding: 26px 36px; border: 7px solid {INK}; border-radius: 26px; background: #fff; font: 800 48px/1.15 "Rubik"; box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
.card2 b {{ color: {RUST}; }}
.fuzzy {{ filter: blur(2.5px); opacity: .75; width: 500px; }}
.bub2 {{ padding: 18px 26px; border: 6px solid {INK}; border-radius: 26px 26px 26px 6px; background: #fff; font: 800 40px "Rubik"; white-space: nowrap; }}
.bub2 b {{ color: {RUST}; }}
.race {{ width: 740px; height: 90px; border: 6px solid {INK}; border-radius: 18px; background: #fff; overflow: hidden; }}
.race .bl {{ position: absolute; left: 20px; top: 16px; z-index: 2; font: 900 40px "Rubik"; }}
.race .fill {{ position: absolute; left: 0; top: 0; height: 100%; width: 8%; }}
.cbx {{ width: 104px; height: 104px; border: 7px solid {INK}; border-radius: 20px; background: #fff; font: 900 74px/90px "Rubik"; text-align: center; color: #fff; }}
.cbx.on {{ background: {GREEN}; }}
.qcard {{ width: 800px; padding: 40px 50px; border: 8px solid {INK}; border-radius: 34px; background: {YELLOW}; font: 900 72px/1.05 "Rubik"; rotate: -1.5deg; }}
.qcard b {{ color: {RED}; }}
.photo {{ width: 380px; height: 380px; border-radius: 50%; overflow: hidden; border: 10px solid {INK}; box-shadow: 12px 12px 0 rgba(43,33,24,.16); }}
.photo img {{ width: 100%; height: 100%; object-fit: cover; }}
.okc {{ width: 140px; height: 140px; border-radius: 50%; background: {GREEN}; color: #fff; border: 8px solid {INK}; font: 900 96px/124px "Rubik"; text-align: center;
  box-shadow: 8px 8px 0 rgba(43,33,24,.2); }}
""")

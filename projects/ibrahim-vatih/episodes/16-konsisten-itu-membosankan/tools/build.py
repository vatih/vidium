"""Episode 16 "Konsisten Itu Membosankan, Justru Itu Kuncinya" (Growth Mindset, Reels 9:16).

One canvas, one camera (engine in tools/board.py, from episode 11). Ten cards in a snake:
P1 hook, P2 zig-zag, P3 boring things | P4 compound, P5 why it is boring, P6 motivation vs system |
P7 goal vs method, P8 four steps + bamboo, P9 who lasts | P10 closing.
Contrast: the zig-zag that always falls back to zero (P2) vs the compound curve (P4). The closing
fills a calendar with ticks.

  python tools/assemble.py   (VO 1.2x + tools/timing.json)
  python tools/build.py      (index.html + compositions/board.html)
"""
from board import *  # noqa: F401,F403

SOIL, ROOT_C, BAMBOO = "#d9c99c", "#8a5a3c", "#7fb24a"


# ------------------------------------------------------------------ helpers
def num(cid, n, x, y, t):
    pop(f"#{cid}", t, 0.4, 2.4); key(t)
    return div(cid, x, y, str(n), "num")


def strike(lid, x0, x1, y, t, snd=True):
    out = pline([(x0 + (x1 - x0) * k / 6, y + (8 if k % 2 else -8)) for k in range(7)], RED, 9, lid)
    draw(lid, t, 0.3)
    if snd:
        sfx(t, "error.mp3", 0.1)
    return out


def wiggle(sel, t, rot=4, n=5):
    JS.append(f'tl.to("{sel}", {{"rotation": {rot}, "duration": 0.08, "yoyo": true, "repeat": {n}, "ease": "sine.inOut"}}, {round(t, 3)});')


def ico(name, size=54):
    return icon(name, size, "vertical-align:-10px;margin-right:16px")


def fig(x, y, col=GREY, s=0.2):
    return person(x, y, s, col)


# ================================================================== panel layout
PX = {"p1": (0, 0), "p2": (1400, 0), "p3": (2800, 0),
      "p4": (2800, 2500), "p5": (1400, 2500), "p6": (0, 2500),
      "p7": (0, 4900), "p8": (1400, 4900), "p9": (2800, 4900),
      "p10": (1400, 7300)}

# ---------------------------------------------------------------- P1 hook: tempted by the new
p1 = (div("p1-h", 90, 190, "Tergoda hal <b>baru</b>..", "hd", "font-size:96px;width:900px")
      + vstack("p1-v", 90, 360, [("p1-v0", "strategi <b>baru</b>", w(1, "strategi"), PAPER),
                                 ("p1-v1", "teknik jualan <b>baru</b>", w(1, "teknik"), PAPER),
                                 ("p1-v2", "produk <b>baru</b>", w(1, "produk"), PAPER),
                                 ("p1-v3", "aplikasi <b>baru</b>", w(1, "aplikasi"), PAPER)], gap=20, width=900, size=42)
      + div("p1-bm", 90, 810, "kalau ada yang baru.. berarti <b>maju</b>?", "tag", "font-size:34px")
      + divider_h("p1-dv", 935, w(1, "padahal") - 0.2)
      + div("p1-old", 90, 990, "strategi <b>kemarin</b>", "lab", f"font-size:46px;background:{YELLOW}")
      + svg(pline([(110, 1330), (520, 1330)], ROOT_C, 10, "p1-gr")
            + pline([(315, 1330), (315, 1250)], GREEN, 10, "p1-st")
            + f'<g id="p1-lf"><path d="M315 1262 q-50 -10 -64 -52 q48 0 64 44 Z" fill="{GREEN}" stroke="{INK}" stroke-width="5"/>'
              f'<path d="M315 1250 q46 -14 60 -54 q-46 2 -60 46 Z" fill="{GREEN}" stroke="{INK}" stroke-width="5"/></g>', "p1-sp")
      + div("p1-bs", 90, 1380, "belum sempat <b>ngasih hasil</b>", "tag", "font-size:34px")
      + div("p1-sl", 640, 1150, "salah?", "lab", "font-size:52px;background:#e6e0d4")
      + svg(strike("p1-sx", 625, 880, 1195, w(1, "tapi") - 0.1), "p1-sxs")
      + div("p1-cl", 90, 1560, "belum cukup lama", "stamp", f"font-size:68px;color:{RUST};border-color:{RUST}"))
type_in("#p1-h", w(1, "kita") + 0.1)
type_in("#p1-bm", w(1, "rasanya"), box=True)
type_in("#p1-old", w(1, "strategi", 2) - 0.2, box=True)
draw("p1-gr", w(1, "strategi", 2), 0.4)
draw("p1-st", w(1, "lama"), 0.4)
pop("#p1-lf", w(1, "belum") - 0.1, 0.35, 2); key(w(1, "belum") - 0.1)
type_in("#p1-bs", w(1, "sempat"), box=True)
pop("#p1-sl", w(1, "bukan"), 0.4, 2); key(w(1, "bukan"))
stamp("#p1-cl", w(1, "cukup"), -4); key(w(1, "cukup"))
panel("p1", *PX["p1"], p1)

# ---------------------------------------------------------------- P2 the zig-zag that keeps falling back to zero
BASE = 1300
SEG = [[(140, BASE), (330, 820)], [(330, 820), (370, BASE)],
       [(370, BASE), (560, 840)], [(560, 840), (600, BASE)],
       [(600, BASE), (790, 820)], [(790, 820), (830, BASE)]]
p2 = (div("p2-h", 90, 190, "Coba.. ganti.. <b>coba lagi</b>", "hd", "font-size:74px;width:900px")
      + div("p2-ax", 90, 370, "hasil", "tag", "font-size:28px")
      + svg(pline([(130, 440), (130, BASE)], INK, 8, "p2-y") + pline([(130, BASE), (960, BASE)], INK, 8, "p2-x")
            + "".join(pline(s, RED if k % 2 else ORANGE, 11, f"p2-s{k}") for k, s in enumerate(SEG)), "p2-ch")
      + div("p2-t0", 240, 720, "2 minggu", "tag", "font-size:28px")
      + div("p2-t1", 470, 740, "1 bulan", "tag", "font-size:28px")
      + div("p2-g0", 280, BASE + 24, "ganti", "lab", f"font-size:30px;color:{RED};padding:6px 16px")
      + div("p2-g1", 510, BASE + 24, "ganti lagi", "lab", f"font-size:30px;color:{RED};padding:6px 16px")
      + div("p2-z", 760, BASE + 24, "balik ke <b>0</b>", "lab", "font-size:30px;padding:6px 16px")
      + div("p2-cp", 90, 1440, "capek.. tapi <b>ngga ke mana-mana</b>", "tag", "font-size:34px")
      + div("p2-q", 90, 1570, "Gagal karena <b>terlalu cepat ninggalin</b>", "hq", "width:900px;font-size:48px"))
type_in("#p2-h", w(2, "polanya"))
type_in("#p2-ax", w(2, "coba"), box=True, sound=False)
draw("p2-y", w(2, "coba") - 0.2, 0.4); draw("p2-x", w(2, "coba"), 0.5)
draw("p2-s0", w(2, "dua"), 1.0, "power1.out")
type_in("#p2-t0", w(2, "minggu"), box=True, sound=False); key(w(2, "minggu"))
draw("p2-s1", w(2, "ganti"), 0.3, "power2.in"); sfx(w(2, "ganti"), "error.mp3", 0.1)
pop("#p2-g0", w(2, "ganti") + 0.2, 0.35, 2); key(w(2, "ganti") + 0.2)
draw("p2-s2", w(2, "coba", 2), 1.0, "power1.out")
type_in("#p2-t1", w(2, "sebulan"), box=True, sound=False); key(w(2, "sebulan"))
draw("p2-s3", w(2, "ganti", 2), 0.3, "power2.in"); sfx(w(2, "ganti", 2), "error.mp3", 0.1)
pop("#p2-g1", w(2, "ganti", 2) + 0.2, 0.35, 2); key(w(2, "ganti", 2) + 0.2)
draw("p2-s4", w(2, "tiap") - 0.1, 0.8, "power1.out")
draw("p2-s5", w(2, "dari"), 0.3, "power2.in")
pop("#p2-z", w(2, "nol"), 0.35, 2); key(w(2, "nol"))
type_in("#p2-cp", w(2, "capek"), box=True)
type_in("#p2-q", w(2, "banyak"), box=True)
sfx(w(2, "terlalu"), "glitch-1.mp3", 0.14)
JS.append(f'tl.to("#p2-q", {{"scale": 1.05, "duration": 0.18, "yoyo": true, "repeat": 3, "ease": "sine.inOut"}}, {w(2, "ninggalin")});')
key(w(2, "ninggalin"))
panel("p2", *PX["p2"], p2)

# ---------------------------------------------------------------- P3 success is made of boring things
RY3 = [390, 610, 830, 1050]
ROWS = [("burger", "Burger, <b>standar sama</b>", "burger"), ("stopwatch", "Gerakan <b>diulang</b>", "atlet"),
        ("call", "Follow-up <b>tiap hari</b>", "sales"), ("video-camera", "Konten <b>rutin</b>", "kreator")]
p3 = div("p3-h", 90, 190, "Biasa <b>banget</b>..", "hd", "font-size:96px;width:900px")
for k, (ic, txt, word) in enumerate(ROWS):
    p3 += div(f"p3-r{k}", 90, RY3[k], f'{icon(ic, 120)}<div class="tx">{txt}</div>'
              f'<div class="cnt"><span id="p3-a{k}">×1</span><span id="p3-b{k}" class="big">×1.000+</span></div>', "row")
    pop(f"#p3-r{k}", w(3, word), 0.4, 1.8); key(w(3, word))
p3 += (div("p3-sk", 90, 1330, "sekali.. <b>ngga ada istimewanya</b>", "tag", "font-size:34px")
       + div("p3-lb", 90, 1500, "luar biasa", "stamp", f"font-size:92px;color:{GREEN};border-color:{GREEN}"))
type_in("#p3-h", w(3, "kebanyakan"))
type_in("#p3-sk", w(3, "sekali"), box=True)
for k in range(4):
    t = w(3, "bertahun-tahun") + k * 0.18
    to(f"#p3-a{k}", {"opacity": 0}, t, 0.15, "none")
    pop(f"#p3-b{k}", t, 0.35, 2.4); key(t)
stamp("#p3-lb", w(3, "luar"), -5); sfx(w(3, "luar"), "sparkle.mp3", 0.16)
panel("p3", *PX["p3"], p3)

# ---------------------------------------------------------------- P4 compound effect
X0, X1, YB, YT = 130, 930, 1150, 520
CURVE = [(X0 + (X1 - X0) * d / 365, YB - (YB - YT) * (1.01 ** d - 1) / (1.01 ** 365 - 1)) for d in range(0, 366, 5)]
LIN_END = YB - (YB - YT) * 3.65 / (1.01 ** 365 - 1)
p4 = (div("p4-h", 90, 190, "Hasilnya <b>numpuk</b>", "hd", "font-size:96px;width:900px")
      + svg(pline([(X0, 400), (X0, YB)], INK, 8, "p4-y") + pline([(X0, YB), (960, YB)], INK, 8, "p4-x")
            + f'<polyline id="p4-lin" points="{X0},{YB} {X1},{LIN_END:.0f}" fill="none" stroke="{GREY}" stroke-width="10" stroke-dasharray="22 16" stroke-linecap="round"/>'
            + pline(CURVE, ORANGE, 12, "p4-cv"), "p4-ch")
      + div("p4-1p", 180, 400, "1% lebih baik <b>tiap hari</b>", "lab", f"font-size:40px;background:{YELLOW}")
      + div("p4-d0", 95, YB + 24, "hari ke-1", "tag", "font-size:26px")
      + div("p4-d1", 760, YB + 24, "hari ke-365", "tag", "font-size:26px")
      + div("p4-365", 640, LIN_END - 110, "bukan 365%", "lab", "font-size:34px;background:#e6e0d4")
      + div("p4-38", 330, 560, "≈ 38×", "hd", f"font-size:140px;color:{RUST}")
      + vstack("p4-v", 90, 1300, [("p4-v0", f"{ico('user', 48)}1 relasi bagus <b>tiap minggu</b>", w(4, "nambah", 2), PAPER),
                                  ("p4-v1", f"{ico('checklist', 48)}data pelanggan <b>sedikit-sedikit</b>", w(4, "ngumpulin"), PAPER)], gap=20, width=900, size=40)
      + div("p4-sb", 90, 1540, "sebulan.. <b>ngga kerasa</b>", "tag", "font-size:34px")
      + div("p4-sd", 520, 1640, "susah dikejar", "stamp", f"font-size:60px;color:{RUST};border-color:{RUST}"))
type_in("#p4-h", w(4, "karena"))
draw("p4-y", w(4, "numpuk") - 0.3, 0.4); draw("p4-x", w(4, "numpuk") - 0.1, 0.5)
tw("#p4-lin", {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, w(4, "nambah"), 0.6, "steps(12)")
pop("#p4-1p", w(4, "satu"), 0.4, 2); key(w(4, "satu"))
type_in("#p4-d0", w(4, "tiap"), box=True, sound=False)
type_in("#p4-d1", w(4, "setahun"), box=True, sound=False); key(w(4, "setahun"))
pop("#p4-365", w(4, "tiga"), 0.4, 2); key(w(4, "tiga"))
draw("p4-cv", w(4, "persen", 2) + 0.2, 2.2, "power1.in")
type_in("#p4-38", w(4, "hampir") + 0.3)
sfx(w(4, "kali") , "cha-ching-cut.mp3", 0.18)
type_in("#p4-sb", w(4, "sebulan"), box=True)
stamp("#p4-sd", w(4, "susah"), -5); key(w(4, "susah"))
panel("p4", *PX["p4"], p4)

# ---------------------------------------------------------------- P5 why consistency feels boring
CONF = [(700, 1210, ORANGE), (770, 1250, BLUE), (850, 1205, GREEN), (920, 1260, YELLOW), (740, 1300, RED), (880, 1310, BLUE)]
p5 = (div("p5-h", 90, 190, "Konsisten itu <b>ngga enak</b>", "hd", "font-size:74px;width:900px")
      + div("p5-hb", 90, 400, "hal baru", "btn", f"background:{YELLOW}")
      + div("p5-rt", 560, 400, "rutinitas", "btn", "background:#e6e0d4;color:rgba(43,33,24,.55)")
      + svg(f'<path d="M180 640 H400 L300 815 L400 990 H180 L280 815 Z" fill="#fff" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path id="p5-top" d="M205 655 H375 L290 800 Z" fill="{YELLOW}"/>'
            f'<path id="p5-bot" d="M210 975 H370 L290 880 Z" fill="{YELLOW}"/>'
            f'<rect x="160" y="620" width="260" height="22" rx="8" fill="{ROOT_C}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="160" y="988" width="260" height="22" rx="8" fill="{ROOT_C}" stroke="{INK}" stroke-width="6"/>', "p5-hg")
      + div("p5-ps", 480, 680, "pengen <b>sekarang</b>", "tag", "font-size:34px")
      + div("p5-bw", 480, 790, "butuh <b>waktu</b>", "tag", "font-size:34px")
      + div("p5-gg", 480, 900, "ngerasa <b>gagal</b>", "lab", f"font-size:40px;color:{RED}")
      + divider_h("p5-dv", 1130, w(5, "memulai") - 0.3)
      + div("p5-m", 90, 1210, "Memulai.. <b>seru</b>", "lab", f"font-size:48px;background:{SOFTGREEN}")
      + svg("".join(f'<rect id="p5-c{k}" x="{x}" y="{y}" width="26" height="26" rx="5" fill="{c}" stroke="{INK}" stroke-width="4" transform="rotate({k * 23} {x + 13} {y + 13})"/>' for k, (x, y, c) in enumerate(CONF)), "p5-cf")
      + div("p5-p", 90, 1390, "Mempertahankan.. <b>berat</b>", "lab", f"font-size:48px;background:{SOFTRED}")
      + svg(f'<g id="p5-man">{person(520, 1590, 0.36, BLUE)}</g>'
            f'<g id="p5-rock"><path d="M640 1720 q-20 -150 90 -200 q120 -40 190 60 q50 90 0 140 Z" fill="{GREY}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M720 1600 q30 -20 60 0" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" opacity=".5"/></g>'
            + pline([(110, 1726), (980, 1726)], INK, 8, "p5-gl"), "p5-ro")
      + div("p5-bt", 90, 1780, "bertahun-tahun.. <b>kualitas sama</b>", "tag", "font-size:30px"))
type_in("#p5-h", w(5, "masalahnya"))
pop("#p5-hb", w(5, "otak"), 0.4, 2); key(w(5, "otak"))
pop("#p5-rt", w(5, "otak") + 0.3, 0.4, 2); key(w(5, "otak") + 0.3)
JS.append(f'tl.to("#p5-hb", {{"boxShadow": "0 0 0 14px rgba(255,200,61,.45), 10px 10px 0 rgba(43,33,24,.18)", "scale": 1.08, "duration": 0.25, "yoyo": true, "repeat": 3}}, {w(5, "semangat")});')
sfx(w(5, "semangat"), "sparkle.mp3", 0.12)
fade("#p5-hg", w(5, "pengen") - 0.2, 0.3)
type_in("#p5-ps", w(5, "pengen"), box=True)
type_in("#p5-bw", w(5, "butuh"), box=True)
tw("#p5-top", {"scaleY": 1, "svgOrigin": "290 800"}, {"scaleY": 0.15}, w(5, "butuh"), 3.0, "none")
tw("#p5-bot", {"scaleY": 0.1, "svgOrigin": "290 975"}, {"scaleY": 1}, w(5, "butuh"), 3.0, "none")
pop("#p5-gg", w(5, "gagal"), 0.4, 2); sfx(w(5, "gagal"), "error.mp3", 0.12)
type_in("#p5-m", w(5, "memulai"), box=True)
for k in range(len(CONF)):
    pop(f"#p5-c{k}", w(5, "seru") + k * 0.06, 0.35, 3)
sfx(w(5, "seru"), "pop.mp3", 0.24)
type_in("#p5-p", w(5, "mempertahankannya"), box=True)
draw("p5-gl", w(5, "mempertahankannya") + 0.3, 0.5)
fade("#p5-man", w(5, "bertahun-tahun") - 0.2, 0.3)
tw("#p5-rock", {"opacity": 0, "x": 60}, {"opacity": 1, "x": 0}, w(5, "bertahun-tahun") - 0.2, 0.4)
type_in("#p5-bt", w(5, "dengan"), box=True, sound=False); key(w(5, "dengan"))
wiggle("#p5-rock", w(5, "berat"), 3, 5)
panel("p5", *PX["p5"], p5)

# ---------------------------------------------------------------- P6 motivation goes up and down; systems keep it running
WAVE = [(120 + k * 14, 600 + 150 * math.sin(k * 14 / 840 * 2 * math.pi * 1.5 - 0.4)) for k in range(61)]
p6 = (div("p6-h", 90, 190, "Motivasi <b>naik turun</b>", "hd", "font-size:80px;width:900px")
      + svg(pline(WAVE, ORANGE, 12, "p6-wv") + pline([(120, 1000), (960, 1000)], GREEN, 14, "p6-sys"), "p6-g")
      + div("p6-sun", 200, 360, icon("sun", 100), "", "")
      + div("p6-sm", 330, 380, "semangat", "lab", f"font-size:36px;background:{YELLOW};padding:8px 20px")
      + div("p6-rb", 520, 770, "pengen <b>rebahan</b> aja", "tag", "font-size:32px")
      + div("p6-bn", 90, 860, "bisnis ikut <b>naik turun</b>", "tag", "font-size:34px")
      + div("p6-ss", 90, 1040, "<b>Sistem</b>.. tetap jalan", "lab", f"font-size:46px;background:{SOFTGREEN}")
      + vstack("p6-v", 90, 1190, [("p6-v0", f"{ico('checklist')}SOP.. jaga <b>kualitas</b>", w(6, "es-o-pe"), PAPER),
                                  ("p6-v1", f"{ico('calendar')}jadwal.. jaga <b>ritme</b>", w(6, "jadwal"), PAPER),
                                  ("p6-v2", f"{ico('target')}target <b>diukur</b>", w(6, "target"), PAPER),
                                  ("p6-v3", f"{ico('user')}yang <b>ngingetin</b>", w(6, "orang"), PAPER)], gap=18, width=900, size=40)
      + div("p6-ev", 90, 1700, "walau pemiliknya <b>lagi ngga semangat</b>", "tag", "font-size:34px"))
type_in("#p6-h", w(6, "motivasi"))
draw("p6-wv", w(6, "naik"), 2.6, "none")
pop("#p6-sun", w(6, "semangat") - 0.1, 0.4, 2)
pop("#p6-sm", w(6, "semangat"), 0.4, 2); key(w(6, "semangat"))
type_in("#p6-rb", w(6, "rebahan"), box=True)
type_in("#p6-bn", w(6, "hasilnya"), box=True)
draw("p6-sys", w(6, "yang") + 0.1, 0.7)
type_in("#p6-ss", w(6, "sistem"), box=True)
sfx(w(6, "sistem") + 0.3, "ui-action-complete.mp3", 0.2)
type_in("#p6-ev", w(6, "bahkan"), box=True)
panel("p6", *PX["p6"], p6)

# ---------------------------------------------------------------- P7 keep the goal, improve the method
CARA = [(130, 760), (200, 720), (270, 790), (350, 735), (420, 770), (480, 720), (560, 800), (640, 740), (700, 780), (780, 730), (860, 775), (940, 750)]
STEPS = [(600 + k * 62, 1760 - (k + 1) * 42) for k in range(6)]
p7 = (div("p7-h", 90, 190, "Bukan <b>keras kepala</b>", "hd", "font-size:90px;width:900px")
      + div("p7-ng", 90, 330, "ngulang <b>kesalahan yang sama</b>", "lab", "font-size:38px;background:#e6e0d4")
      + svg(strike("p7-nx", 80, 720, 372, w(7, "sama") + 0.1), "p7-nxs")
      + svg(arrow_svg(120, 600, 950, 600, INK, 14), "p7-ar")
      + div("p7-tj", 90, 480, f'{ico("lock", 50)}<b>tujuan</b> dijaga', "lab", f"font-size:40px;background:{YELLOW}")
      + svg(pline(CARA, BLUE, 10, "p7-cr"), "p7-crs")
      + div("p7-ca", 90, 830, "cara.. <b>boleh terus diperbaiki</b>", "tag", "font-size:34px")
      + div("p7-r0", 90, 960, f'{ico("lock", 44)}Pelanggan <b>balik lagi</b>', "lab", "font-size:42px")
      + div("p7-r0c", 130, 1065, "caranya <b>dicoba-coba</b>", "tag", "font-size:32px")
      + div("p7-r1", 90, 1170, f'{ico("lock", 44)}Kualitas <b>naik</b>', "lab", "font-size:42px")
      + div("p7-r1c", 130, 1275, "prosesnya <b>dibenahi</b>", "tag", "font-size:32px")
      + divider_h("p7-dv", 1390, w(7, "orang") - 0.3)
      + div("p7-kz", 90, 1430, "Kaizen", "hd", f"font-size:120px;color:{RUST}")
      + div("p7-kt", 90, 1600, "perbaikan kecil.. <b>terus-menerus</b>", "tag", "font-size:32px")
      + svg("".join(f'<rect id="p7-s{k}" x="{x}" y="{y}" width="62" height="{1760 - y}" fill="{SOFTGREEN if k % 2 else "#e6f2d8"}" stroke="{INK}" stroke-width="6"/>' for k, (x, y) in enumerate(STEPS)), "p7-sts"))
type_in("#p7-h", w(7, "tapi"))
pop("#p7-ng", w(7, "ngulang"), 0.4, 2); key(w(7, "ngulang"))
tw("#p7-ar", {"clipPath": "inset(0% 100% 0% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, w(7, "dijaga"), 0.6, "steps(14)")
type_in("#p7-tj", w(7, "tujuannya"), box=True)
draw("p7-cr", w(7, "caranya"), 1.0)
type_in("#p7-ca", w(7, "boleh"), box=True)
type_in("#p7-r0", w(7, "tujuannya", 2), box=True)
type_in("#p7-r0c", w(7, "caranya", 2), box=True, sound=False); key(w(7, "caranya", 2))
type_in("#p7-r1", w(7, "tujuannya", 3), box=True)
type_in("#p7-r1c", w(7, "prosesnya"), box=True, sound=False); key(w(7, "prosesnya"))
type_in("#p7-kz", w(7, "istilah"))
type_in("#p7-kt", w(7, "perbaikan"), box=True)
for k in range(len(STEPS)):
    grow_y(f"#p7-s{k}", w(7, "kecil") + k * 0.2, 0.3); key(w(7, "kecil") + k * 0.2)
sfx(w(7, "terus-menerus") + 0.3, "ui-action-complete.mp3", 0.2)
panel("p7", *PX["p7"], p7)

# ---------------------------------------------------------------- P8 four steps + the bamboo
RY8 = [350, 550, 750, 950]
ROOTS = [[(550, 1505), (430, 1580), (300, 1640), (200, 1700)], [(550, 1505), (570, 1620), (530, 1720)],
         [(550, 1505), (680, 1590), (800, 1640), (900, 1700)], [(550, 1505), (470, 1640), (400, 1760)],
         [(550, 1505), (640, 1680), (700, 1770)]]
p8 = (div("p8-h", 90, 190, "Mulainya <b>gimana</b>?", "hd", "font-size:90px;width:900px")
      + num("p8-n0", 1, 90, RY8[0], w(8, "pilih"))
      + div("p8-t0", 240, RY8[0] + 6, "Pilih yang <b>udah jalan</b>", "hd", "font-size:50px;width:740px")
      + div("p8-x0", 240, RY8[0] + 80, "jangan buru-buru <b>diganti</b>", "tag", "font-size:30px")
      + num("p8-n1", 2, 90, RY8[1], w(8, "tentuin"))
      + div("p8-t1", 240, RY8[1] + 6, "Tentuin <b>jangka waktunya</b>", "hd", "font-size:50px;width:740px")
      + div("p8-x1", 240, RY8[1] + 80, "misalnya <b>3 bulan</b>", "tag", "font-size:30px")
      + num("p8-n2", 3, 90, RY8[2], w(8, "bikin"))
      + div("p8-t2", 240, RY8[2] + 6, "Bikin <b>sistemnya</b>", "hd", "font-size:50px;width:740px")
      + div("p8-x2", 240, RY8[2] + 80, "biar ngga <b>nunggu mood</b>", "tag", "font-size:30px")
      + num("p8-n3", 4, 90, RY8[3], w(8, "dan"))
      + div("p8-t3", 240, RY8[3] + 6, "Perbaiki <b>1 hal kecil</b>", "hd", "font-size:50px;width:740px")
      + div("p8-x3", 240, RY8[3] + 80, "tiap <b>minggu</b>", "tag", "font-size:30px")
      + divider_h("p8-dv", 1150, w(8, "kayak") - 0.3)
      + div("p8-bb", 90, 1200, "kayak nanem <b>bambu</b>", "tag", "font-size:34px")
      + svg(f'<rect id="p8-soil" x="100" y="1505" width="880" height="300" rx="20" fill="{SOIL}"/>'
            + pline([(100, 1505), (980, 1505)], ROOT_C, 10, "p8-gl")
            + "".join(pline(r, ROOT_C, 8, f"p8-r{k}") for k, r in enumerate(ROOTS))
            + f'<g id="p8-bam"><rect x="525" y="1260" width="50" height="245" rx="10" fill="{BAMBOO}" stroke="{INK}" stroke-width="6"/>'
              + "".join(f'<line x1="525" y1="{y}" x2="575" y2="{y}" stroke="{INK}" stroke-width="6"/>' for y in (1330, 1400, 1460))
              + f'<path d="M575 1320 q60 -30 90 -10 q-50 30 -90 20 Z" fill="{GREEN}" stroke="{INK}" stroke-width="5"/>'
              + f'<path d="M525 1400 q-60 -30 -90 -10 q50 30 90 20 Z" fill="{GREEN}" stroke="{INK}" stroke-width="5"/></g>'
            + f'<path id="p8-spr" d="M550 1505 v-34 M550 1484 q-24 -4 -30 -24 q22 0 30 20" fill="none" stroke="{GREEN}" stroke-width="7" stroke-linecap="round"/>', "p8-bs")
      + div("p8-ak", 90, 1810, "akarnya <b>dulu</b>", "tag", "font-size:32px")
      + div("p8-ny", 640, 1260, "batangnya <b>nyusul</b>", "tag", "font-size:32px"))
type_in("#p8-h", w(8, "jadi"))
for k, word in enumerate(("pilih", "tentuin", "bikin", "perbaiki")):
    type_in(f"#p8-t{k}", w(8, word))
type_in("#p8-x0", w(8, "jangan"), box=True, sound=False); key(w(8, "jangan"))
type_in("#p8-x1", w(8, "misalnya"), box=True, sound=False); key(w(8, "misalnya"))
type_in("#p8-x2", w(8, "biar"), box=True, sound=False); key(w(8, "biar"))
type_in("#p8-x3", w(8, "minggu"), box=True, sound=False); key(w(8, "minggu"))
type_in("#p8-bb", w(8, "kayak"), box=True)
fade("#p8-soil", w(8, "nanem"), 0.3); draw("p8-gl", w(8, "nanem"), 0.4)
fade("#p8-spr", w(8, "awal"), 0.3)
for k in range(len(ROOTS)):
    draw(f"p8-r{k}", w(8, "tumbuh") + k * 0.2, 0.6, "power1.out")
type_in("#p8-ak", w(8, "akarnya"), box=True)
grow_y("#p8-bam", w(8, "batangnya"), 0.8); sfx(w(8, "batangnya"), "sparkle.mp3", 0.16)
to("#p8-spr", {"opacity": 0}, w(8, "batangnya"), 0.2, "none")
type_in("#p8-ny", w(8, "nyusul"), box=True)
panel("p8", *PX["p8"], p8)

# ---------------------------------------------------------------- P9 few people last
RY9 = [(360, "3 hari", 8, "tiga", 1, ORANGE), (520, "3 bulan", 5, "tiga", 2, ORANGE),
       (680, "3 tahun", 3, "tiga", 3, ORANGE), (840, "10 tahun", 1, "sepuluh", 1, GREEN)]
p9 = div("p9-h", 90, 190, "Sanggup <b>berapa lama</b>?", "hd", "font-size:74px;width:900px")
figs = ""
for r, (y, lab, n, word, occ, col) in enumerate(RY9):
    p9 += div(f"p9-l{r}", 90, y + 10, lab, "tag", "font-size:32px")
    t = w(9, word, occ)
    type_in(f"#p9-l{r}", t - 0.15, box=True, sound=False); key(t - 0.15)
    for k in range(n):
        figs += f'<g id="p9-f{r}-{k}">{fig(330 + k * 82, y + 22, col)}</g>'
        pop(f"#p9-f{r}-{k}", t + k * 0.05, 0.3, 2)
p9 += (svg(figs, "p9-fs")
       + div("p9-jb", 540, 850, "jarang banget", "stamp", f"font-size:54px;color:{RUST};border-color:{RUST}")
       + divider_h("p9-dv", 1000, w(9, "produk") - 0.3)
       + div("p9-ha", 90, 1050, f'{ico("copy", 48)}bisa <b>ditiru</b>', "lab", "font-size:40px;background:#e6e0d4")
       + vstack("p9-va", 90, 1170, [("p9-a0", "produk", w(9, "produk"), PAPER), ("p9-a1", "harga", w(9, "harga"), PAPER),
                                   ("p9-a2", "iklan", w(9, "iklan"), PAPER)], gap=16, width=420, size=40)
       + div("p9-hb", 560, 1050, f'{ico("lock", 48)}susah <b>ditiru</b>', "lab", f"font-size:40px;background:{SOFTGREEN}")
       + vstack("p9-vb", 560, 1170, [("p9-b0", "pengalaman", w(9, "pengalaman"), PAPER), ("p9-b1", "kepercayaan", w(9, "kepercayaan"), PAPER),
                                    ("p9-b2", "disiplin", w(9, "disiplin"), PAPER)], gap=16, width=420, size=40)
       + div("p9-q", 90, 1560, "dibangun <b>bertahun-tahun</b>", "hq", "width:900px;font-size:52px"))
type_in("#p9-h", w(9, "banyak"))
stamp("#p9-jb", w(9, "jarang"), -6); key(w(9, "jarang"))
pop("#p9-ha", w(9, "produk") - 0.1, 0.4, 2); key(w(9, "produk") - 0.1)
to("#p9-va", {"opacity": 0.45}, w(9, "tapi"), 0.4)
pop("#p9-hb", w(9, "tapi"), 0.4, 2); key(w(9, "tapi"))
type_in("#p9-q", w(9, "dibangun"), box=True)
sfx(w(9, "susah") + 0.2, "ui-action-complete.mp3", 0.22)
panel("p9", *PX["p9"], p9)

# ---------------------------------------------------------------- P10 closing: a calendar full of ticks
CAL_C, CAL_R = 10, 4
cells = "".join('<div class="cell"><span class="ck">✓</span></div>' for _ in range(CAL_C * CAL_R))
p10 = (div("p10-ms", 90, 190, "Menurut saya..", "tag", "font-size:38px")
       + div("p10-h", 90, 290, "Keunggulan ngga selalu<br/>dari yang..", "hd", "font-size:62px;width:900px")
       + div("p10-h2", 90, 425, "<b>ngga bisa dilakuin</b> orang lain", "hd", "font-size:62px;width:900px")
       + div("p10-a", 90, 560, "bisa dilakuin <b>semua orang</b>", "lab", "font-size:42px")
       + div("p10-b", 90, 680, "ngga semua <b>sanggup terus-menerus</b>", "lab", f"font-size:42px;background:{YELLOW}")
       + div("p10-cal", 90, 830, cells, "cal")
       + div("p10-mb", 90, 1230, "membosankan.. <b>memang</b>", "tag", "font-size:36px")
       + div("p10-k", 90, 1320, "Justru itu <b>kuncinya</b>.", "hd", "font-size:88px;width:900px")
       + div("p10-ph", 110, 1540, '<img src="assets/images/vatih-foto.jpg" alt="" />', "photo")
       + div("p10-end", 470, 1630, "Semoga<br/>bermanfaat.", "hd", "font-size:66px;width:520px"))
type_in("#p10-ms", w(10, "menurut"), box=True, sound=False)
type_in("#p10-h", w(10, "keunggulan"))
type_in("#p10-h2", w(10, "ngga", 2))
type_in("#p10-a", w(10, "bisa", 2), box=True)
type_in("#p10-b", w(10, "ngga", 3), box=True)
fade("#p10-cal", w(10, "ngelakuinnya") - 0.3, 0.3)
JS.append(f'tl.fromTo("#p10-cal .ck", {{"opacity": 0, "scale": 0}}, {{"opacity": 1, "scale": 1, "duration": 0.12, "stagger": 0.03, "ease": "back.out(2)"}}, {w(10, "ngelakuinnya")});')
for k in range(6):
    key(w(10, "ngelakuinnya") + k * 0.22)
sfx(w(10, "ngelakuinnya") + 1.3, "ui-action-complete.mp3", 0.22)
type_in("#p10-mb", w(10, "membosankan"), box=True)
type_in("#p10-k", w(10, "justru", 2))
pop("#p10-ph", w(10, "semoga") - 0.2, 0.45, 1.8)
type_in("#p10-end", w(10, "semoga"))
panel("p10", *PX["p10"], p10)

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
go("p10", 10, 1.8, -0.6, 0.65)

# ================================================================== write
write(f"""
.num {{ width: 120px; height: 120px; border-radius: 30px; background: {RUST}; color: #fff; border: 7px solid {INK}; font: 900 80px/104px "Rubik"; text-align: center;
  box-shadow: 8px 8px 0 rgba(43,33,24,.18); }}
.row {{ display: flex; align-items: center; gap: 28px; width: 900px; }}
.row .tx {{ font: 800 42px/1.1 "Rubik"; white-space: nowrap; }}
.row .tx b {{ color: {RUST}; }}
.cnt {{ position: relative; margin-left: auto; width: 200px; height: 74px; }}
.cnt span {{ position: absolute; right: 0; top: 0; padding: 8px 18px; border: 6px solid {INK}; border-radius: 16px; background: #fff; font: 900 36px/1.2 "Rubik"; white-space: nowrap; }}
.cnt span.big {{ background: {YELLOW}; opacity: 0; }}
.btn {{ width: 430px; padding: 34px 0; border: 8px solid {INK}; border-radius: 30px; text-align: center; font: 900 52px "Rubik"; box-shadow: 10px 10px 0 rgba(43,33,24,.18); }}
.cal {{ display: grid; grid-template-columns: repeat({CAL_C}, 80px); gap: 10px; }}
.cal .cell {{ width: 80px; height: 80px; border: 5px solid {INK}; border-radius: 12px; background: #fff; position: relative; }}
.cal .ck {{ position: absolute; inset: 0; display: block; text-align: center; font: 900 54px/70px "Rubik"; color: {GREEN}; }}
.photo {{ width: 320px; height: 320px; border-radius: 50%; overflow: hidden; border: 10px solid {INK}; box-shadow: 12px 12px 0 rgba(43,33,24,.16); }}
.photo img {{ width: 100%; height: 100%; object-fit: cover; }}
""")

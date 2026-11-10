"""Episode 05 "Model Bisnis Sewa": every scene, keyed to the spoken words in tools/timing.json.

  python tools/assemble.py   (VO 1.2x + timing)
  python tools/build.py      (index.html + compositions/s1..s10.html)

Items are generic drawings (no real brands).
"""
from art import (BLUE, GREEN, GROUND, INK, ORANGE, PAPER, RED, RUST, YELLOW, arrow_down, camera, check, clapper, coin, dress,
                 lamp, office, person, phone, speaker, stamp, stroller, tent)
from hf import ANIM, TOTAL, Scene, key, line, sfx, svg, tx, typing, write_root, T  # noqa: F401

END = TOTAL
GROUND_SVG = f'<rect x="-100" y="1500" width="1300" height="500" fill="{GROUND}"/><rect x="-100" y="1494" width="1300" height="12" fill="{INK}"/>'


def w(n, word, occ=1):
    """Start of the occ-th word in line n that equals `word` once punctuation is stripped (exact, case-insensitive)."""
    k = 0
    want = word.lower()
    for x in T["lines"][n - 1]["words"]:
        if x["w"].lower().strip(",.?!:") == want:
            k += 1
            if k == occ:
                return x["start"]
    raise KeyError(f"{word!r} #{occ} not in line {n}")


def chip_title(sid, n, text, top=200):
    return (f'<div id="{sid}" style="position:absolute;left:90px;top:{top}px;width:900px;display:flex;align-items:center;gap:22px">'
            f'<div id="{sid}-n" class="chip" style="flex:none">{n}</div><div id="{sid}-t" class="lab" style="font-size:54px;max-width:740px">{text}</div></div>')


def before(n, pad=0.2):
    return round(line(n)["start"] - pad, 2)


def money(id_, left, top, label, value, color=INK, width=420, extra=""):
    """Price card: small label over a big number."""
    return (f'<div id="{id_}" class="card" style="left:{left}px;top:{top}px;width:{width}px;height:200px;{extra}">'
            f'<div style="position:absolute;left:0;width:{width}px;top:26px;text-align:center;font:700 36px \'Open Sans\';color:{INK}">{label}</div>'
            f'<div style="position:absolute;left:0;width:{width}px;top:82px;text-align:center;font:900 76px Rubik;color:{color}">{value}</div></div>')


B = [0.0] + [before(n) for n in range(2, 11)] + [END]
S = []

# ================================================================ S1 hook
s = Scene("s1", B[0], B[1])
s1 = (camera("s1-cam", 540, 1080, 1.5)
      + f'<g transform="translate(790,860)"><g id="s1-tag"><path d="M-110 -50 H70 L120 0 L70 50 H-110Z" fill="{PAPER}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
      f'<circle cx="70" cy="0" r="10" fill="{INK}"/><text x="-20" y="16" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="44" fill="{INK}">Rp 15 jt</text>'
      f'<path id="s1-x" d="M-120 -10 L130 10" stroke="{RED}" stroke-width="14" stroke-linecap="round"/></g></g>')
s.shot("hook", B[0], B[1], f"""{svg(s1)}
{tx("s1-a", "Bisnis <b>sewa</b>:", 200, 96)}
{tx("s1-b", "paling masuk akal.", 320, 80)}
<div id="s1-m" class="tag" style="left:390px;top:540px;font-size:40px">modalnya?</div>
<div style="position:absolute;left:90px;top:1380px;width:900px;text-align:center"><div id="s1-p" class="lab" style="font-size:60px;background:{YELLOW}">bukan harga, tapi <b>penyusutan</b></div></div>""", "sh grid")
s.rise("#s1-a", w(1, "bisnis")); typing(w(1, "bisnis"))
s.rise("#s1-b", w(1, "paling")); typing(w(1, "paling"))
s.pop("#s1-cam", w(1, "kenapa"), 0.45, 2); sfx(w(1, "kenapa"), "pop.mp3", 0.3)
s.rise("#s1-m", w(1, "modal")); key(w(1, "modal"))
s.pop("#s1-tag", w(1, "harga"), 0.4); key(w(1, "harga"))
s.tw("#s1-x", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1}, w(1, "bukan"), 0.25)
s.pop("#s1-p", w(1, "tapi"), 0.45, 2); key(w(1, "tapi"), 0.45)
s.write(); S.append(s)

# ================================================================ S2 concept: the item comes back, only the difference is spent
s = Scene("s2", B[1], B[2])
h2b = round(w(2, "jadi") - 0.15, 2)
loop = (camera("s2-cam", 540, 900, 1.1) + person("s2-renter", 880, 1500, ORANGE, 1.0)
        + f'<g id="s2-arr"><path d="M680 760 Q800 640 880 820" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-dasharray="22 16"/>'
        f'<path d="M860 780 L884 828 L830 820" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M820 1180 Q700 1300 560 1080" fill="none" stroke="{GREEN}" stroke-width="10" stroke-linecap="round" stroke-dasharray="22 16"/>'
        f'<path d="M550 1130 L558 1076 L604 1104" fill="none" stroke="{GREEN}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g>'
        + GROUND_SVG)
s.shot("loop", B[1], h2b, f"""{svg(loop)}
{tx("s2-a", "Barangnya <b>ngga hilang</b>.", 200, 80)}
<div id="s2-l1" class="tag" style="left:700px;top:560px;font-size:36px">disewa</div>
<div id="s2-l2" class="tag" style="left:150px;top:1240px;font-size:36px;background:{GREEN}">kembali</div>
<div id="s2-s" class="lab" style="position:absolute;left:160px;top:1560px;font-size:52px">bisa <b>dijual lagi</b> harga pasar</div>""", "sh grid")
s.rise("#s2-a", w(2, "barang")); typing(w(2, "barang"))
s.pop("#s2-cam", w(2, "barang"), 0.4)
s.pop("#s2-renter", w(2, "sewain"), 0.4); s.rise("#s2-l1", w(2, "sewain")); key(w(2, "sewain"))
s.tw("#s2-arr", {"opacity": 0}, {"opacity": 1}, w(2, "sewain") + 0.2, 0.4)
s.rise("#s2-l2", w(2, "hilang")); key(w(2, "hilang"))
s.rise("#s2-s", w(2, "dijual")); key(w(2, "dijual")); sfx(w(2, "harga"), "cha-ching-cut.mp3", 0.2)

bars = (f'<rect x="200" y="1500" width="680" height="8" fill="{INK}"/>'
        f'<g id="s2-b1"><rect x="240" y="800" width="240" height="700" rx="10" fill="{ORANGE}" stroke="{INK}" stroke-width="6"/></g>'
        f'<g id="s2-b2"><rect x="600" y="900" width="240" height="600" rx="10" fill="{YELLOW}" stroke="{INK}" stroke-width="6"/></g>'
        f'<g id="s2-gap"><rect x="600" y="800" width="240" height="100" rx="10" fill="{RED}" opacity=".25" stroke="{RED}" stroke-width="6" stroke-dasharray="16 10"/>'
        f'<path d="M870 800 H910 V900 H870" fill="none" stroke="{RED}" stroke-width="8"/></g>')
s.shot("diff", h2b, B[2], f"""{svg(bars)}
{tx("s2-c", "Yang keluar cuma <b>selisihnya</b>.", 200, 76)}
<div id="s2-k1" class="tx" style="top:1530px;left:190px;width:340px;font-size:44px">beli</div>
<div id="s2-k2" class="tx" style="top:1530px;left:550px;width:340px;font-size:44px">jual lagi</div>
<div id="s2-d" class="lab" style="position:absolute;left:250px;top:560px;font-size:64px;background:{YELLOW}">= <b>depresiasi</b></div>""", "sh grid")
s.rise("#s2-c", w(2, "jadi")); typing(w(2, "jadi"))
s.tw("#s2-b1", {"scaleY": 0, "transformOrigin": "50% 100%"}, {"scaleY": 1}, w(2, "keluarin"), 0.45); s.rise("#s2-k1", w(2, "keluarin")); key(w(2, "keluarin"))
s.tw("#s2-b2", {"scaleY": 0, "transformOrigin": "50% 100%"}, {"scaleY": 1}, w(2, "cuma"), 0.45); s.rise("#s2-k2", w(2, "cuma")); key(w(2, "cuma"))
s.pop("#s2-gap", w(2, "selisihnya"), 0.4); sfx(w(2, "selisihnya"), "pop.mp3", 0.3)
s.pop("#s2-d", w(2, "depresiasi"), 0.45, 2); key(w(2, "depresiasi"), 0.45)
s.write(); S.append(s)

# ================================================================ S3 buy second: price curve
s = Scene("s3", B[2], B[3])
# value over time: new 100 -> second ~75 (steep), then slow to ~67
X0, X1, X2, Y0 = 170, 470, 930, 760
ypx = lambda pct: Y0 + (100 - pct) * 14   # 1 % = 14 px
curve = (f'<path d="M{X0 - 20} 1420 H960 M{X0 - 20} 1420 V700" stroke="{INK}" stroke-width="8" stroke-linecap="round" fill="none"/>'
         f'<g id="s3-c1"><path d="M{X0} {ypx(100)} L{X1} {ypx(75)}" stroke="{RED}" stroke-width="16" stroke-linecap="round"/></g>'
         f'<g id="s3-c2"><path d="M{X1} {ypx(75)} L{X2} {ypx(67)}" stroke="{GREEN}" stroke-width="16" stroke-linecap="round"/></g>'
         f'<g transform="translate({X0},{ypx(100)})"><g id="s3-d0"><circle r="22" fill="{ORANGE}" stroke="{INK}" stroke-width="6"/></g></g>'
         f'<g transform="translate({X1},{ypx(75)})"><g id="s3-d1"><circle r="22" fill="{YELLOW}" stroke="{INK}" stroke-width="6"/></g></g>'
         f'<g transform="translate({X2},{ypx(67)})"><g id="s3-d2"><circle r="22" fill="{GREEN}" stroke="{INK}" stroke-width="6"/></g></g>')
s.shot("curve", B[2], B[3], f"""{svg(curve)}
{tx("s3-a", "Belanjanya: <b>beli second</b>.", 200, 76)}
<div id="s3-n0" class="tag" style="left:110px;top:{ypx(100) - 110}px;font-size:34px">baru</div>
<div id="s3-n1" class="tag" style="left:400px;top:{ypx(75) + 40}px;font-size:34px">second</div>
<div id="s3-p1" class="lab" style="position:absolute;left:330px;top:{ypx(100) - 120}px;font-size:56px;color:{RED}">−20~30%</div>
<div id="s3-p2" class="lab" style="position:absolute;left:640px;top:{ypx(70) - 190}px;font-size:56px;color:{GREEN}">±10%</div>
<div id="s3-sl" class="tag" style="left:620px;top:{ypx(70) + 90}px;font-size:34px;background:{GREEN}">turunnya pelan</div>
<div id="s3-t" class="tx" style="top:1450px;font:700 38px 'Open Sans'">harga barang dari waktu ke waktu</div>""", "sh grid")
s.rise("#s3-a", w(3, "mending")); typing(w(3, "mending"))
s.tw("#s3-t", {"opacity": 0}, {"opacity": 1}, w(3, "harga"), 0.3)
s.pop("#s3-d0", w(3, "harga"), 0.35); s.rise("#s3-n0", w(3, "harga")); key(w(3, "harga"))
s.tw("#s3-c1", {"opacity": 0, "scale": 0, "transformOrigin": "0% 0%"}, {"opacity": 1, "scale": 1}, w(3, "turun"), 0.5, "power2.out")
s.pop("#s3-d1", w(3, "turun") + 0.4, 0.35); s.rise("#s3-n1", w(3, "turun") + 0.4)
s.pop("#s3-p1", w(3, "dua"), 0.4); key(w(3, "dua"), 0.45)
s.tw("#s3-c2", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1}, w(3, "turunnya"), 0.7, "power1.out")
s.pop("#s3-d2", w(3, "pelan"), 0.35); s.rise("#s3-sl", w(3, "pelan")); key(w(3, "pelan"))
s.pop("#s3-p2", w(3, "sepuluh"), 0.4); key(w(3, "sepuluh"), 0.45)
s.write(); S.append(s)

# ================================================================ S4 the camera example (two shots)
s = Scene("s4", B[3], B[4])
h4b = round(w(4, "kalo") - 0.15, 2)
cards = (money("s4-m1", 90, 700, "Baru", "Rp 20 jt", "#6f6455")
         + money("s4-m2", 570, 700, "Beli second", "Rp 15 jt", INK)
         + money("s4-m3", 90, 960, "Setahun, jual lagi", "Rp 13,5 jt", INK)
         + money("s4-m4", 570, 960, "Penyusutan", "Rp 1,5 jt", INK, extra=f"background:{YELLOW}"))
s.shot("calc", B[3], h4b, f"""{svg(camera("s4-cam", 540, 1420, 1.2) + GROUND_SVG.replace('1500', '1560').replace('1494', '1554'))}
{tx("s4-a", "Contoh: <b>kamera</b>", 220, 84)}
{cards}
<div id="s4-x" data-layout-allow-occlusion style="position:absolute;left:120px;top:822px;width:360px;height:14px;border-radius:7px;background:{RED}"></div>""", "sh grid")
s.rise("#s4-a", w(4, "contoh")); typing(w(4, "contoh"))
s.pop("#s4-cam", w(4, "kamera"), 0.45, 2); sfx(w(4, "kamera"), "pop.mp3", 0.3)
s.rise("#s4-m1", w(4, "dua")); key(w(4, "dua"))
s.rise("#s4-m2", w(4, "second-nya")); key(w(4, "second-nya"))
s.tw("#s4-x", {"scaleX": 0, "transformOrigin": "0% 50%"}, {"scaleX": 1}, w(4, "second-nya") + 0.3, 0.3)
s.rise("#s4-m3", w(4, "dijual")); key(w(4, "dijual"))
s.pop("#s4-m4", w(4, "penyusutannya"), 0.45, 2); key(w(4, "penyusutannya"), 0.45); sfx(w(4, "setengah", 2), "pop.mp3", 0.25)

cal = ""
for k in range(8):
    cx, cy = 210 + (k % 4) * 220, 760 + (k // 4) * 220
    cal += (f'<g transform="translate({cx},{cy})"><g id="s4-d{k}"><rect x="-85" y="-85" width="170" height="170" rx="22" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-85" y="-85" width="170" height="44" rx="14" fill="{RUST}"/>'
            f'<text x="0" y="50" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="58" fill="{INK}">{k + 1}</text></g></g>')
s.shot("days", h4b, B[4], f"""{svg(cal)}
{tx("s4-b", "Sewa <b>Rp 200 rb</b>/hari", 220, 84)}
<div id="s4-c" class="lab" style="position:absolute;left:150px;top:1250px;font-size:54px">8 × 200 rb = <b>Rp 1,6 jt</b> ✓</div>
<div id="s4-u" class="card" style="left:90px;top:1440px;width:900px;height:200px;background:{YELLOW}">
<div style="position:absolute;left:0;width:900px;top:30px;text-align:center;font:900 72px Rubik;color:{INK}">sisanya <span style="color:{RUST}">untung</span></div>
<div style="position:absolute;left:0;width:900px;top:126px;text-align:center;font:700 34px 'Open Sans';color:{INK}">setelah dipotong biaya operasional</div></div>""", "sh grid")
s.rise("#s4-b", w(4, "kalo")); typing(w(4, "kalo"))
for k in range(8):
    t0 = w(4, "delapan") + k * 0.11
    s.pop(f"#s4-d{k}", t0, 0.3, 2)
    if k % 2 == 0:
        key(t0, 0.3)
s.rise("#s4-c", w(4, "penyusutannya", 2)); sfx(w(4, "ketutup"), "ui-action-complete.mp3", 0.3)
s.rise("#s4-u", w(4, "sisanya")); s.tw("#s4-u", {"scale": 1}, {"scale": 1.05}, w(4, "biaya"), 0.3, later=True); key(w(4, "biaya"), 0.3)
s.tw("#s4-u", {"scale": 1.05}, {"scale": 1}, w(4, "keuntungan"), 0.3, later=True); sfx(w(4, "keuntungan"), "cha-ching-cut.mp3", 0.3)
s.write(); S.append(s)

# ================================================================ S5 the renter wins too
s = Scene("s5", B[4], B[5])
h5b = round(w(5, "hitung-hitungan") - 0.15, 2)
opt = (person("s5-p", 540, 1500, ORANGE, 1.1) + GROUND_SVG)
s.shot("choose", B[4], h5b, f"""{svg(opt)}
{tx("s5-a", "Penyewa juga <b>untung</b>.", 200, 80)}
<div id="s5-buy" class="card" style="left:90px;top:520px;width:420px;height:380px">
<div style="position:absolute;left:0;width:420px;top:30px;text-align:center;font:900 56px Rubik;color:{INK}">Beli</div>
<div id="s5-bp" style="position:absolute;left:0;width:420px;top:120px;text-align:center;font:900 64px Rubik;color:{RED}">belasan–<br />puluhan jt</div>
<div id="s5-bk" style="position:absolute;left:0;width:420px;top:300px;text-align:center;font:700 32px 'Open Sans';color:{INK}">dipakai kadang-kadang</div></div>
<div id="s5-rent" class="card" style="left:570px;top:520px;width:420px;height:380px;background:{YELLOW}">
<div style="position:absolute;left:0;width:420px;top:30px;text-align:center;font:900 56px Rubik;color:{INK}">Sewa</div>
<div style="position:absolute;left:0;width:420px;top:120px;text-align:center;font:900 64px Rubik;color:{GREEN}">ratusan rb<br />/hari</div>
<div style="position:absolute;left:0;width:420px;top:300px;text-align:center;font:700 32px 'Open Sans';color:{INK}">bayar pas dipakai</div></div>
<div id="s5-xx" style="position:absolute;left:110px;top:700px;width:380px;height:14px;border-radius:7px;background:{RED};transform:rotate(-12deg)"></div>""", "sh grid")
s.rise("#s5-a", w(5, "penyewanya")); typing(w(5, "penyewanya"))
s.pop("#s5-p", w(5, "penyewanya"), 0.4)
s.tw("#s5-buy", {"opacity": 0, "x": -80}, {"opacity": 1, "x": 0}, w(5, "daripada"), 0.35); key(w(5, "daripada"))
s.tw("#s5-bp", {"opacity": 0}, {"opacity": 1}, w(5, "belasan"), 0.25); s.tw("#s5-bp", {"scale": 1}, {"scale": 1.12}, w(5, "puluhan"), 0.25, later=True); key(w(5, "belasan")); sfx(w(5, "puluhan"), "cha-ching-cut.mp3", 0.2)
s.tw("#s5-bk", {"opacity": 0}, {"opacity": 1}, w(5, "kadang-kadang"), 0.25); key(w(5, "kadang-kadang"))
s.tw("#s5-rent", {"opacity": 0, "x": 80}, {"opacity": 1, "x": 0}, w(5, "mending"), 0.35); key(w(5, "mending"))
s.tw("#s5-xx", {"opacity": 0}, {"opacity": 1}, w(5, "ratusan"), 0.25)
s.tw("#s5-rent", {"scale": 1}, {"scale": 1.06}, w(5, "hari"), 0.3, later=True); sfx(w(5, "hari"), "ui-action-complete.mp3", 0.3)

duo = (person("s5-o", 330, 1500, RUST, 1.1) + person("s5-r", 750, 1500, ORANGE, 1.1) + GROUND_SVG
       + check("s5-k1", 330, 1080, 60) + check("s5-k2", 750, 1080, 60))
s.shot("both", h5b, B[5], f"""{svg(duo)}
{tx("s5-b", "Hitungannya<br /><b>lebih masuk akal</b>.", 220, 84)}
<div id="s5-t1" class="tag" style="left:200px;top:1540px;font-size:36px">yang nyewain</div>
<div id="s5-t2" class="tag" style="left:640px;top:1540px;font-size:36px">penyewa</div>
<div id="s5-ss" class="lab" style="position:absolute;left:260px;top:620px;font-size:64px;background:{YELLOW}">Sama-sama <b>untung</b></div>""", "sh grid")
s.rise("#s5-b", w(5, "hitung-hitungan")); typing(w(5, "hitung-hitungan"))
s.pop("#s5-o", w(5, "jauh"), 0.35); s.pop("#s5-r", w(5, "jauh") + 0.1, 0.35)
s.rise("#s5-t1", w(5, "lebih")); s.rise("#s5-t2", w(5, "lebih") + 0.1); key(w(5, "lebih"))
s.pop("#s5-ss", w(5, "sama-sama"), 0.45, 2); key(w(5, "sama-sama"), 0.45)
s.pop("#s5-k1", w(5, "untung", 2), 0.35); s.pop("#s5-k2", w(5, "untung", 2) + 0.1, 0.35); sfx(w(5, "untung", 2), "ui-action-complete.mp3", 0.3)
s.write(); S.append(s)

# ================================================================ S6 choose the right items
s = Scene("s6", B[5], B[6])
h6b = round(w(6, "kamera") - 0.15, 2)
s.shot("rule", B[5], h6b, f"""{chip_title("s6-t", "?", "Ngga semua barang cocok")}
<div id="s6-r1" class="card" style="left:90px;top:560px;width:900px;height:250px">
<div style="position:absolute;left:40px;top:40px;font:900 64px Rubik;color:{INK}">Harga <span style="color:{RUST}">stabil</span></div>
<div style="position:absolute;left:40px;top:140px;font:700 40px 'Open Sans';color:{INK}">di pasar second</div></div>
<div id="s6-r2" class="card" style="left:90px;top:880px;width:900px;height:250px">
<div style="position:absolute;left:40px;top:40px;font:900 64px Rubik;color:{INK}">Sering <span style="color:{RUST}">dibutuhin</span></div>
<div style="position:absolute;left:40px;top:140px;font:700 40px 'Open Sans';color:{INK}">tapi jarang dibeli</div></div>
<div id="s6-r3" class="lab" style="position:absolute;left:250px;top:1220px;font-size:52px;background:{YELLOW}">dipakai <b>sesekali</b></div>""", "sh grid")
s.pop("#s6-t-n", w(6, "tapi"), 0.4); key(w(6, "tapi")); s.rise("#s6-t-t", w(6, "ngga")); typing(w(6, "ngga"))
s.tw("#s6-r1", {"opacity": 0, "x": -80}, {"opacity": 1, "x": 0}, w(6, "stabil"), 0.35); key(w(6, "stabil"))
s.tw("#s6-r2", {"opacity": 0, "x": -80}, {"opacity": 1, "x": 0}, w(6, "sering"), 0.35); key(w(6, "sering"))
s.pop("#s6-r3", w(6, "sesekali"), 0.4); key(w(6, "sesekali"))

items = [("s6-i0", camera("s6-i0", 280, 700, 0.85), "Kamera", 280, 840, "kamera"),
         ("s6-i1", tent("s6-i1", 780, 820, 0.95), "Alat camping", 780, 840, "alat"),
         ("s6-i2", dress("s6-i2", 280, 1230, 0.95), "Kebaya", 280, 1250, "kebaya"),
         ("s6-i3", stroller("s6-i3", 780, 1210, 1.0), "Stroller", 780, 1250, "stroller")]
art6 = "".join(a for _, a, *_ in items) + speaker("s6-i4", 280, 1640, 0.8) + phone("s6-ph", 800, 1520, 0.95) + arrow_down("s6-ad", 940, 1520, 0.8)
labs6 = "".join(f'<div id="{i}-l" class="tag" style="left:{x - 150}px;top:{y}px;width:300px;font-size:34px">{t}</div>' for i, _, t, x, y, _ in items)
s.shot("items", h6b, B[6], f"""{svg(art6)}
{tx("s6-h", "Contohnya:", 200, 72)}
{labs6}
<div id="s6-i4-l" class="tag" style="left:130px;top:1660px;width:300px;font-size:34px">Sound system</div>
<div id="s6-g" class="lab" style="position:absolute;left:540px;top:1700px;font-size:44px;background:{RED};color:#fff">gadget: hati-hati</div>""", "sh grid")
s.rise("#s6-h", w(6, "kamera")); typing(w(6, "kamera"), 0.4)
for i, _, _, _, _, kw in items:
    s.pop(f"#{i}", w(6, kw), 0.4, 2); s.rise(f"#{i}-l", w(6, kw) + 0.05); key(w(6, kw))
s.pop("#s6-i4", w(6, "sound"), 0.4, 2); s.rise("#s6-i4-l", w(6, "sound") + 0.05); key(w(6, "sound"))
s.pop("#s6-ph", w(6, "gadget"), 0.4); s.pop("#s6-g", w(6, "gadget") + 0.1, 0.4); key(w(6, "gadget"))
s.tw("#s6-ad", {"opacity": 0, "y": -80}, {"opacity": 1, "y": 0}, w(6, "anjlok"), 0.35, "power2.in"); sfx(w(6, "anjlok"), "error.mp3", 0.22)
s.tw("#s6-g", {"scale": 1}, {"scale": 1.08}, w(6, "hati-hati"), 0.25, later=True); key(w(6, "hati-hati"))
s.write(); S.append(s)

# ================================================================ S7 utilisation
s = Scene("s7", B[6], B[7])
h7b = round(w(7, "jadi") - 0.15, 2)
shelf = (f'<rect x="140" y="1000" width="800" height="22" rx="8" fill="{INK}"/><rect x="140" y="1360" width="800" height="22" rx="8" fill="{INK}"/>'
         f'<rect x="160" y="1022" width="16" height="560" fill="{INK}"/><rect x="904" y="1022" width="16" height="560" fill="{INK}"/>'
         + speaker("s7-idle", 330, 1360, 0.8) + camera("s7-out", 720, 920, 0.8)
         + "".join(f'<circle id="s7-dust{k}" cx="{280 + k * 50}" cy="{1120 - (k % 2) * 40}" r="8" fill="{"#9a8f80"}" opacity=".7"/>' for k in range(3)))
s.shot("shelf", B[6], h7b, f"""{svg(shelf + GROUND_SVG.replace('1500', '1582').replace('1494', '1576'))}
{tx("s7-a", "Seberapa sering<br /><b>barangnya keluar</b>?", 200, 80)}
<div id="s7-o" class="tag" style="left:580px;top:760px;font-size:36px;background:{GREEN}">laris</div>
<div id="s7-n" class="tag" style="left:200px;top:1420px;font-size:36px;background:{RED}">nganggur = Rp 0</div>""", "sh grid")
s.rise("#s7-a", w(7, "seberapa")); typing(w(7, "seberapa"))
s.pop("#s7-out", w(7, "keluar"), 0.4); s.rise("#s7-o", w(7, "keluar") + 0.1); key(w(7, "keluar"))
s.tw("#s7-out", {"x": 0}, {"x": 500}, w(7, "barang") - 0.1, 0.4, "power2.in", later=True); sfx(w(7, "barang"), "whoosh.mp3", 0.22)
s.tw("#s7-o", {"opacity": 1}, {"opacity": 0}, w(7, "barang") - 0.1, 0.25, later=True)
s.pop("#s7-idle", w(7, "nganggur"), 0.4)
for k in range(3):
    s.tw(f"#s7-dust{k}", {"opacity": 0, "y": -20}, {"opacity": 0.7, "y": 0}, w(7, "rak") + k * 0.1, 0.3)
s.rise("#s7-n", w(7, "ngasilin")); key(w(7, "ngasilin"))

cal = ""
busy = {0, 2, 3, 6, 9, 10, 13, 16, 17, 20, 23, 24, 27}
for k in range(28):
    cx, cy = 175 + (k % 7) * 122, 640 + (k // 7) * 122
    cal += (f'<rect id="s7-c{k}" x="{cx - 50}" y="{cy - 50}" width="100" height="100" rx="16" '
            f'fill="{GREEN if k in busy else PAPER}" stroke="{INK}" stroke-width="5"/>')
swap = (speaker("s7-sell", 260, 1530, 0.55) + coin("s7-co", 540, 1440, 44) + camera("s7-buy", 820, 1440, 0.6)
        + f'<g id="s7-ar"><path d="M370 1440 H470 M610 1440 H700" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
        f'<path d="M450 1416 L476 1440 L450 1464 M680 1416 L706 1440 L680 1464" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g>')
s.shot("month", h7b, B[7], f"""{svg(cal + swap)}
{tx("s7-b", "Pantau: sebulan<br />kesewa <b>berapa hari</b>?", 200, 76)}
<div id="s7-cnt" class="lab" style="position:absolute;left:310px;top:1150px;font-size:54px;background:{YELLOW}">13 / 28 hari</div>
<div id="s7-j" class="tag" style="left:150px;top:1610px;font-size:34px">jarang keluar? jual</div>
<div id="s7-l" class="tag" style="left:680px;top:1610px;font-size:34px;background:{GREEN}">yang laku</div>""", "sh grid")
s.rise("#s7-b", w(7, "jadi")); typing(w(7, "jadi"))
for k in range(28):
    s.pop(f"#s7-c{k}", w(7, "sebulan") + k * 0.04, 0.25, 2)
key(w(7, "sebulan"), 0.3); key(w(7, "kesewa"), 0.3)
s.pop("#s7-cnt", w(7, "hari"), 0.4); key(w(7, "hari"))
s.pop("#s7-sell", w(7, "jarang"), 0.35); s.rise("#s7-j", w(7, "jual")); key(w(7, "jual"))
s.pop("#s7-co", w(7, "uangnya"), 0.35); sfx(w(7, "uangnya"), "cha-ching-cut.mp3", 0.22)
s.tw("#s7-ar", {"opacity": 0}, {"opacity": 1}, w(7, "pindahin"), 0.3)
s.pop("#s7-buy", w(7, "laku"), 0.4); s.rise("#s7-l", w(7, "laku")); key(w(7, "laku"))
s.write(); S.append(s)

# ================================================================ S8 risk and SOP
s = Scene("s8", B[7], B[8])
h8b = round(w(8, "jaminan") - 0.15, 2)
risk = (camera("s8-cam", 330, 980, 0.95)
        + f'<path id="s8-crack" d="M300 900 L340 960 L310 1000 L350 1060" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
        + f'<g transform="translate(760,980)"><g id="s8-lost"><rect x="-150" y="-110" width="300" height="220" rx="24" fill="none" stroke="{INK}" stroke-width="6" stroke-dasharray="24 16"/>'
        f'<text x="0" y="40" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="130" fill="{RUST}">?</text></g></g>')
s.shot("risk", B[7], h8b, f"""{svg(risk)}
{tx("s8-a", "Risikonya?", 200, 96)}
<div id="s8-t1" class="tag" style="left:230px;top:1150px;font-size:38px;background:{RED}">rusak</div>
<div id="s8-t2" class="tag" style="left:680px;top:1150px;font-size:38px;background:{RED}">hilang</div>
<div id="s8-y" class="lab" style="position:absolute;left:150px;top:1380px;font-size:50px">bertahan <b>belasan tahun</b></div>
<div id="s8-z" class="lab" style="position:absolute;left:330px;top:1520px;font-size:56px;background:{YELLOW}">= ada <b>pola</b></div>""", "sh grid")
s.rise("#s8-a", w(8, "risikonya")); typing(w(8, "risikonya"), 0.5)
s.pop("#s8-cam", w(8, "rusak"), 0.4); s.tw("#s8-crack", {"opacity": 0}, {"opacity": 1}, w(8, "rusak") + 0.15, 0.15)
s.rise("#s8-t1", w(8, "rusak")); sfx(w(8, "rusak"), "error.mp3", 0.2)
s.pop("#s8-lost", w(8, "hilang"), 0.4); s.rise("#s8-t2", w(8, "hilang")); key(w(8, "hilang"))
s.rise("#s8-y", w(8, "bertahan")); key(w(8, "bertahan"))
s.pop("#s8-z", w(8, "artinya"), 0.4, 2); key(w(8, "artinya"))

sop = ["Jaminan identitas", "Deposit", "Foto sebelum &amp; sesudah", "Denda telat", "Daftar hitam"]
kws = [("jaminan", 1), ("deposit", 1), ("foto", 1), ("denda", 1), ("daftar", 1)]
checks = "".join(check(f"s8-k{k}", 170, 580 + k * 165, 52) for k in range(5))
rows8 = "".join(f'<div id="s8-r{k}" class="lab" style="position:absolute;left:250px;top:{540 + k * 165}px;font-size:50px">{t}</div>' for k, t in enumerate(sop))
s.shot("sop", h8b, B[8], f"""{svg(checks + stamp("s8-st", 540, 1500, "PERKUAT SOP", RUST, 600, -6, 72))}
{tx("s8-b", "Polanya:", 220, 84)}
{rows8}""", "sh grid")
s.rise("#s8-b", w(8, "jaminan")); typing(w(8, "jaminan"), 0.4)
for k, (kw, oc) in enumerate(kws):
    s.pop(f"#s8-k{k}", w(8, kw, oc), 0.35); s.rise(f"#s8-r{k}", w(8, kw, oc) + 0.05); sfx(w(8, kw, oc), "ui-action-complete.mp3", 0.26)
s.tw("#s8-st", {"opacity": 0, "scale": 2, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, w(8, "perkuat"), 0.3, "power4.in")
key(w(8, "perkuat"), 0.5)
s.write(); S.append(s)

# ================================================================ S9 target entities
s = Scene("s9", B[8], B[9])
h9b = round(w(9, "saya") - 0.15, 2)
ents = (GROUND_SVG + office("s9-e0", 220, 1500, 0.95, YELLOW, "PT") + office("s9-e1", 540, 1500, 0.95, PAPER, "LEMBAGA")
        + f'<g transform="translate(860,1500)"><g id="s9-e2"><rect x="-120" y="-300" width="240" height="300" rx="10" fill="{ORANGE}" stroke="{INK}" stroke-width="6"/>'
        f'<g transform="translate(0,-150) scale(0.6)">{clapper("s9-cl", 0, 0)}</g></g></g>')
s.shot("ents", B[8], h9b, f"""{svg(ents)}
{tx("s9-a", "Bidik <b>entitas</b>.", 200, 96)}
<div id="s9-g1" class="lab" style="position:absolute;left:130px;top:480px;font-size:54px">risiko <b>lebih kecil</b></div>
<div id="s9-g2" class="lab" style="position:absolute;left:440px;top:720px;font-size:54px">cuan <b>lebih besar</b></div>
<div id="s9-l0" class="tag" style="left:90px;top:1540px;width:260px;font-size:32px">Perusahaan</div>
<div id="s9-l1" class="tag" style="left:410px;top:1540px;width:260px;font-size:32px">Lembaga</div>
<div id="s9-l2" class="tag" style="left:730px;top:1540px;width:260px;font-size:32px">Production house</div>""", "sh grid")
s.rise("#s9-g1", w(9, "kecil")); key(w(9, "kecil"))
s.rise("#s9-g2", w(9, "besar")); key(w(9, "besar")); sfx(w(9, "cuannya"), "cha-ching-cut.mp3", 0.22)
s.rise("#s9-a", w(9, "bidik")); typing(w(9, "bidik"))
for k, kw in enumerate(("perusahaan", "lembaga", "production")):
    s.pop(f"#s9-e{k}", w(9, kw), 0.4, 2); s.rise(f"#s9-l{k}", w(9, kw) + 0.05); key(w(9, kw))

gear = (GROUND_SVG + "".join(camera(f"s9-c{k}", 200 + k * 230, 1380 - (k % 2) * 30, 0.55) for k in range(4))
        + lamp("s9-lp0", 160, 1500, 0.75) + lamp("s9-lp1", 920, 1500, 0.75)
        + "".join(f'<g transform="translate({250 + k * 145},1080)"><g id="s9-dd{k}"><rect x="-55" y="-55" width="110" height="110" rx="18" fill="{GREEN}" stroke="{INK}" stroke-width="5"/>'
                  f'<text x="0" y="22" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="54" fill="#fff">{k + 1}</text></g></g>' for k in range(5)))
s.shot("story", h9b, B[9], f"""{svg(gear)}
<div id="s9-q" class="card" style="left:90px;top:200px;width:900px;height:330px;background:{PAPER}">
<div id="s9-q1" style="position:absolute;left:44px;top:34px;font:700 36px/1.3 'Open Sans';color:{INK}"><div>Cerita owner sewa kamera,</div><div style="display:flex;gap:10px"><span>bertahan</span><span id="s9-yr" style="color:{RUST}">belasan tahun:</span></div></div>
<div id="s9-q2" style="position:absolute;left:44px;top:160px;width:820px;font:900 58px/1.1 Rubik;color:{INK}"><div>untungnya banyak dari</div><div style="display:flex"><span id="s9-ph" style="color:{RUST}">production house</span></div></div></div>
<div id="s9-b1" class="tag" style="left:150px;top:620px;font-size:38px">barangnya banyak</div>
<div id="s9-b2" class="tag" style="left:560px;top:620px;font-size:38px;background:{RUST}">berhari-hari</div>""", "sh grid")
s.tw("#s9-q", {"opacity": 0, "y": 50}, {"opacity": 1, "y": 0}, w(9, "saya"), 0.4); typing(w(9, "saya"))
s.tw("#s9-q2", {"opacity": 0}, {"opacity": 1}, w(9, "untungnya"), 0.3)
s.tw("#s9-yr", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0}, w(9, "belasan"), 0.3); key(w(9, "belasan"))
s.tw("#s9-ph", {"scale": 1, "transformOrigin": "0% 60%"}, {"scale": 1.08}, w(9, "production", 2), 0.3, later=True); key(w(9, "production", 2))
key(w(9, "untungnya"))
for k in range(4):
    s.pop(f"#s9-c{k}", w(9, "banyak", 2) + k * 0.1, 0.35, 2)
s.pop("#s9-lp0", w(9, "banyak", 2) + 0.4, 0.35); s.pop("#s9-lp1", w(9, "banyak", 2) + 0.5, 0.35)
s.rise("#s9-b1", w(9, "banyak", 2)); sfx(w(9, "banyak", 2), "pop.mp3", 0.3)
s.rise("#s9-b2", w(9, "berhari-hari")); key(w(9, "berhari-hari"))
for k in range(5):
    s.pop(f"#s9-dd{k}", w(9, "berhari-hari") + k * 0.12, 0.3, 2)
s.write(); S.append(s)

# ================================================================ S10 start small + closing
s = Scene("s10", B[9], B[10])
h10b, h10c = round(w(10, "jadi") - 0.15, 2), round(w(10, "menurut") - 0.15, 2)
grow = GROUND_SVG + "".join(camera(f"s10-c{k}", 250 + k * 290, 1100, 0.8) for k in range(3))
s.shot("grow", B[9], h10b, f"""{svg(grow)}
{tx("s10-a", "Mulai dari <b>satu barang</b>.", 200, 80)}
<div id="s10-n0" class="tag" style="left:150px;top:1240px;width:200px;font-size:34px">unit 1</div>
<div id="s10-n1" class="tag" style="left:440px;top:1240px;width:200px;font-size:34px">unit 2</div>
<div id="s10-n2" class="tag" style="left:730px;top:1240px;width:200px;font-size:34px">unit 3</div>
<div id="s10-e" class="lab" style="position:absolute;left:180px;top:1560px;font-size:50px">berhenti? <b>barangnya dijual</b></div>""", "sh grid")
s.rise("#s10-a", w(10, "bisnis")); typing(w(10, "bisnis"))
s.pop("#s10-c0", w(10, "satu"), 0.4, 2); s.rise("#s10-n0", w(10, "satu")); key(w(10, "satu"))
s.pop("#s10-c1", w(10, "kedua"), 0.4, 2); s.rise("#s10-n1", w(10, "kedua")); key(w(10, "kedua"))
s.pop("#s10-c2", w(10, "ketiga"), 0.4, 2); s.rise("#s10-n2", w(10, "ketiga")); key(w(10, "ketiga"))
s.rise("#s10-e", w(10, "berhenti")); key(w(10, "berhenti")); sfx(w(10, "dijual"), "cha-ching-cut.mp3", 0.22)

s.shot("recap", h10b, h10c, f"""{svg(camera("s10-rc", 540, 1250, 1.3))}
{tx("s10-r1", "Modal bisnis sewa:", 330, 72)}
{tx("s10-r2", "<s>harga barang</s>", 480, 84, "#6f6455")}
{tx("s10-r3", "<b>penyusutannya</b>.", 600, 104)}""", "sh grid")
s.rise("#s10-r1", w(10, "modal")); typing(w(10, "modal"))
s.rise("#s10-r2", w(10, "bukan")); key(w(10, "bukan"))
s.pop("#s10-r3", w(10, "penyusutannya"), 0.45, 2); key(w(10, "penyusutannya"), 0.45)
s.pop("#s10-rc", w(10, "jadi"), 0.4)

s.css = f"""#s10-photo {{ position: absolute; left: 380px; top: 640px; width: 320px; height: 320px; border-radius: 36px; overflow: hidden; border: 8px solid {INK}; box-shadow: 16px 16px 0 {RUST}; }}
#s10-photo img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
#s10-cta {{ position: absolute; left: 140px; top: 1220px; width: 800px; padding: 26px 0 30px; border-radius: 26px; background: {YELLOW}; color: {INK}; border: 6px solid {INK}; text-align: center; font: 800 44px/1.2 "Open Sans"; }}"""
s.shot("end", h10c, B[10], f"""{tx("s10-q", "Barang apa yang paling<br /><b>cocok disewain?</b>", 260, 76)}
<div id="s10-photo"><img src="assets/images/vatih-foto.jpg" alt="Ibrahim Vatih" /></div>
{tx("s10-n", "Ibrahim Vatih", 1000, 54)}
<div id="s10-h" class="tx" style="top:1075px;font:700 42px 'Open Sans';color:{RUST}">@vatih</div>
<div id="s10-cta">Tulis di komentar</div>
<div id="s10-s" class="tx" style="top:1420px;font:700 44px 'Open Sans'">Semoga bermanfaat.</div>""", "sh grid")
s.rise("#s10-q", w(10, "menurut")); typing(w(10, "menurut"))
s.tw("#s10-photo", {"opacity": 0, "rotation": -8, "scale": 0.6}, {"opacity": 1, "rotation": 0, "scale": 1}, w(10, "menurut") + 0.3, 0.5, "back.out(2)")
s.rise("#s10-n", w(10, "barang", 3) + 0.1); s.rise("#s10-h", w(10, "barang", 3) + 0.2)
s.rise("#s10-cta", w(10, "tulis")); sfx(w(10, "tulis"), "notification.mp3", 0.3)
s.rise("#s10-s", w(10, "semoga")); typing(w(10, "semoga"), 0.5)
s.write(); S.append(s)

write_root(S)

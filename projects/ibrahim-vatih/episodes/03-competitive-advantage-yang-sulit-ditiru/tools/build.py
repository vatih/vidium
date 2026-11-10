"""Episode 03 "Competitive Advantage yang Sulit Ditiru": every scene, keyed to the spoken words in tools/timing.json.

  python tools/assemble.py   (VO 1.2x + timing)
  python tools/build.py      (index.html + compositions/s1..s7.html)
"""
from art import (BLUE, CREAM, DEEP, GREEN, GROUND, INK, ORANGE, PAPER, RED, RUST, WATER, YELLOW, box, brick, dumbbell, eye,
                 gear, lock, numchip, person, price, shop, stamp)
from hf import ANIM, TOTAL, Scene, key, line, sfx, svg, tx, typing, w, write_root  # noqa: F401

END = TOTAL
GROUND_SVG = f'<rect x="-100" y="1500" width="1300" height="500" fill="{GROUND}"/><rect x="-100" y="1494" width="1300" height="12" fill="{INK}"/>'


def chip_title(sid, n, text, top=200):
    """Number chip + headline for the four points (HTML, element-only children)."""
    return (f'<div id="{sid}" style="position:absolute;left:90px;top:{top}px;display:flex;align-items:center;gap:22px">'
            f'<div id="{sid}-n" class="chip">{n}</div><div id="{sid}-t" class="lab" style="font-size:58px">{text}</div></div>')


# ---------------------------------------------------------------- scene boundaries (just before each VO chunk)
def before(n, pad=0.2):
    return round(line(n)["start"] - pad, 2)


B = [0.0, before(2, 0.15), before(3, 0.25), before(4), before(8), before(9), before(10, 0.25), END]
S = []

# ================================================================ S1 hook (chunk 1)
s = Scene("s1", B[0], B[1])
h1b = round(w(1, "pelangganmu") - 0.15, 2)
a1 = (GROUND_SVG + box("s1-orig", 300, 1300, 1.25, ORANGE, "PRODUK") + box("s1-dup", 780, 1300, 1.25, ORANGE, "PRODUK")
      + price("s1-p1", 300, 1000, "50rb") + price("s1-p2", 780, 1000, "35rb", YELLOW, RED) + stamp("s1-same", 540, 760, "PERSIS!", RED, 360))
s.shot("copy", B[0], h1b, f"""{svg(a1)}
{tx("s1-t1", "Kalo besok ada yang<br /><b>niru produkmu</b>...", 230, 84)}""", "sh grid")
s.tw("#s1-orig", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, 0.0, 0.01)
s.tw("#s1-dup", {"opacity": 0, "x": 300}, {"opacity": 1, "x": 0}, w(1, "niru"), 0.5, "back.out(1.4)")
s.tw("#s1-same", {"opacity": 0, "scale": 2, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, w(1, "persis"), 0.3, "power4.in")
s.pop("#s1-p1", w(1, "harganya"), 0.4); s.pop("#s1-p2", w(1, "murah"), 0.4)
typing(0.05); key(w(1, "niru")); key(w(1, "persis"), 0.45); key(w(1, "harganya")); key(w(1, "murah"))

b1 = (GROUND_SVG + box("s1-o2", 210, 1340, 0.9, ORANGE, "PRODUK") + box("s1-c2", 870, 1340, 0.9, ORANGE, "PRODUK")
      + price("s1-q1", 210, 1080, "50rb") + price("s1-q2", 870, 1080, "35rb", YELLOW, RED)
      + person("s1-cu", 540, 1500, YELLOW, 1.1)
      + f'<text id="s1-qm" x="540" y="1060" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="150" fill="{RUST}" stroke="{INK}" stroke-width="5">?</text>'
      + stamp("s1-belum", 540, 820, "BELUM PUNYA", RED, 520, -6, 66))
s.shot("choice", h1b, B[1], f"""{svg(b1)}
{tx("s1-u1", "Pelangganmu tetap di kamu...<br /><b>atau pindah?</b>", 230, 76)}
{tx("s1-u2", "competitive advantage", 520, 72, INK, "font-style:italic")}""", "sh grid")
s.rise("#s1-u1", w(1, "pelangganmu"))
s.tw("#s1-cu", {"scaleX": 1, "transformOrigin": "50% 50%"}, {"scaleX": -1}, w(1, "atau"), 0.2, "power2.inOut")
s.tw("#s1-cu", {"scaleX": -1}, {"scaleX": 1}, w(1, "atau") + 0.5, 0.2, "power2.inOut", later=True)
s.pop("#s1-qm", w(1, "pindah?"), 0.4)
s.tw("#s1-cu", {"x": 0}, {"x": 170}, w(1, "jawabannya"), 0.8, "power2.inOut")
s.out("#s1-qm", w(1, "jawabannya"))
s.rise("#s1-u2", w(1, "competitive"))
s.tw("#s1-belum", {"opacity": 0, "scale": 2, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, w(1, "beneran"), 0.3, "power4.in")
typing(w(1, "pelangganmu")); sfx(w(1, "pindah?"), "pop.mp3", 0.3); sfx(w(1, "jawabannya"), "whoosh.mp3", 0.25)
typing(w(1, "competitive"), 0.5); sfx(w(1, "beneran"), "error.mp3", 0.25)
s.write(); S.append(s)

# ================================================================ S2 what you can see gets copied (chunk 2)
s = Scene("s2", B[1], B[2])
h2b = round(w(2, "capek?") - 0.15, 2)
rows = [("produk", 420, w(2, "kamu", 1), w(2, "udah")), ("promo", 820, w(2, "kamu", 2), w(2, "kompetitor")), ("kemasan", 1220, w(2, "kamu", 3), w(2, "besoknya"))]
cards = ""
for name, top, t_in, t_copy in rows:
    cards += (f'<div id="s2-{name}" class="card" style="left:90px;top:{top}px;width:400px;height:300px;display:flex;align-items:center;justify-content:center;font:900 60px Rubik;color:{INK}">{name.capitalize()}</div>'
              f'<div id="s2-{name}c" class="card" style="left:590px;top:{top}px;width:400px;height:300px;display:flex;align-items:center;justify-content:center;font:900 60px Rubik;color:{INK};background:#f6e3c2">{name.capitalize()}</div>'
              f'<div id="s2-{name}s" data-layout-allow-overlap style="position:absolute;left:800px;top:{top - 20}px;padding:6px 18px;border:8px solid {RED};border-radius:14px;background:{PAPER};color:{RED};font:900 40px Rubik;transform:rotate(-10deg)">COPY</div>')
s.shot("cards", B[1], h2b, f"""{tx("s2-h", "Kamu bikin, <b>mereka niru</b>.", 220, 80)}
{cards}""", "sh grid")
s.rise("#s2-h", w(2, "coba"))
typing(w(2, "coba"))
for name, top, t_in, t_copy in rows:
    s.tw(f"#s2-{name}", {"opacity": 0, "x": -60}, {"opacity": 1, "x": 0}, t_in, 0.35)
    s.tw(f"#s2-{name}c", {"opacity": 0, "x": 60}, {"opacity": 1, "x": 0}, t_copy, 0.35)
    s.tw(f"#s2-{name}s", {"opacity": 0, "scale": 2}, {"opacity": 1, "scale": 1}, t_copy + 0.25, 0.25, "power4.in")
    key(t_in); key(t_copy); sfx(t_copy + 0.25, "pop.mp3", 0.25)

b2 = GROUND_SVG + eye("s2-eye", 540, 720, 1.3) + person("s2-tired", 830, 1500, YELLOW, 1.0, mood="sad")
s.shot("seen", h2b, B[2], f"""{svg(b2)}
{tx("s2-c1", "Capek? <b>Pasti.</b>", 220, 100)}
{tx("s2-c2", "Yang kelihatan,", 930, 76)}
{tx("s2-c3", "<b>gampang ditiru.</b>", 1025, 100)}""", "sh grid")
s.rise("#s2-c1", w(2, "capek?")); typing(w(2, "capek?"), 0.5)
s.tw("#s2-tired", {"rotation": 0, "transformOrigin": "50% 100%"}, {"rotation": 8}, w(2, "pasti"), 0.5)
s.pop("#s2-eye", w(2, "kelihatan", 1) - 0.2, 0.5, 2); sfx(w(2, "kelihatan", 1) - 0.2, "pop.mp3", 0.3)
s.rise("#s2-c2", w(2, "dan")); typing(w(2, "dan"), 0.5)
s.tw("#s2-c3", {"opacity": 0, "scale": 1.5, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, w(2, "gampang"), 0.35, "power4.out")
sfx(w(2, "gampang"), "glitch-1-cut.mp3", 0.3)
s.write(); S.append(s)

# ================================================================ S3 the iceberg (chunk 3)
s = Scene("s3", B[2], B[3])
ice = (f'<rect x="-100" y="960" width="1300" height="1000" fill="{WATER}"/>'
       f'<path d="M-100 960 Q 130 940 270 960 T 640 960 T 1010 960 T 1300 960" fill="none" stroke="{INK}" stroke-width="6"/>'
       f'<g id="s3-tip"><path d="M380 960 L470 760 L540 700 L620 770 L700 960Z" fill="#ffffff" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>'
       f'<g id="s3-deep"><path d="M380 960 L700 960 L900 1250 L820 1620 L540 1760 L250 1620 L180 1280Z" fill="{DEEP}" stroke="{INK}" stroke-width="6" stroke-linejoin="round" opacity=".9"/></g>'
       + lock("s3-lock", 540, 1360, 1.1))
tips = "".join(f'<div id="s3-l{i}" class="tag" style="left:{x}px;top:{y}px">{t}</div>' for i, (t, x, y) in enumerate([("Produk", 140, 760), ("Harga", 720, 700), ("Promo", 760, 850)]))
s.shot("ice", B[2], B[3], f"""{svg(ice)}
{tips}
{tx("s3-a", "Keunggulan yang awet:", 200, 70)}
{tx("s3-b", "yang <b>ngga kelihatan</b>.", 290, 92)}
<div id="s3-c" class="tag" style="left:260px;top:1640px;width:560px;font-size:40px">cara kamu menjalankannya</div>""", "sh")
s.rise("#s3-a", w(3, "keunggulan")); typing(w(3, "keunggulan"))
for i in range(3):
    s.pop(f"#s3-l{i}", w(3, "keunggulan") + 0.3 + i * 0.2 * ANIM, 0.35); key(w(3, "keunggulan") + 0.3 + i * 0.2 * ANIM, 0.3)
s.tw("#s3-deep", {"opacity": 0, "y": 80}, {"opacity": 1, "y": 0}, w(3, "ngga", 1), 0.7)
s.rise("#s3-b", w(3, "ngga", 1)); typing(w(3, "ngga", 1)); sfx(w(3, "ngga", 1), "whoosh.mp3", 0.25)
s.pop("#s3-lock", w(3, "tapi"), 0.5, 2.5); sfx(w(3, "tapi"), "click.mp3", 0.4)
s.rise("#s3-c", w(3, "cara")); key(w(3, "cara"))
s.write(); S.append(s)

# ================================================================ S4 the four things (chunks 4-7)
s = Scene("s4", B[3], B[4])
p1, p2, p3, p4 = before(5, 0.15), before(6, 0.15), before(7, 0.15), B[4]
p1a = round(w(4, "satu") - 0.15, 2)
# 4.0 four empty slots under the water
slots = "".join(numchip(f"s4-n{i}", 220 + i * 213, 1200, i + 1, 1.0) for i in range(4))
s.shot("four", B[3], p1a, f"""{svg(f'<rect x="-100" y="700" width="1300" height="1300" fill="{DEEP}"/>' + slots)}
{tx("s4-f", "Empat hal yang<br /><b>susah ditiru</b>", 300, 96)}""", "sh grid")
s.rise("#s4-f", w(4, "paling")); typing(w(4, "paling"))
for i in range(4):
    s.pop(f"#s4-n{i}", w(4, "empat") + i * 0.15 * ANIM, 0.35); key(w(4, "empat") + i * 0.15 * ANIM, 0.32)

# 4.1 skill-set
bars = (dumbbell("s4-d0", 270, 980, 0.55, ORANGE) + dumbbell("s4-d1", 540, 980, 0.55, YELLOW) + dumbbell("s4-d2", 810, 980, 0.55, RUST)
        + f'<g id="s4-val"><path d="M200 1690 L400 1590 L560 1620 L760 1450 L900 1370" fill="none" stroke="{GREEN}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<path d="M870 1340 L930 1360 L900 1420" fill="none" stroke="{GREEN}" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/></g>')
labels = "".join(f'<div id="s4-k{i}" class="tag" style="left:{150 + i * 270}px;top:1070px;width:240px;font-size:32px">{t}</div>' for i, t in enumerate(["Soft skill", "Technical skill", "Conceptual skill"]))
s.shot("skill", p1a, p1, f"""{svg(bars)}
{chip_title("s4-t1", 1, "Skill-set yang robust")}
{labels}
{tx("s4-o", "Sama kayak otot: <b>bisa dilatih</b>.", 600, 64)}
<div id="s4-beda" class="tag" style="left:330px;top:1240px;width:420px;font-size:38px">beda dari orang lain</div>
<div id="s4-v" class="lab" style="position:absolute;left:150px;top:1330px;font-size:48px">value <b>naik</b></div>""", "sh grid")
s.no_idle.update({"#s4-d0", "#s4-d1", "#s4-d2"})  # they lift on "otot"
s.pop("#s4-t1-n", w(4, "satu"), 0.4); s.rise("#s4-t1-t", w(4, "skill", 1)); key(w(4, "satu")); typing(w(4, "skill", 1))
for i, k in enumerate(("soft", "technical", "conceptual")):
    s.pop(f"#s4-d{i}", w(4, k), 0.4); s.rise(f"#s4-k{i}", w(4, k) + 0.1); key(w(4, k))
s.rise("#s4-beda", w(4, "beda")); key(w(4, "beda"))
s.out("#s4-beda", w(4, "makin", 1) - 0.3)
s.rise("#s4-o", w(4, "sama")); typing(w(4, "sama"))
s.js.append(f'tl.to(["#s4-d0", "#s4-d1", "#s4-d2"], {{ y: -40, duration: 0.25, ease: "power2.inOut", yoyo: true, repeat: 5, stagger: 0.08 }}, {s.L(w(4, "otot"))});')
s.tw("#s4-val", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 100%"}, {"opacity": 1, "scaleX": 1}, w(4, "makin", 1), 0.8, "power2.out")
s.rise("#s4-v", w(4, "value")); key(w(4, "value")); sfx(w(4, "makin", 1), "sparkle.mp3", 0.25)

# 4.2 system: the shop wall opens on its kitchen
kitchen = (GROUND_SVG + f'<rect x="240" y="930" width="600" height="570" fill="#3a2e24"/>'
           + gear("s4-g0", 420, 1130, 90, YELLOW) + gear("s4-g1", 620, 1260, 70, ORANGE) + gear("s4-g2", 450, 1380, 55, PAPER)
           + f'<g id="s4-wall"><rect x="240" y="930" width="600" height="570" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
             f'<text x="540" y="1240" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="64" fill="{RUST}">HASIL</text></g>'
           + f'<rect x="210" y="780" width="660" height="150" rx="14" fill="{INK}"/>'
             f'<text x="540" y="882" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="72" fill="{YELLOW}">BISNISMU</text>')
s.shot("system", p1, p2, f"""{svg(kitchen)}
{chip_title("s4-t2", 2, "Sistem")}
<div id="s4-k" class="lab" style="position:absolute;left:300px;top:640px;font-size:44px">Kompetitor cuma lihat <b>hasil</b></div>
<div id="s4-s1" class="tag" style="left:110px;top:520px">cara tim bekerja</div>
<div id="s4-s2" class="tag" style="left:560px;top:620px">kelola sumber daya</div>
{tx("s4-s3", "Proses = <b>susah ditiru</b>", 1580, 72)}""", "sh grid")
s.pop("#s4-t2-n", w(5, "dua"), 0.4); s.rise("#s4-t2-t", w(5, "sistem")); key(w(5, "dua")); typing(w(5, "sistem"), 0.4)
s.tw("#s4-wall", {"x": 0, "opacity": 1}, {"x": 900, "opacity": 0}, w(5, "dapurnya"), 0.7, "power3.inOut"); sfx(w(5, "dapurnya"), "whoosh.mp3", 0.3)
for i, (r, d) in enumerate(((360, 1), (-360, 1), (360, 1))):
    s.tw(f"#s4-g{i}", {"rotation": 0, "transformOrigin": "50% 50%"}, {"rotation": r}, w(5, "dapurnya"), (p2 - w(5, "dapurnya")) / ANIM, "none")
s.rise("#s4-k", w(5, "kompetitor")); key(w(5, "kompetitor"))
s.out("#s4-k", w(5, "gimana", 1) - 0.25)
s.rise("#s4-s1", w(5, "gimana", 1)); key(w(5, "gimana", 1))
s.rise("#s4-s2", w(5, "mengelola")); key(w(5, "mengelola"))
s.rise("#s4-s3", w(5, "dan")); typing(w(5, "dan"))

# 4.3 super team
team = GROUND_SVG + "".join(person(f"s4-m{i}", 150 + i * 195, 1500, [ORANGE, YELLOW, PAPER, RUST, YELLOW][i], 0.95) for i in range(5))
team += "".join(f'<path id="s4-wind{i}" d="M-200 {900 + i * 90} H200" stroke="{BLUE}" stroke-width="10" stroke-linecap="round" opacity=".6"/>' for i in range(3))
badges = "".join(f'<div id="s4-b{i}" style="position:absolute;left:{68 + i * 195}px;top:1050px;width:170px;display:flex;flex-direction:column;gap:10px">'
                 f'<div style="background:{GREEN};color:#fff;border:4px solid {INK};border-radius:10px;font:800 30px Rubik;text-align:center;padding:10px 0">soft skill</div>'
                 f'<div style="background:{BLUE};color:#fff;border:4px solid {INK};border-radius:10px;font:800 30px Rubik;text-align:center;padding:10px 0">tech skill</div></div>' for i in range(5))
s.shot("team", p2, p3, f"""{svg(team)}
{chip_title("s4-t3", 3, "Super team")}
<div id="s4-q" class="tag" style="left:110px;top:520px">berkualitas &amp; tahan banting</div>
{badges}
{tx("s4-r", "Skill-mu, harus ada di <b>setiap orang</b>.", 640, 60)}""", "sh grid")
s.no_idle.update({f"#s4-m{i}" for i in range(5)})  # they sway in the wind
s.pop("#s4-t3-n", w(6, "tiga"), 0.4); s.rise("#s4-t3-t", w(6, "super")); key(w(6, "tiga")); typing(w(6, "super"), 0.4)
for i in range(5):
    s.pop(f"#s4-m{i}", w(6, "tim") + i * 0.12 * ANIM, 0.35)
sfx(w(6, "tim"), "pop.mp3", 0.28)
s.rise("#s4-q", w(6, "berkualitas")); key(w(6, "berkualitas"))
for i in range(3):
    s.tw(f"#s4-wind{i}", {"x": 0, "opacity": 0}, {"x": 1400, "opacity": 0.7}, w(6, "tahan") + i * 0.12, 0.9, "power1.in")
s.js.append(f'tl.to([{", ".join(chr(34) + f"#s4-m{i}" + chr(34) for i in range(5))}], {{ rotation: 6, transformOrigin: "50% 100%", duration: 0.3, ease: "sine.inOut", yoyo: true, repeat: 1 }}, {s.L(w(6, "tahan"))});')
sfx(w(6, "tahan"), "whoosh.mp3", 0.25)
s.tw("#s4-b2", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, w(6, "soft"), 0.35); key(w(6, "soft"))
for i in (0, 1, 3, 4):
    s.tw(f"#s4-b{i}", {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, w(6, "setiap") + abs(i - 2) * 0.1, 0.35); key(w(6, "setiap") + abs(i - 2) * 0.1, 0.3)
s.rise("#s4-r", w(6, "nah")); typing(w(6, "nah"))

# 4.4 technology
dash = (f'<rect x="140" y="760" width="800" height="520" rx="28" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>'
        f'<rect x="100" y="1280" width="880" height="44" rx="16" fill="{INK}"/>'
        f'<g id="s4-mon"><path d="M200 1150 L330 1060 L440 1110 L560 960 L680 1010 L860 860" fill="none" stroke="{BLUE}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></g>'
        f'<g transform="translate(300,1500)"><g id="s4-tgt"><circle r="90" fill="{PAPER}" stroke="{INK}" stroke-width="6"/><circle r="55" fill="{ORANGE}" stroke="{INK}" stroke-width="6"/><circle r="20" fill="{INK}"/>'
        f'<path d="M-200 -120 L-12 -10" stroke="{RUST}" stroke-width="14" stroke-linecap="round"/></g></g>'
        f'<g transform="translate(760,1600)"><g id="s4-cost"><rect x="-120" y="-200" width="60" height="200" fill="{RED}" stroke="{INK}" stroke-width="5"/>'
        f'<rect x="-30" y="-140" width="60" height="140" fill="{ORANGE}" stroke="{INK}" stroke-width="5"/><rect x="60" y="-70" width="60" height="70" fill="{GREEN}" stroke="{INK}" stroke-width="5"/></g></g>')
tlabels = "".join(f'<div id="s4-x{i}" class="tag" style="left:{x}px;top:{y}px">{t}</div>' for i, (t, x, y) in enumerate([("Monitoring", 600, 790), ("Penetrasi market", 160, 1620), ("Menekan cost", 620, 1640)]))
s.shot("tech", p3, p4, f"""{svg(dash)}
{chip_title("s4-t4", 4, "Maksimalkan teknologi")}
{tlabels}
<div id="s4-ahead" class="lab" style="position:absolute;left:250px;top:520px;font-size:50px">Selangkah <b>di depan</b></div>""", "sh grid")
s.pop("#s4-t4-n", w(7, "empat"), 0.4); s.rise("#s4-t4-t", w(7, "maksimalkan")); key(w(7, "empat")); typing(w(7, "maksimalkan"), 0.5)
s.tw("#s4-mon", {"opacity": 0, "scaleX": 0, "transformOrigin": "0% 50%"}, {"opacity": 1, "scaleX": 1}, w(7, "monitoring"), 0.7, "power2.out")
s.rise("#s4-x0", w(7, "monitoring")); key(w(7, "monitoring"))
s.pop("#s4-tgt", w(7, "penetrasi"), 0.45); s.rise("#s4-x1", w(7, "penetrasi")); key(w(7, "penetrasi"))
s.tw("#s4-cost", {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, w(7, "menekan"), 0.4); s.rise("#s4-x2", w(7, "menekan")); key(w(7, "menekan"))
s.tw("#s4-ahead", {"opacity": 0, "x": -80}, {"opacity": 1, "x": 0}, w(7, "selangkah"), 0.4); key(w(7, "selangkah"), 0.45)
s.write(); S.append(s)

# ================================================================ S5 the pattern (chunk 8)
s = Scene("s5", B[4], B[5])
q1, q2, q3 = round(w(8, "justru") - 0.15, 2), round(w(8, "makanya") - 0.15, 2), round(w(8, "mbok") - 0.15, 2)
icons = "".join(numchip(f"s5-i{i}", 220 + i * 213, 900, i + 1, 1.0, "#b9a98a") for i in range(4))
names = "".join(f'<div id="s5-w{i}" class="tag" style="left:{125 + i * 213}px;top:990px;width:190px;font-size:28px">{t}</div>'
                for i, t in enumerate(["Skill dilatih", "Sistem dibangun", "Tim dibentuk", "Teknologi dipelajari"]))
cal = (f'<g transform="translate(540,1330)"><rect x="-150" y="-140" width="300" height="300" rx="24" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>'
       f'<rect x="-150" y="-140" width="300" height="80" rx="24" fill="{RUST}" stroke="{INK}" stroke-width="8"/>'
       + "".join(f'<text id="s5-day{k}" x="0" y="100" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="150" fill="{INK}">{d}</text>' for k, d in enumerate([1, 7, 30, 365]))
       + '</g>')
s.shot("grow", B[4], q1, f"""{svg(icons + cal)}
{names}
{tx("s5-a", "Ngga bisa <b>dibeli instan</b>.", 260, 84)}
{tx("s5-b", "Butuh waktu &amp; konsistensi", 1560, 64)}""", "sh grid")
s.rise("#s5-a", w(8, "semua")); typing(w(8, "semua"))
for i, k in enumerate(("skill", "sistem", "tim", "teknologi")):
    s.tw(f"#s5-i{i} rect", {"fill": "#b9a98a"}, {"fill": RUST}, w(8, k), 0.25)
    s.pop(f"#s5-i{i}", w(8, k), 0.35, 2); s.rise(f"#s5-w{i}", w(8, k) + 0.1); key(w(8, k))
for k in range(4):
    t0 = w(8, "semuanya") + k * 0.45
    s.tw(f"#s5-day{k}", {"opacity": 0}, {"opacity": 1}, t0, 0.05, "none")
    if k < 3:
        s.tw(f"#s5-day{k}", {"opacity": 1}, {"opacity": 0}, t0 + 0.45, 0.05, "none", later=True)
    key(t0, 0.25)
s.rise("#s5-b", w(8, "butuh")); typing(w(8, "butuh"), 0.5)

road = (GROUND_SVG + f'<path d="M200 1500 C 200 1200, 880 1200, 880 900" fill="none" stroke="#b9a98a" stroke-width="80" stroke-linecap="round"/>'
        f'<path d="M200 1500 L880 900" fill="none" stroke="#d8c08e" stroke-width="40" stroke-dasharray="40 30"/>'
        f'<g id="s5-x"><path d="M470 1130 L610 1270 M610 1130 L470 1270" stroke="{RED}" stroke-width="30" stroke-linecap="round"/></g>'
        f'<g transform="translate(880,880)"><path d="M0 0 L-30 -110 H30Z" fill="{RUST}" stroke="{INK}" stroke-width="6"/><circle cy="-130" r="34" fill="{RUST}" stroke="{INK}" stroke-width="6"/></g>')
s.shot("noshort", q1, q2, f"""{svg(road)}
{tx("s5-c", "Ngga ada <b>jalan pintas</b>.", 260, 90)}""", "sh grid")
s.rise("#s5-c", w(8, "ngga", 2)); typing(w(8, "ngga", 2), 0.5)
s.pop("#s5-x", w(8, "pintasnya"), 0.4, 3); sfx(w(8, "pintasnya"), "error.mp3", 0.25)

war = (GROUND_SVG + f'<g transform="translate(20,700) scale(0.5)">{shop("s5a", closing=False)}</g><g transform="translate(520,700) scale(0.5)">{shop("s5b", closing=False)}</g>'
       + price("s5-pa", 290, 1050, "50rb") + price("s5-pb", 790, 1050, "50rb")
       + "".join(f'<g transform="translate(540,{1700 - k * 34})"><g id="s5-coin{k}"><ellipse rx="90" ry="22" fill="{YELLOW}" stroke="{INK}" stroke-width="5"/></g></g>' for k in range(5)))
s.shot("war", q2, q3, f"""{svg(war)}
{tx("s5-d", "Perang harga =<br /><b>margin habis</b>", 250, 84)}
<div id="s5-n1" class="tag" style="left:200px;top:1008px;font-size:44px;background:{RED}">20rb</div>
<div id="s5-n2" class="tag" style="left:700px;top:1008px;font-size:44px;background:{RED}">19rb</div>""", "sh grid")
s.rise("#s5-d", w(8, "perang")); typing(w(8, "perang"), 0.5)
s.out("#s5-pa", w(8, "harga") - 0.05, 0.1); s.out("#s5-pb", w(8, "harga") + 0.2, 0.1)
s.pop("#s5-n1", w(8, "harga"), 0.3); s.pop("#s5-n2", w(8, "harga") + 0.25, 0.3); key(w(8, "harga")); key(w(8, "harga") + 0.25)
for k in range(5):
    s.tw(f"#s5-coin{k}", {"opacity": 1, "y": 0}, {"opacity": 0, "y": 60}, w(8, "margin") + (4 - k) * 0.08, 0.25, "power2.in")
sfx(w(8, "margin"), "error.mp3", 0.28)

wall = GROUND_SVG + person("s5-bu", 220, 1500, YELLOW, 1.0)
for r in range(4):
    for c in range(3):
        wall += brick(f"s5-br{r * 3 + c}", 470 + c * 145 + (72 if r % 2 else 0), 1460 - r * 70, [RUST, ORANGE, RUST][c])
s.shot("bricks", q3, B[5], f"""{svg(wall)}
{tx("s5-e", "Mulai bangun yang <b>ngga kelihatan</b>.", 250, 76)}
{tx("s5-f", "Pelan-pelan, tapi tiap hari.", 1580, 60)}""", "sh grid")
s.rise("#s5-e", w(8, "mbok")); typing(w(8, "mbok"))
span = B[5] - w(8, "mulai") - 0.3
for k in range(12):
    t0 = w(8, "mulai") + k * span / 12
    s.drop(f"#s5-br{k}", t0)
    if k % 3 == 0:
        key(t0, 0.25)
s.rise("#s5-f", w(8, "pelan-pelan")); typing(w(8, "pelan-pelan"), 0.5)
s.write(); S.append(s)

# ================================================================ S6 screenshot card (chunk 9)
s = Scene("s6", B[5], B[6])
s.css = f""".q {{ position: absolute; left: 150px; width: 780px; padding: 24px 34px; border-radius: 24px; background: {PAPER}; border: 6px solid {INK}; font: 800 50px/1.1 "Rubik"; color: {INK}; box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
#s6-shot {{ position: absolute; left: 270px; top: 1500px; width: 540px; padding: 20px 0 24px; border-radius: 999px; background: {YELLOW}; border: 6px solid {INK}; text-align: center; font: 900 50px "Rubik"; color: {INK}; }}"""
cam = (f'<svg viewBox="0 0 64 48" style="width:56px;height:42px;vertical-align:-6px;margin-right:12px"><rect x="3" y="10" width="58" height="35" rx="8" fill="{INK}"/>'
       f'<rect x="20" y="3" width="24" height="12" rx="4" fill="{INK}"/><circle cx="32" cy="27" r="11" fill="{YELLOW}" stroke="{PAPER}" stroke-width="4"/></svg>')
qs = "".join(f'<div id="s6-q{i}" class="q" style="top:{640 + i * 170}px">{i + 1}. {t} &#x25A2;</div>' for i, t in enumerate(["Skill-set", "Sistem", "Super team", "Teknologi"]))
s.shot("card", B[5], B[6], f"""{tx("s6-a", "Cek bisnismu:<br /><b>mana yang udah kuat?</b>", 260, 80)}
{qs}
<div id="s6-shot">{cam}Screenshot ini</div>""", "sh grid")
s.rise("#s6-a", w(9, "coba")); typing(w(9, "coba"))
for i in range(4):
    s.tw(f"#s6-q{i}", {"opacity": 0, "x": -80}, {"opacity": 1, "x": 0}, w(9, "dari") + i * 0.3, 0.35); key(w(9, "dari") + i * 0.3)
t_shot = line(9)["end"] + 0.3
s.pop("#s6-shot", t_shot, 0.5, 2.5)
s.js.append(f'tl.to("#s6-shot", {{ scale: 1.06, duration: 0.2, ease: "sine.inOut", yoyo: true, repeat: 3 }}, {s.L(t_shot + 0.5)});')
sfx(t_shot, "click.mp3", 0.45); sfx(t_shot + 0.05, "ping.mp3", 0.2)
s.write(); S.append(s)

# ================================================================ S7 closing (chunk 10)
s = Scene("s7", B[6], B[7])
h7b = round(w(10, "jadi") - 0.15, 2)
s.css = f"""#s7-photo {{ position: absolute; left: 380px; top: 760px; width: 320px; height: 320px; border-radius: 36px; overflow: hidden; border: 8px solid {INK}; box-shadow: 16px 16px 0 {RUST}; }}
#s7-photo img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
#s7-cta {{ position: absolute; left: 140px; top: 1340px; width: 800px; padding: 26px 0 30px; border-radius: 26px; background: {YELLOW}; color: {INK}; border: 6px solid {INK}; text-align: center; font: 800 46px/1.2 "Open Sans"; }}"""
ice2 = (f'<rect x="-100" y="700" width="1300" height="1300" fill="{WATER}"/>'
        f'<path d="M380 700 L470 500 L540 440 L620 510 L700 700Z" fill="#ffffff" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
        f'<path d="M380 700 L700 700 L920 1050 L840 1500 L540 1680 L230 1500 L160 1070Z" fill="{DEEP}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
        + stamp("s7-cp", 300, 560, "DITIRU", RED, 260, -10, 46) + stamp("s7-hb", 800, 600, "DIBANTING", RED, 320, 8, 46))
icelab = "".join(f'<div id="s7-l{i}" class="tag" style="left:{x}px;top:{y}px;background:{YELLOW};color:{INK};font-size:40px">{t}</div>'
                 for i, (t, x, y) in enumerate([("Skill", 330, 950), ("Sistem", 560, 1060), ("Tim", 300, 1220), ("Teknologi", 500, 1360)]))
s.shot("all", B[6], h7b, f"""{svg(ice2)}
{icelab}
{tx("s7-a", "Ngga bisa dicontek <b style='color:#ffc83d'>dalam semalam</b>.", 1600, 66, PAPER, "-webkit-text-stroke:12px #2b2118;paint-order:stroke fill;")}""", "sh")
s.tw("#s7-cp", {"opacity": 0, "scale": 2, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, w(10, "ditiru"), 0.3, "power4.in")
s.tw("#s7-hb", {"opacity": 0, "scale": 2, "transformOrigin": "50% 50%"}, {"opacity": 1, "scale": 1}, w(10, "dibanting"), 0.3, "power4.in")
sfx(w(10, "ditiru"), "pop.mp3", 0.3); sfx(w(10, "dibanting"), "pop.mp3", 0.3)
for i, k in enumerate(("skill", "sistem", "tim", "memaksimalkan")):
    s.pop(f"#s7-l{i}", w(10, k), 0.4); key(w(10, k))
s.rise("#s7-a", w(10, "ngga")); typing(w(10, "ngga")); sfx(w(10, "semalam"), "chime.mp3", 0.28)

chips = "".join(f'<div id="s7-c{i}" class="chip" style="margin:0 10px">{i + 1}</div>' for i in range(4))
s.shot("end", h7b, B[7], f"""{tx("s7-q", "Mana yang paling kuat<br />di <b>bisnismu</b>?", 220, 76)}
<div id="s7-chips" style="position:absolute;left:0;width:1080px;top:450px;display:flex;justify-content:center">{chips}</div>
<div id="s7-photo"><img src="assets/images/vatih-foto.jpg" alt="Ibrahim Vatih" /></div>
{tx("s7-n", "Ibrahim Vatih", 1120, 54)}
<div id="s7-h" class="tx" style="top:1195px;font:700 42px 'Open Sans';color:{RUST}">@vatih</div>
<div id="s7-cta">Tulis 1, 2, 3, atau 4 di komentar</div>
<div id="s7-s" class="tx" style="top:1540px;font:700 44px 'Open Sans'">Semoga bermanfaat.</div>""", "sh grid")
s.rise("#s7-q", w(10, "jadi")); typing(w(10, "jadi"))
for i in range(4):
    s.pop(f"#s7-c{i}", w(10, "empat") + i * 0.12 * ANIM, 0.35); key(w(10, "empat") + i * 0.12 * ANIM, 0.3)
s.tw("#s7-photo", {"opacity": 0, "rotation": -8, "scale": 0.6}, {"opacity": 1, "rotation": 0, "scale": 1}, w(10, "mana"), 0.5, "back.out(2)")
s.rise("#s7-n", w(10, "mana") + 0.3); s.rise("#s7-h", w(10, "mana") + 0.4)
s.rise("#s7-cta", w(10, "tulis")); sfx(w(10, "tulis"), "notification.mp3", 0.3)
s.rise("#s7-s", w(10, "semoga")); typing(w(10, "semoga"), 0.5)
s.write(); S.append(s)

write_root(S)

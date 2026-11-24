"""Episode 10 "Iklan, Promosi, Branding, Bedanya Apa?" (Markethink, Reels 9:16).

One canvas, one camera. A road runs from the hook card (P1) down a zigzag of five cards, one per term:
iklan (P2), promosi (P3), publisitas (P4), PR (P5), selling (P6), ending at the buyer (node). In block 7 the
camera pulls back over the whole road and a hand-drawn brace labels it MARKETING. Branding happens off the
road, "in the buyer's head": P8 (three coffee shops + thought cloud), then a zoom-through into the buyer's
head lands on P9 (brand lives in the head). P10 (cek bisnismu) and P11 (penutup) follow below.

  python tools/assemble.py   (VO 1.2x + tools/timing.json)
  python tools/build.py      (index.html + compositions/board.html)

Coffee shops, names and prices are fictional.
"""
from board import *  # noqa: F401,F403
from board import BASE_CSS  # noqa: F401

def coin(cid, x, y):
    return div(cid, x, y, "Rp", "coin")


def story(sid, x, y, label="story"):
    return div(sid, x, y, f'<div class="sb"><i></i>{label}</div><div class="sc"></div><div class="sh">{icon("heart", 44)}</div>', "story")


def scribble(lid, x0, x1, y):
    pts = [(x0 + (x1 - x0) * k / 6, y + (8 if k % 2 else -8)) for k in range(7)]
    return pline(pts, RED, 9, lid)


# ================================================================== panel layout
PX = {"p1": (0, 0), "p2": (0, 2400), "p3": (1400, 3300), "p4": (0, 4800), "p5": (1400, 5700), "p6": (0, 7200),
      "p8": (4000, 3000), "p10": (4000, 5500), "p11": (4000, 8000)}
NODE = (1940, 8750)

# ---------------------------------------------------------------- P1 hook
p1 = (head("p1", "Udah keluar duit<br/>buat <b>iklan</b>..", w(1, "keluar"), 190, 96)
      + svg(f'<g id="p1-ph"><rect x="150" y="470" width="340" height="620" rx="52" fill="{INK}"/>'
            f'<rect x="174" y="530" width="292" height="500" rx="18" fill="#fff"/>'
            f'<rect x="200" y="560" width="240" height="250" rx="16" fill="{YELLOW}" stroke="{INK}" stroke-width="5"/>'
            f'<text x="320" y="680" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="54" fill="{INK}">IKLAN</text>'
            f'<text x="320" y="740" text-anchor="middle" font-family="Rubik" font-weight="800" font-size="30" fill="{RUST}">promo!</text>'
            f'<rect x="200" y="840" width="240" height="22" rx="11" fill="#e4dccb"/><rect x="200" y="880" width="170" height="22" rx="11" fill="#e4dccb"/>'
            f'<rect x="200" y="950" width="240" height="56" rx="16" fill="{RUST}"/></g>'
            + f'<g id="p1-man">{person(790, 1010, 0.9)}</g>', "p1-svg")
      + "".join(coin(f"p1-c{k}", 200 + k * 62, 400 + (k % 2) * 30) for k in range(4))
      + div("p1-cloud", 610, 560, "?", "cloud", "width:330px;height:240px;font:900 150px/240px Rubik;text-align:center;color:" + RED)
      + div("p1-cd1", 735, 822, "", "dot", "width:44px;height:44px")
      + div("p1-cd2", 760, 880, "", "dot", "width:26px;height:26px")
      + div("p1-tag", 90, 1150, "baru iklan.. <b>belum branding</b>", "tag", "font-size:40px"))
type_in("#p1-tag", w(1, "bisa"), box=True)
pop("#p1-ph", w(1, "duit"), 0.45, 1.6); sfx(w(1, "duit"), "pop.mp3", 0.3)
for k in range(4):
    drop(f"#p1-c{k}", w(1, "duit") + 0.1 + k * 0.12)
    to(f"#p1-c{k}", {"scale": 0, "opacity": 0, "y": 160}, w(1, "duit") + 0.75 + k * 0.08, 0.3, "power2.in")
sfx(w(1, "duit") + 0.15, "cha-ching-cut.mp3", 0.3)
JS.append(f'tl.fromTo("#p1-man", {{"opacity":0,"y":40}}, {{"opacity":1,"y":0,"duration":{round(0.4 * ANIM, 3)}}}, {w(1, "orang")});')
pop("#p1-cd2", w(1, "inget") - 0.1, 0.25); pop("#p1-cd1", w(1, "inget"), 0.25); pop("#p1-cloud", w(1, "inget") + 0.08, 0.4, 2)
sfx(w(1, "inget"), "error.mp3", 0.15)
PILE = [("Iklan", 110, 1270, -8, ("iklan", 3)), ("Promosi", 470, 1255, 6, ("promosi", 1)), ("Publisitas", 150, 1400, 4, ("publisitas", 1)),
        ("PR", 740, 1390, -10, ("pi-ar", 1)), ("Jualan", 430, 1530, -4, ("jualan", 1)), ("Branding", 650, 1545, 7, ("branding", 2))]
for k, (txt, x, y, rot, (word, occ)) in enumerate(PILE):
    p1 += div(f"p1-k{k}", x, y, txt, "lab", f"font-size:54px;rotate:{rot}deg")
    drop(f"#p1-k{k}", w(1, word, occ)); key(w(1, word, occ))
p1 += div("p1-beda", 250, 1700, "BEDA-BEDA", "stamp", f"font-size:96px;color:{RED};border-color:{RED}")
sfx(w(1, "padahal"), "glitch-1.mp3", 0.2)
stamp("#p1-beda", w(1, "beda-beda"), -6); key(w(1, "beda-beda"))
panel("p1", *PX["p1"], p1)

# ---------------------------------------------------------------- P2 iklan
p2 = (head("p2", "Kedai kopi <b>baru buka</b>", w(2, "kedai"), 190, 92)
      + svg(kedai("p2-k", 540, 760, 440), "p2-svg")
      + div("p2-buka", 340, 790, "buka bulan depan", "tag")
      + div("p2-post", 90, 900, f'<div id="p2-pn" class="pt">KOPI POJOK</div><div id="p2-pd" class="pd">Buka 1 Desember</div>'
                               f'<div id="p2-pm" class="pm">{icon("coffee", 54)}<span>kopi susu · americano · roti</span></div>'
                               f'<div id="p2-ph" class="pp">mulai <b>Rp20 rb</b></div><div id="p2-pp" class="promo">PROMO minggu pertama</div>', "poster")
      + vstack("p2-fm", 640, 930, [("p2-f0", f'{icon("file-image", 46, "vertical-align:-8px;margin-right:12px")}Poster', w(2, "poster", 3), PAPER),
                                   ("p2-f1", f'{icon("video-camera", 46, "vertical-align:-8px;margin-right:12px")}Video', w(2, "video"), PAPER),
                                   ("p2-f2", f'{icon("phone", 46, "vertical-align:-8px;margin-right:12px")}Banner<br/>digital', w(2, "banner"), PAPER)],
               gap=24, width=360, size=40)
      + div("p2-term", 90, 1600, "IKLAN", "term")
      + div("p2-sub", 90, 1760, "iklan itu <b>barangnya</b>", "tag", "font-size:40px"))
pop("#p2-k", w(2, "kedai") + 0.25, 0.5, 1.6); sfx(w(2, "kedai") + 0.25, "pop.mp3", 0.3)
type_in("#p2-buka", w(2, "buka"), box=True)
rise("#p2-post", w(2, "poster"), 60, 0.45); key(w(2, "poster"))
type_in("#p2-pn", w(2, "nama"))
type_in("#p2-pd", w(2, "tanggal", 2), sound=False)
pop("#p2-pm", w(2, "menu"), 0.4); key(w(2, "menu"))
type_in("#p2-ph", w(2, "harga"), sound=False); key(w(2, "harga"))
stamp("#p2-pp", w(2, "promo"), -4); key(w(2, "promo"))
pop("#p2-term", w(2, "iklan"), 0.45, 2.4); key(w(2, "iklan")); sfx(w(2, "iklan"), "sparkle.mp3", 0.18)
type_in("#p2-sub", w(2, "intinya"), box=True)
panel("p2", *PX["p2"], p2)

# ---------------------------------------------------------------- P3 promosi
P3_ROWS = [("p3-d0", "location", "Gerbang kompleks", 880, ("gerbang", 1)),
           ("p3-d1", "shop", "Warung sebelah", 1080, ("warung", 1)),
           ("p3-d2", "instagram", "Di-boost di IG", 1280, ("di-boost", 1))]
p3 = (head("p3", "Disimpen <b>di laci</b>..", w(3, "disimpen"), 190, 92)
      + div("p3-dr", 110, 400, icon("drawer", 300), "")
      + div("p3-mp", 250, 450, "KOPI<br/>POJOK", "minip")
      + div("p3-no", 470, 560, "ngga ada yang liat", "tag", "font-size:38px")
      + div("p3-term", 90, 1480, "PROMOSI", "term")
      + div("p3-c1", 90, 1640, "Iklan <b>= barangnya</b>", "tag", "font-size:38px")
      + div("p3-c2", 90, 1740, "Promosi <b>= kegiatan nyebarinnya</b>", "tag", "font-size:38px"))
pop("#p3-dr", w(3, "laci"), 0.45, 1.8); pop("#p3-mp", w(3, "laci") + 0.15, 0.4); sfx(w(3, "laci"), "pop.mp3", 0.3)
type_in("#p3-no", w(3, "ngga"), box=True)
to("#p3-mp", {"x": -110, "y": 560, "scale": 1.35, "rotation": -4}, w(3, "dipasang"), 0.6, "power3.inOut"); sfx(w(3, "dipasang"), "whoosh-short.mp3", 0.25)
to("#p3-no", {"opacity": 0.35}, w(3, "dipasang"), 0.3)
for k, (rid, ic, txt, y, (word, occ)) in enumerate(P3_ROWS):
    p3 += div(rid, 480, y, f'{icon(ic, 64)}<div>{txt}</div>', "fact", "font-size:38px;padding:18px 28px;gap:20px")
    p3 += svg(arrow_svg(340, 1110, 465, y + 52, INK, 8, True), f"p3-a{k}")
    dash_draw(f"p3-a{k}", w(3, word, occ) - 0.25, 330, 480, 5, 0.3)
    pop(f"#{rid}", w(3, word, occ), 0.4, 2); key(w(3, word, occ))
pop("#p3-term", w(3, "promosi"), 0.45, 2.4); key(w(3, "promosi")); sfx(w(3, "promosi"), "sparkle.mp3", 0.18)
type_in("#p3-c1", w(3, "iklan", 2), box=True)
type_in("#p3-c2", w(3, "promosi", 2), box=True)
panel("p3", *PX["p3"], p3)

# ---------------------------------------------------------------- P4 publisitas
CUPX, CUPY = 540, 610
p4 = (head("p4", "Hari <b>pembukaan</b>", w(4, "hari"), 190, 92)
      + svg(f'<g id="p4-cup"><rect x="{CUPX + 170}" y="{CUPY - 40}" width="120" height="80" rx="40" fill="#fff" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="{CUPX}" cy="{CUPY}" r="270" fill="#fff" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="{CUPX}" cy="{CUPY}" r="200" fill="{COFFEE}" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="{CUPX}" cy="{CUPY}" r="150" fill="{FOAM}"/></g>'
            + pline([(CUPX - 70, CUPY - 40), (CUPX - 50, CUPY - 62), (CUPX - 30, CUPY - 40)], COFFEE, 12, "p4-e1")
            + pline([(CUPX + 30, CUPY - 40), (CUPX + 50, CUPY - 62), (CUPX + 70, CUPY - 40)], COFFEE, 12, "p4-e2")
            + pline([(CUPX - 80, CUPY + 20), (CUPX - 40, CUPY + 70), (CUPX, CUPY + 84), (CUPX + 40, CUPY + 70), (CUPX + 80, CUPY + 20)], COFFEE, 12, "p4-sm"),
            "p4-svg")
      + div("p4-gr", 760, 820, "GRATIS", "lab", f"font-size:52px;background:{YELLOW};rotate:6deg")
      + div("p4-cam", 90, 930, icon("camera", 110), "")
      + story("p4-s0", 230, 960) + story("p4-s1", 480, 990) + story("p4-s2", 730, 960, "akun kuliner")
      + div("p4-term", 90, 1460, "PUBLISITAS", "term")
      + div("p4-t1", 90, 1620, "orang lain yang <b>cerita</b>", "tag", "font-size:38px")
      + div("p4-t2", 90, 1720, "sukarela.. <b>tanpa dibayar</b>", "tag", "font-size:38px"))
pop("#p4-cup", w(4, "latte"), 0.5, 1.6); sfx(w(4, "latte"), "pop.mp3", 0.3)
for k, lid in enumerate(("p4-e1", "p4-e2", "p4-sm")):
    draw(lid, w(4, "wajah") + k * 0.18, 0.35)
pop("#p4-gr", w(4, "gratis"), 0.4, 2.4); key(w(4, "gratis"))
pop("#p4-cam", w(4, "foto"), 0.35, 2); sfx(w(4, "foto"), "click.mp3", 0.4)
for k, (word, occ) in enumerate((("posting", 1), ("story", 1), ("akun", 1))):
    pop(f"#p4-s{k}", w(4, word, occ), 0.4, 1.8); sfx(w(4, word, occ), "pop.mp3", 0.28)
    pop(f"#p4-s{k} .sh", w(4, word, occ) + 0.3, 0.3, 3)
pop("#p4-term", w(4, "publisitas"), 0.45, 2.4); key(w(4, "publisitas")); sfx(w(4, "publisitas"), "sparkle.mp3", 0.18)
type_in("#p4-t1", w(4, "orang", 2), box=True)
type_in("#p4-t2", w(4, "sukarela"), box=True)
panel("p4", *PX["p4"], p4)

# ---------------------------------------------------------------- P5 PR
p5 = (head("p5", "Rame.. muncul<br/><b>pertanyaan</b>", w(5, "muncul"), 190, 92)
      + div("p5-q1", 90, 440, "Pake gula asli ngga sih?", "bub")
      + div("p5-q2", 260, 610, "Antrinya sampai sejam?", "bub")
      + div("p5-k1", 760, 420, "✓", "tick")
      + div("p5-k2", 880, 590, "✓", "tick")
      + svg(person(270, 1010, 0.95), "p5-man")
      + div("p5-mic", 330, 1060, icon("mic", 120), "")
      + vstack("p5-ch", 540, 820, [("p5-c0", f'{icon("instagram", 44, "vertical-align:-8px;margin-right:12px")}Akun resmi', w(5, "akun"), PAPER),
                                   ("p5-c1", f'{icon("mic", 44, "vertical-align:-8px;margin-right:12px")}Podcast lokal', w(5, "podcast"), PAPER),
                                   ("p5-c2", f'{icon("speaker", 44, "vertical-align:-8px;margin-right:12px")}Media', w(5, "media"), PAPER)],
               gap=22, width=450, size=40)
      + div("p5-pr", 90, 1380, "Public Relations", "hd", "font-size:84px;width:900px")
      + div("p5-term", 90, 1500, "PR", "term")
      + div("p5-sub", 90, 1690, "kita yang <b>jelasin</b> ke publik", "tag", "font-size:38px"))
type_in("#p5-q1", w(5, '"ini'), box=True)
type_in("#p5-q2", w(5, '"katanya'), box=True)
JS.append(f'tl.fromTo("#p5-man", {{"opacity":0,"y":40}}, {{"opacity":1,"y":0,"duration":{round(0.4 * ANIM, 3)}}}, {w(5, "pemiliknya")});')
pop("#p5-mic", w(5, "pemiliknya") + 0.2, 0.4, 2); sfx(w(5, "pemiliknya") + 0.2, "pop.mp3", 0.28)
pop("#p5-k1", w(5, "jelasin"), 0.35, 2.4); pop("#p5-k2", w(5, "jelasin") + 0.2, 0.35, 2.4)
sfx(w(5, "jelasin"), "ui-action-complete.mp3", 0.25)
type_in("#p5-sub", w(5, "menjelaskan"), box=True)
type_in("#p5-pr", w(5, "public"))
pop("#p5-term", w(5, "public") + 0.3, 0.45, 2.4); key(w(5, "public") + 0.3); sfx(w(5, "public") + 0.3, "sparkle.mp3", 0.18)
panel("p5", *PX["p5"], p5)

# ---------------------------------------------------------------- P6 selling
p6 = (head("p6", "Antri di <b>kasir</b>", w(6, "antri"), 190, 92)
      + svg(f'<g id="p6-ct"><rect x="120" y="760" width="840" height="150" rx="16" fill="{RUST}" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="100" y="730" width="880" height="40" rx="12" fill="{INK}"/>'
            f'<rect x="600" y="540" width="270" height="190" rx="18" fill="{YELLOW}" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="630" y="565" width="210" height="80" rx="10" fill="#fff" stroke="{INK}" stroke-width="5"/>'
            f'<text x="735" y="622" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="40" fill="{INK}">Rp</text>'
            f'<rect x="560" y="700" width="350" height="34" rx="10" fill="{INK}"/></g>'
            f'<g id="p6-cups">' + "".join(f'<path d="M{x} 640 h70 l-10 90 h-50 Z" fill="#fff" stroke="{INK}" stroke-width="6"/>'
                                          f'<rect x="{x - 4}" y="626" width="78" height="20" rx="8" fill="{COFFEE}" stroke="{INK}" stroke-width="5"/>'
                                          for x in (200, 310, 420)) + '</g>', "p6-svg")
      + div("p6-menu", 140, 990, '<div id="p6-r0" class="mrow"><span>1 kopi susu</span><b>Rp20 rb</b></div>'
                                 '<div id="p6-r1" class="mrow"><span>2 kopi susu</span><b>Rp35 rb</b></div>'
                                 '<div id="p6-r2" class="mrow hi"><span>+ roti bakar</span><b>Rp40 rb</b></div>', "menu")
      + div("p6-buj", 90, 1470, "bujukan di <b>titik bayar</b>", "tag", "font-size:40px")
      + div("p6-term", 90, 1580, "SELLING", "term")
      + div("p6-sub", 90, 1760, "= <b>jualan</b>", "tag", "font-size:40px"))
pop("#p6-ct", w(6, "dateng"), 0.45, 1.6); sfx(w(6, "dateng"), "pop.mp3", 0.28)
pop("#p6-cups", w(6, "kasir"), 0.4, 2)
fade("#p6-menu", w(6, '"kopi') - 0.1, 0.25)
for k, (word, occ) in enumerate((("dua", 1), ("ambil", 1), ("tambah", 1))):
    rise(f"#p6-r{k}", w(6, word, occ), 30, 0.35); key(w(6, word, occ))
sfx(w(6, "dapet"), "cha-ching-cut.mp3", 0.3)
type_in("#p6-buj", w(6, "bujukan"), box=True)
pop("#p6-term", w(6, "selling"), 0.45, 2.4); key(w(6, "selling")); sfx(w(6, "selling"), "sparkle.mp3", 0.18)
type_in("#p6-sub", w(6, "jualan"), box=True, sound=False)
panel("p6", *PX["p6"], p6)

# ---------------------------------------------------------------- the buyer at the end of the road
WORLD.append(div("node", NODE[0] - 270, NODE[1] - 270, f'{icon("user", 230)}<div>Pembeli</div>', "node"))

# ---------------------------------------------------------------- roads between the cards
cen = {p: (x + W / 2, y + H / 2) for p, (x, y) in PX.items()}
road("rd1", [(540, 1920), (540, 2400)], ROAD, ls(2) - 0.6, 0.8)
road("rd2", [cen["p2"], cen["p3"]], ROAD, ls(3) - 0.6, 0.9)
road("rd3", [cen["p3"], cen["p4"]], ROAD, ls(4) - 0.6, 0.9)
road("rd4", [cen["p4"], cen["p5"]], ROAD, ls(5) - 0.6, 0.9)
road("rd5", [cen["p5"], cen["p6"]], ROAD, ls(6) - 0.6, 0.9)
road("rd6", [cen["p6"], NODE], ROAD, ls(7) - 0.2, 1.0)

# token: a cup that rides the whole road at "seluruh perjalanan"
TOKP = [cen["p2"], cen["p3"], cen["p4"], cen["p5"], cen["p6"], NODE]
WORLD.append(div("tok", TOKP[0][0] - 130, TOKP[0][1] - 130, icon("coffee", 200), "tok"))
t0 = w(7, "seluruh")
fade("#tok", t0, 0.2)
for k, (x, y) in enumerate(TOKP[1:], 1):
    to("#tok", {"x": x - TOKP[0][0], "y": y - TOKP[0][1]}, t0 + 0.1 + (k - 1) * 0.46, 0.5, "power1.inOut")
pop("#node", w(7, "tangan"), 0.5, 2); sfx(w(7, "tangan"), "ui-action-complete.mp3", 0.3)

# ---------------------------------------------------------------- P8 branding
K8 = [(230, GREEN, "KOPI A"), (540, ORANGE, "KOPI B"), (850, BLUE2, "KOPI C")]
p8 = (head("p8", "Terus <b>branding</b><br/>apa?", w(8, "branding"), 190, 92)
      + svg("".join(kedai(f"p8-k{k}", x, 760, 270, c, s) for k, (x, c, s) in enumerate(K8)), "p8-svg")
      + div("p8-t1", 120, 800, "kopinya mirip", "tag")
      + div("p8-t2", 560, 800, "harganya mirip", "tag")
      + div("p8-why", 90, 900, "kenapa milih <b>yang satu</b>?", "lab", "font-size:46px")
      + svg(person(230, 1380, 1.0), "p8-man")
      + div("p8-d1", 330, 1250, "", "dot", "width:30px;height:30px")
      + div("p8-d2", 360, 1170, "", "dot", "width:48px;height:48px")
      + div("p8-cl", 390, 1030, "", "cloud", "width:620px;height:560px")
      + vstack("p8-im", 430, 1120, [("p8-i0", f'<span class="dot2" style="background:{GREEN}"></span>Cepet dan rapi', w(8, "cepet"), "#fff"),
                                    ("p8-i1", f'<span class="dot2" style="background:{ORANGE}"></span>Nongkrong sampai malem', w(8, "nongkrong"), "#fff"),
                                    ("p8-i2", f'<span class="dot2" style="background:{BLUE2}"></span>Paling murah', w(8, "paling"), "#fff")],
               gap=18, width=560, size=34)
      + div("p8-br", 560, 1440, "itu BRAND", "stamp", f"font-size:70px;color:{RED};border-color:{RED}"))
for k in range(3):
    pop(f"#p8-k{k}", w(8, "tiga") + k * 0.15, 0.45, 1.8); sfx(w(8, "tiga") + k * 0.15, "pop.mp3", 0.25)
type_in("#p8-t1", w(8, "kopinya"), box=True)
type_in("#p8-t2", w(8, "harganya"), box=True)
JS.append(f'tl.fromTo("#p8-man", {{"opacity":0,"y":40}}, {{"opacity":1,"y":0,"duration":{round(0.4 * ANIM, 3)}}}, {w(8, "kenapa")});')
type_in("#p8-why", w(8, "kenapa"), box=True)
pop("#p8-d1", w(8, "kepala") - 0.15, 0.25); pop("#p8-d2", w(8, "kepala") - 0.05, 0.25); pop("#p8-cl", w(8, "kepala"), 0.45, 1.8)
sfx(w(8, "kepala"), "pop.mp3", 0.3)
stamp("#p8-br", w(8, "brand", 2), -6); key(w(8, "brand", 2))
panel("p8", *PX["p8"], p8)

# ---------------------------------------------------------------- P9 inside the buyer's head (zoom-through)
CL = [("Logo", 450, ("logo", 1)), ("Poster", 558, ("poster", 1)), ("Caption", 666, ("caption", 1))]
p9 = head("p9", "Brand tinggal<br/>di <b>mana</b>?", w(9, "brand"), 190, 92)
p9 += "".join(div(f"p9-x{k}", 90, y, t, "lab", "font-size:44px") for k, (t, y, _) in enumerate(CL))
p9 += svg("".join(scribble(f"p9-s{k}", 75, 345, y + 42) for k, (_, y, _) in enumerate(CL)), "p9-ss")
for k, (_, y, (word, occ)) in enumerate(CL):
    pop(f"#p9-x{k}", w(9, word, occ), 0.4, 2); key(w(9, word, occ))
    draw(f"p9-s{k}", w(9, word, occ) + 0.3, 0.3); sfx(w(9, word, occ) + 0.3, "error.mp3", 0.1)
p9 += (svg(person(760, 640, 0.8), "p9-man")
       + div("p9-hd", 420, 880, "di kepala pembeli", "stamp", f"font-size:54px;color:{GREEN};border-color:{GREEN}")
       + divider_h("p9-div", 1010, w(9, "kedainya") - 0.2)
       + div("p9-l", 90, 1060, "Kedainya bilang..", "tag", "font-size:34px")
       + div("p9-r", 600, 1060, "Kenyataannya..", "tag", "font-size:34px")
       + div("p9-ban", 90, 1180, f'{icon("megaphone", 60)}<div>Pelayanan<br/><b>cepat</b></div>', "fact", "font-size:42px;padding:18px 26px;gap:18px")
       + svg(f'<g id="p9-clk"><circle cx="780" cy="1250" r="115" fill="#fff" stroke="{INK}" stroke-width="10"/>'
             + "".join(f'<line x1="{780 + 92 * math.sin(a * math.pi / 6):.0f}" y1="{1250 - 92 * math.cos(a * math.pi / 6):.0f}" '
                       f'x2="{780 + 104 * math.sin(a * math.pi / 6):.0f}" y2="{1250 - 104 * math.cos(a * math.pi / 6):.0f}" stroke="{INK}" stroke-width="7"/>' for a in range(12))
             + f'<line x1="780" y1="1250" x2="780" y2="1180" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
             f'<line id="p9-mh" x1="780" y1="1250" x2="780" y2="1162" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>'
             f'<circle cx="780" cy="1250" r="12" fill="{INK}"/></g>', "p9-cs")
       + div("p9-30", 640, 1390, "nunggu <b>30 menit</b>", "tag", "font-size:34px")
       + div("p9-lama", 90, 1500, "Yang nempel.. <b>kedai yang lama</b>", "lab", f"font-size:40px;background:{SOFTRED}")
       + div("p9-o1", 90, 1650, "<s>yang kita omongin</s>", "tag", "font-size:40px;background:#8a8075")
       + div("p9-o2", 90, 1760, "✓ yang mereka <b>alamin</b>", "tag", f"font-size:40px;background:{GREEN}"))
p9 += svg(f'<polyline id="p9-vd" points="{" ".join(f"{545 + 5 * math.sin(y / 37):.1f},{y}" for y in range(1060, 1461, 15))}" fill="none" '
          f'stroke="{INK}" stroke-width="6" stroke-dasharray="28 20" opacity=".55" stroke-linecap="round"/>', "p9-vds")
JS.append(f'tl.fromTo("#p9-man", {{"opacity":0,"y":40}}, {{"opacity":1,"y":0,"duration":{round(0.4 * ANIM, 3)}}}, {w(9, "brand", 2)});')
stamp("#p9-hd", w(9, "kepala"), -4); key(w(9, "kepala"))
type_in("#p9-l", w(9, "kedainya"), box=True)
pop("#p9-ban", w(9, '"pelayanan'), 0.4, 2); key(w(9, '"pelayanan'))
tw("#p9-vds", {"clipPath": "inset(0% 0% 100% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, w(9, "tapi") - 0.2, 0.4, "steps(12)")
type_in("#p9-r", w(9, "tapi"), box=True)
pop("#p9-clk", w(9, "dateng") - 0.1, 0.4, 2)
tw("#p9-mh", {"rotation": 0, "svgOrigin": "780 1250"}, {"rotation": 180}, w(9, "nunggunya"), 1.3, "power1.inOut")
type_in("#p9-30", w(9, "setengah"), box=True, sound=False); key(w(9, "setengah"))
type_in("#p9-lama", w(9, '"kedai'), box=True); sfx(w(9, '"kedai') + 0.3, "error.mp3", 0.16)
type_in("#p9-o1", w(9, "kita", 1), box=True)
type_in("#p9-o2", w(9, "mereka"), box=True, sound=False); sfx(w(9, "mereka"), "ui-action-complete.mp3", 0.28)
P9S = 0.075
p8x, p8y = PX["p8"]
panel("p9", p8x + 230 - W * P9S / 2, p8y + 1370 - H * P9S / 2, p9, s=P9S)
pop("#p9", w(8, "brand", 2) + 0.35, 0.35, 1.6)

# ---------------------------------------------------------------- P10 cek bisnismu
p10 = (head("p10", "Cek <b>bisnismu</b>", w(10, "cek"), 190, 92)
       + svg(person(260, 640, 0.9), "p10-man")
       + div("p10-q", 450, 420, "Satu kata tentang<br/><b>usahamu</b>?", "bub", "font-size:42px")
       + div("p10-a1", 90, 980, '<div class="al">Kata dari pembeli</div><div id="p10-b1" class="blank">?</div>', "ans")
       + div("p10-eq", 420, 1240, "=", "eq")
       + div("p10-eqq", 600, 1250, "?", "eq", f"font-size:90px;color:{RED};width:90px")
       + div("p10-a2", 90, 1420, '<div class="al">Kata yang kamu mau</div><div id="p10-b2" class="blank">?</div>', "ans"))
JS.append(f'tl.fromTo("#p10-man", {{"opacity":0,"y":40}}, {{"opacity":1,"y":0,"duration":{round(0.4 * ANIM, 3)}}}, {w(10, "pembelimu")});')
type_in("#p10-q", w(10, "ditanya"), box=True)
pop("#p10-a1", w(10, "satu"), 0.4, 1.8); key(w(10, "satu"))
pop("#p10-b1", w(10, "jawabannya"), 0.35, 3); key(w(10, "jawabannya"))
pop("#p10-eq", w(10, "sama"), 0.4, 2); key(w(10, "sama"))
pop("#p10-eqq", w(10, "belum"), 0.35, 3)
JS.append(f'tl.to("#p10-eqq", {{"opacity": 0.2, "duration": 0.25, "yoyo": true, "repeat": 5, "ease": "sine.inOut"}}, {w(10, "belum") + 0.4});')
pop("#p10-a2", w(10, "pengin"), 0.4, 1.8); key(w(10, "pengin"))
pop("#p10-b2", w(10, "tanam"), 0.35, 3)
panel("p10", *PX["p10"], p10)

# ---------------------------------------------------------------- P11 penutup
p11 = (div("p11-l1", 90, 230, "Iklan bisa <b>dibeli</b>", "hd", "font-size:80px;width:900px")
       + div("p11-l2", 90, 350, "Promosi bisa <b>dikejar</b>", "hd", "font-size:80px;width:900px")
       + div("p11-l3", 90, 480, "Brand <b>dibangun</b>..", "hd", "font-size:104px;width:900px")
       + div("p11-t", 90, 630, "dari pengalaman yang <b>konsisten</b>", "tag", "font-size:40px")
       + divider_h("p11-div", 760, w(11, "kamu") - 0.3)
       + div("p11-q", 140, 820, "Mau diinget<br/>sebagai <b>apa</b>?", "qcard")
       + div("p11-cm", 300, 1110, "Tulis di komentar", "tag", "font-size:40px")
       + div("p11-ph", 120, 1300, '<img src="assets/images/vatih-foto.jpg" alt="" />', "photo")
       + div("p11-end", 540, 1420, "Semoga<br/>bermanfaat.", "hd", "font-size:72px;width:450px"))
type_in("#p11-l1", w(11, "iklan"))
type_in("#p11-l2", w(11, "promosi"))
type_in("#p11-l3", w(11, "brand"))
type_in("#p11-t", w(11, "pengalaman"), box=True)
type_in("#p11-q", w(11, "kamu"), box=True)
type_in("#p11-cm", w(11, "tulis"), box=True, sound=False); sfx(w(11, "tulis"), "notification.mp3", 0.28)
pop("#p11-ph", w(11, "komentar"), 0.45, 1.8)
type_in("#p11-end", w(11, "semoga"))
panel("p11", *PX["p11"], p11)

# ================================================================== block 7 overview HUD
OV_S = 0.24
OV_C = (1240, 2400 + (960 - 300) / OV_S)


def scr(wx, wy):
    return 540 + (wx - OV_C[0]) * OV_S, 960 + (wy - OV_C[1]) * OV_S


OVC = [("ov0", "Produk", scr(540, 1500), ("produk", 1)), ("ov1", "Iklan", scr(*cen["p2"]), ("iklan", 1)),
       ("ov2", "Promosi", scr(*cen["p3"]), ("promosi", 1)), ("ov3", "Publisitas", scr(*cen["p4"]), ("publisitas", 1)),
       ("ov4", "PR", scr(*cen["p5"]), ("pi-ar", 1)), ("ov5", "Selling", scr(*cen["p6"]), ("jualan", 1))]
for cid, txt, (sx, sy), (word, occ) in OVC:
    HUD.append(div(cid, round(sx - 170), round(sy - 44), f'<span class="lab ovl">{txt}</span>', "", "width:340px;text-align:center"))
    pop(f"#{cid}", w(7, word, occ), 0.4, 2.2); key(w(7, word, occ))
BR = "M232 110 C200 112 196 140 196 180 L196 900 C196 950 186 970 160 980 C186 990 196 1010 196 1060 L196 1790 C196 1830 200 1856 232 1860"
HUD.append(f'<div id="ov-br" style="left:0;top:0;width:1080px;height:1920px"><svg viewBox="0 0 1080 1920" style="width:1080px;height:1920px;overflow:visible">'
           f'<path d="{BR}" fill="none" stroke="{RUST}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')
tw("#ov-br", {"clipPath": "inset(0% 0% 100% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, w(7, "direncanain"), 1.0, "steps(24)")
HUD.append(div("ov-mk", 110 - 450, 980 - 60, "MARKETING", "hd", f"width:900px;text-align:center;font-size:104px;color:{RUST};rotate:-90deg;"
               f"-webkit-text-stroke:12px #ede3c8;paint-order:stroke fill"))
type_in("#ov-mk", w(7, "marketing"))
sfx(w(7, "marketing"), "chime.mp3", 0.22)
HUD.append(div("ov-n1", 540, 220, "bukan <b>satu kegiatan</b>", "tag", "font-size:38px"))
HUD.append(div("ov-n2", 540, 320, "tapi seluruh <b>perjalanan</b>", "tag", "font-size:38px"))
type_in("#ov-n1", w(7, "bukan"), box=True)
type_in("#ov-n2", w(7, "seluruh"), box=True)
HUD_OUT = "#" + ",#".join([c[0] for c in OVC] + ["ov-br", "ov-mk", "ov-n1", "ov-n2"])
to(HUD_OUT, {"opacity": 0}, ls(8) - 0.75, 0.3, "power1.in")

# ---------------------------------------------------------------- HUD rubric tag
HUD.append('<div id="hud-tag" class="rubrik">MARKETHINK</div>')
pop("#hud-tag", 0.05, 0.4, 2)
to("#hud-tag", {"opacity": 0}, 2.6, 0.4, "power1.in")

# ================================================================== camera path
cam_start(fit("p1"))
go("p2", 2)
go("p3", 3)
go("p4", 4)
go("p5", 5)
go("p6", 6)
move(ls(7) - 0.3, (OV_C[0], OV_C[1], math.log(OV_S)), 2.2, 0, "power2.inOut")
go("p8", 8, 2.0, -0.5, 0.6)
move(w(8, "brand", 2) + 0.3, fit("p9"), 1.4, 0, "power2.inOut")      # zoom-through into the buyer's head
go("p10", 10, 1.8, -0.3, 0.6)
go("p11", 11, 1.5, -0.3, 0.55)

# ================================================================== write
write(f"""
.coin {{ width: 92px; height: 92px; border-radius: 50%; background: {YELLOW}; border: 6px solid {INK}; font: 900 34px/80px "Rubik"; text-align: center; }}
.cloud {{ background: #fff; border: 8px solid {INK}; border-radius: 50%; box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
.dot {{ background: #fff; border: 6px solid {INK}; border-radius: 50%; }}
.dot2 {{ display: inline-block; width: 30px; height: 30px; border-radius: 50%; margin-right: 16px; border: 4px solid {INK}; vertical-align: -3px; }}
.term {{ padding: 10px 40px 14px; border-radius: 24px; background: {RUST}; color: #fff; border: 7px solid {INK}; font: 900 92px/1.1 "Rubik"; letter-spacing: .02em;
  box-shadow: 10px 10px 0 rgba(43,33,24,.18); white-space: nowrap; }}
.poster {{ width: 500px; height: 640px; padding: 36px 34px; border: 7px solid {INK}; border-radius: 22px; background: #fff; box-shadow: 12px 12px 0 rgba(43,33,24,.14);
  display: flex; flex-direction: column; gap: 22px; rotate: -2deg; }}
.poster .pt {{ font: 900 66px/1 "Rubik"; color: {RUST}; }}
.poster .pd {{ font: 800 38px "Rubik"; }}
.poster .pm {{ display: flex; align-items: center; gap: 14px; font: 600 28px "Open Sans"; }}
.poster .pp {{ font: 800 44px "Rubik"; }}
.poster .pp b {{ color: {RUST}; }}
.poster .promo {{ align-self: flex-start; margin-top: 10px; padding: 12px 22px; border: 5px solid {INK}; border-radius: 14px; background: {YELLOW}; font: 900 34px "Rubik"; }}
.minip {{ width: 150px; height: 190px; padding-top: 50px; border: 5px solid {INK}; border-radius: 12px; background: {YELLOW}; font: 900 32px/1.1 "Rubik"; text-align: center; color: {INK}; rotate: 8deg; }}
.story {{ width: 220px; height: 400px; border: 6px solid {INK}; border-radius: 28px; background: #fff; overflow: hidden; box-shadow: 8px 8px 0 rgba(43,33,24,.12); }}
.story .sb {{ display: flex; align-items: center; gap: 10px; padding: 14px; font: 700 22px "Open Sans"; white-space: nowrap; }}
.story .sb i {{ flex: none; width: 34px; height: 34px; border-radius: 50%; background: {ORANGE}; border: 4px solid {INK}; }}
.story .sc {{ margin: 10px auto; width: 150px; height: 150px; border-radius: 50%; background: {FOAM}; border: 18px solid {COFFEE}; }}
.story .sh {{ position: absolute; right: 16px; bottom: 16px; }}
.bub {{ padding: 22px 32px; border: 6px solid {INK}; border-radius: 30px 30px 30px 6px; background: #fff; font: 800 44px/1.15 "Rubik"; box-shadow: 8px 8px 0 rgba(43,33,24,.12); white-space: nowrap; }}
.bub b {{ color: {RUST}; }}
.tick {{ width: 84px; height: 84px; border-radius: 50%; background: {GREEN}; color: #fff; border: 6px solid {INK}; font: 900 50px/72px "Rubik"; text-align: center; }}
.menu {{ width: 800px; padding: 26px 40px; border: 8px solid {INK}; border-radius: 26px; background: #2f3a33; }}
.mrow {{ display: flex; justify-content: space-between; padding: 14px 0; font: 700 46px "Open Sans"; color: #fff; border-bottom: 3px dashed rgba(255,255,255,.3); }}
.mrow b {{ font: 900 52px "Rubik"; color: {YELLOW}; }}
.mrow.hi {{ border: none; }}
.mrow.hi span {{ color: {YELLOW}; }}
.node {{ position: absolute; width: 540px; height: 540px; border-radius: 50%; border: 14px solid {INK}; background: {YELLOW}; display: flex; flex-direction: column; align-items: center;
  justify-content: center; gap: 6px; font: 900 76px "Rubik"; box-shadow: 18px 18px 0 rgba(43,33,24,.16); }}
.tok {{ position: absolute; width: 260px; height: 260px; border-radius: 50%; background: #fff; border: 12px solid {INK}; display: flex; align-items: center; justify-content: center; }}
.ovl {{ font-size: 46px; font-weight: 900; box-shadow: 8px 8px 0 rgba(43,33,24,.2); }}
.ans {{ width: 900px; height: 210px; padding: 24px 36px; border: 7px solid {INK}; border-radius: 28px; background: #fff; box-shadow: 10px 10px 0 rgba(43,33,24,.12); }}
.ans .al {{ font: 700 34px "Open Sans"; color: rgba(43,33,24,.7); }}
.ans .blank {{ margin-top: 14px; width: 520px; border-bottom: 8px dashed rgba(43,33,24,.45); font: 900 72px/1 "Rubik"; color: {RUST}; text-align: center; }}
.eq {{ width: 160px; font: 900 150px/1 "Rubik"; text-align: center; color: {INK}; }}
.qcard {{ width: 800px; padding: 40px 50px; border: 8px solid {INK}; border-radius: 34px; background: {YELLOW}; font: 900 92px/1.05 "Rubik"; rotate: -1.5deg; }}
.qcard b {{ color: {RED}; }}
.photo {{ width: 380px; height: 380px; border-radius: 50%; overflow: hidden; border: 10px solid {INK}; box-shadow: 12px 12px 0 rgba(43,33,24,.16); }}
.photo img {{ width: 100%; height: 100%; object-fit: cover; }}
""")

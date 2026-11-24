"""Episode 17 "Sebelum Ambil Keputusan, Tanya Ini Dulu" -- 16:9 YouTube version (1920x1080).

Same VO, timing, story and camera path as tools/build.py (Reels 9:16); every card is re-laid out for landscape:
mostly two columns, left = the question and its first beat, right (after a hand-drawn vertical divider) = the turn.
The receipt line of each question card prints at the top right.

  python tools/build_yt.py   (youtube/index.html + youtube/compositions/board.html, assets copied into youtube/)
  cd youtube && npx hyperframes@0.9.10 render -o ../renders/sebelum-ambil-keputusan-youtube-v1.mp4
"""
import os
import shutil

os.environ["WIDE"] = "1"
from board import *  # noqa: E402,F401,F403

DIM = "#e6e0d4"
COL2 = 1060   # x where the right column starts


# ------------------------------------------------------------------ project folder (assets copied, not linked)
def setup():
    OUT.mkdir(exist_ok=True)
    for sub in ("fonts", "icons", "images", "sfx"):
        shutil.copytree(ROOT / "assets" / sub, OUT / "assets" / sub, dirs_exist_ok=True)
    (OUT / "assets/voice").mkdir(parents=True, exist_ok=True)
    src, dst = ROOT / "assets/voice/vo.wav", OUT / "assets/voice/vo.wav"
    if not dst.exists() or dst.stat().st_mtime < src.stat().st_mtime:
        shutil.copy2(src, dst)
    (OUT / "package.json").write_text(json.dumps({
        "name": "sebelum-ambil-keputusan-youtube", "private": True, "type": "module",
        "scripts": {k: f"npx --yes hyperframes@0.9.10 {k if k != 'dev' else 'preview'}" for k in ("dev", "check", "render", "publish")}},
        indent=2) + "\n", encoding="utf-8")
    shutil.copy2(ROOT / "hyperframes.json", OUT / "hyperframes.json")
    (OUT / "meta.json").write_text(json.dumps({"id": "sebelum-ambil-keputusan-youtube",
                                               "name": "Sebelum Ambil Keputusan, Tanya Ini Dulu (YouTube 16:9)"}), encoding="utf-8")


# ------------------------------------------------------------------ helpers
def ico(name, size=50):
    return icon(name, size, "vertical-align:-10px;margin-right:16px")


def strike(lid, x0, x1, y, t, snd=True):
    out = pline([(x0 + (x1 - x0) * k / 6, y + (8 if k % 2 else -8)) for k in range(7)], RED, 9, lid)
    draw(lid, t, 0.3)
    if snd:
        sfx(t, "error.mp3", 0.1)
    return out


def wiggle(sel, t, rot=4, n=5):
    JS.append(f'tl.to("{sel}", {{"rotation": {rot}, "duration": 0.08, "yoyo": true, "repeat": {n}, "ease": "sine.inOut"}}, {round(t, 3)});')


def num(cid, n, x, y, t, col=RUST):
    pop(f"#{cid}", t, 0.4, 2.4); key(t)
    return div(cid, x, y, str(n), "num", f"background:{col}")


def qhead(pid, n, en, q, t_num, t_q, size=56):
    type_in(f"#{pid}-en", t_num + 0.15, sound=False)
    type_in(f"#{pid}-q", t_q)
    return (num(f"{pid}-n", n, 110, 80, t_num)
            + div(f"{pid}-en", 270, 86, en, "hd", f"font-size:110px;color:{RUST}")
            + div(f"{pid}-q", 110, 235, q, "hd", f"font-size:{size}px;white-space:nowrap"))


def rc(pid, n, en, txt, t):
    """Receipt line, printed at the top right of a question card."""
    tw(f"#{pid}-rc", {"clipPath": "inset(0% 0% 100% 0%)", "y": -30}, {"clipPath": "inset(0% 0% 0% 0%)", "y": 0}, t, 0.5, "steps(6)")
    sfx(t, "click.mp3", 0.3); key(t + 0.25)
    return div(f"{pid}-rc", 1010, 84, f'<span class="rn">{n:02d}</span><span class="rk">{en}</span><span class="rq">{txt}</span>'
               '<span class="rt">✓</span>', "rc")


def divider_v(sid, x, t, y0=90, y1=990):
    """Hand-drawn vertical divider between the two columns, drawn top to bottom."""
    pts = " ".join(f"{x + 5 * math.sin(y / 41) + 2.5 * math.sin(y / 13 + 1):.1f},{y}" for y in range(y0, y1 + 1, 15))
    tw(f"#{sid}", {"clipPath": "inset(0% 0% 100% 0%)"}, {"clipPath": "inset(0% 0% 0% 0%)"}, t, 0.5, "steps(16)")
    return svg(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" '
               f'stroke-dasharray="28 20" opacity=".55"/>', sid)


def arrow_in(aid, x1, y1, x2, y2, t, col=INK, sw=10, n=10):
    left, right = min(x1, x2) - 40, max(x1, x2) + 40
    if x2 >= x1:
        frm = f"inset(0% {100 * (W - x1) / W:.2f}% 0% {100 * left / W:.2f}%)"
    else:
        frm = f"inset(0% {100 * (W - right) / W:.2f}% 0% {100 * x1 / W:.2f}%)"
    if abs(x2 - x1) < 60:
        frm = f"inset({100 * min(y1, y2) / H:.2f}% 0% {100 * (H - min(y1, y2)) / H:.2f}% 0%)"
    tw(f"#{aid}", {"clipPath": frm}, {"clipPath": "inset(0% 0% 0% 0%)"}, t, 0.45, f"steps({n})")
    return svg(arrow_svg(x1, y1, x2, y2, col, sw, dash=True), aid)


def ya_button(bid, x, y, d=300):
    return div(bid, x, y, "YA", "ya", f"width:{d}px;height:{d}px;font-size:{int(d * 0.4)}px;line-height:{d - 24}px")


def doc(x, y, rot):
    return (f'<g transform="rotate({rot} {x + 80} {y + 100})"><rect x="{x}" y="{y}" width="160" height="200" rx="14" fill="#fff" stroke="{INK}" stroke-width="7"/>'
            + "".join(f'<line x1="{x + 26}" y1="{y + 44 + k * 34}" x2="{x + 134 - (30 if k == 3 else 0)}" y2="{y + 44 + k * 34}" stroke="{GREY}" stroke-width="9" stroke-linecap="round"/>' for k in range(4))
            + "</g>")


# ================================================================== panel layout (snake, 3 rows)
DX, DY = 2200, 1400
PX = {"p1": (0, 0), "p2": (DX, 0), "p3": (2 * DX, 0), "p4": (3 * DX, 0),
      "p5": (3 * DX, DY), "p6": (2 * DX, DY), "p7": (DX, DY), "p8": (0, DY),
      "p9": (0, 2 * DY), "p10": (DX, 2 * DY), "p11": (2 * DX, 2 * DY)}

# ---------------------------------------------------------------- P1 hook
p1 = (div("p1-h", 110, 80, "Keputusan <b>buruk</b>..", "hd", "font-size:86px;white-space:nowrap")
      + svg(f'<g id="p1-d0">{doc(120, 250, -8)}</g><g id="p1-d1">{doc(190, 230, 4)}</g><g id="p1-d2">{doc(150, 270, 12)}</g>', "p1-docs")
      + div("p1-ki", 430, 260, "kurang informasi?", "lab", f"font-size:42px;background:{DIM}")
      + svg(strike("p1-kx", 420, 840, 305, w(1, "informasi", 2) - 0.1), "p1-kxs")
      + div("p1-ia", 430, 380, "informasinya <b>ada</b>", "tag", "font-size:34px")
      + div("p1-qm", 110, 500, icon("question", 150), "", "")
      + div("p1-kp", 280, 540, "yang kurang.. <b>pertanyaannya</b>", "lab", f"font-size:40px;background:{YELLOW}")
      + div("p1-ct", 110, 700, "bisnis.. karier.. keluarga.. <b>uang</b>", "tag", "font-size:36px")
      + div("p1-td", 110, 820, "Tanya ini <b>dulu</b>..", "hd", "font-size:118px;white-space:nowrap")
      + divider_v("p1-dv", 1010, w(1, "kita", 2) - 0.3)
      + vstack("p1-v", COL2 + 20, 110, [("p1-v0", "buru-buru <b>bilang ya</b>", w(1, "bilang"), PAPER),
                                        ("p1-v1", "buru-buru <b>mulai</b>", w(1, "mulai"), PAPER),
                                        ("p1-v2", "buru-buru <b>ninggalin</b>", w(1, "ninggalin"), PAPER)], gap=22, width=560, size=38)
      + ya_button("p1-ya", 1420, 440, 290)
      + div("p1-hand", 1490, 840, icon("point-up", 150), "", ""))
type_in("#p1-h", w(1, "banyak"))
for k in range(3):
    drop(f"#p1-d{k}", w(1, "kurang") - 0.2 + k * 0.12)
sfx(w(1, "kurang") - 0.2, "pop.mp3", 0.2)
type_in("#p1-ki", w(1, "kurang") + 0.1, box=True)
type_in("#p1-ia", w(1, "informasi", 2) + 0.2, box=True)
pop("#p1-qm", w(1, "kurang", 2), 0.45, 2.4); key(w(1, "kurang", 2))
type_in("#p1-kp", w(1, "pertanyaan"), box=True)
pop("#p1-ya", w(1, "bilang") + 0.2, 0.45, 2.2); sfx(w(1, "bilang") + 0.2, "pop.mp3", 0.2)
tw("#p1-hand", {"opacity": 0, "y": 160}, {"opacity": 1, "y": 0}, w(1, "mulai"), 0.5)
to("#p1-hand", {"y": -110}, w(1, "ninggalin"), 0.6, "power1.in")
to("#p1-hand", {"y": 40}, w(1, "tanpa"), 0.25, "back.out(3)")
sfx(w(1, "tanpa"), "error.mp3", 0.1)
wiggle("#p1-hand", w(1, "tanpa") + 0.2, 6, 3)
type_in("#p1-ct", w(1, "soal"), box=True)
type_in("#p1-td", w(1, "coba"))
wiggle("#p1-qm", w(1, "penting"), 8, 3); key(w(1, "penting"))
panel("p1", *PX["p1"], p1)

# ---------------------------------------------------------------- P2 WHY
crowd = "".join(f'<g id="p2-c{k}">{person(190 + k * 105, 440, 0.3, GREY)}</g>' for k in range(4))
p2 = (qhead("p2", 1, "WHY", "Sebenarnya lagi <b>ngejar apa</b>?", w(2, "pertama"), w(2, "sebenarnya"))
      + svg(f'<g id="p2-crowd">{crowd}<g id="p2-me">{person(120, 480, 0.3, ORANGE)}</g></g>', "p2-cs")
      + arrow_in("p2-ar", 640, 470, 920, 470, w(2, "orang"))
      + div("p2-ik", 660, 360, "ikut orang lain", "tag", "font-size:28px")
      + div("p2-bb", 110, 590, f"{ico('suitcase')}bikin <b>bisnis</b>..", "lab", f"font-size:44px;background:{PAPER}")
      + div("p2-o0", 170, 710, "pengen bangun <b>perusahaan</b>", "lab", f"font-size:38px;background:{SOFTGREEN}")
      + div("p2-or", 170, 806, "atau", "tag", "font-size:28px;padding:6px 18px")
      + div("p2-o1", 170, 876, "lihat teman <b>sukses</b>", "lab", f"font-size:38px;background:{SOFTRED}")
      + divider_v("p2-dv", 1010, w(2, "coba") - 0.3, 230)
      + div("p2-jj", COL2, 250, "coba <b>jujur</b>..", "tag", "font-size:34px")
      + vstack("p2-v", COL2, 350, [("p2-v0", "kebutuhan", w(2, "kebutuhan"), PAPER),
                                   ("p2-v1", "keinginan", w(2, "keinginan"), PAPER),
                                   ("p2-v2", "atau cuma <b>gengsi</b>?", w(2, "gengsi"), YELLOW)], gap=16, width=600, size=40)
      + div("p2-tj", COL2, 700, "tujuan", "lab", f"font-size:42px;background:{SOFTGREEN}")
      + div("p2-tk", COL2, 820, "takut <b>ketinggalan</b>", "lab", f"font-size:36px;background:{SOFTRED}")
      + rc("p2", 1, "WHY", "alasannya", w(2, "takut") + 0.3))
for k in range(4):
    pop(f"#p2-c{k}", w(2, "banyak") + k * 0.1, 0.35, 2)
pop("#p2-me", w(2, "ngelakuinnya"), 0.35, 2); key(w(2, "ngelakuinnya"))
JS.append(f'tl.to("#p2-crowd", {{"x": 70, "duration": {round(2.2 * ANIM, 3)}, "ease": "none"}}, {w(2, "orang")});')
type_in("#p2-ik", w(2, "orang") + 0.3, box=True, sound=False)
type_in("#p2-bb", w(2, "bikin"), box=True)
pop("#p2-o0", w(2, "memang"), 0.4, 2); key(w(2, "memang"))
fade("#p2-or", w(2, "atau"), 0.2)
pop("#p2-o1", w(2, "teman"), 0.4, 2); key(w(2, "teman"))
type_in("#p2-jj", w(2, "jujur") - 0.2, box=True)
wiggle("#p2-v2", w(2, "gengsi") + 0.4, 3, 5)
pop("#p2-tj", w(2, "tujuan"), 0.4, 2); key(w(2, "tujuan"))
pop("#p2-tk", w(2, "takut"), 0.4, 2); key(w(2, "takut"))
panel("p2", *PX["p2"], p2)

# ---------------------------------------------------------------- P3 COST
GOT = [("p3-g0", f"{ico('suitcase', 44)}proyek <b>besar</b>", w(3, "proyek")),
       ("p3-g1", f"{ico('coin', 44)}uang <b>lebih</b>", w(3, "uangnya"))]
PAY = [("p3-p0", f"{ico('clock', 44)}waktu", w(3, "waktu")),
       ("p3-p1", f"{ico('fire', 44)}tenaga", w(3, "tenaga")),
       ("p3-p2", f"{ico('coin', 44)}uang", w(3, "uang")),
       ("p3-p3", f"{ico('cross', 44)}kesempatan <b>lain</b>", w(3, "hal-hal")),
       ("p3-p4", f"{ico('home', 44)}waktu <b>keluarga</b>", w(3, "keluarga"))]
got = "".join(f'<div id="{i}" class="ri">{h}</div>' for i, h, _ in GOT)
pay = "".join(f'<div id="{i}" class="ri{" hot" if i == "p3-p4" else ""}">{h}</div>' for i, h, _ in PAY)
p3 = (qhead("p3", 2, "COST", "Apa yang musti <b>dikorbankan</b>?", w(3, "kedua"), w(3, "apa"))
      + div("p3-hg", 110, 325, "tiap keputusan ada <b>harganya</b>", "tag", "font-size:34px")
      + div("p3-st", 110, 420, f'<div class="sh">STRUK KEPUTUSAN</div><div class="cols"><div class="col"><div class="colh">didapat</div>{got}</div>'
            f'<div class="col pay"><div class="colh">dibayar</div>{pay}</div></div>', "struk", "width:840px")
      + div("p3-sp", 1300, 330, "sepadan?", "stamp", f"font-size:62px;color:{RUST};border-color:{RUST}")
      + div("p3-a", 1020, 520, "apa yang bakal <b>didapat</b>", "hq", "width:800px;font-size:46px")
      + div("p3-b", 1020, 680, "apa yang harus <b>dibayar</b>", "hq", f"width:800px;font-size:54px;background:{YELLOW}")
      + rc("p3", 2, "COST", "harganya", w(3, "pikirin") + 0.6))
type_in("#p3-hg", w(3, "tiap"), box=True)
fade("#p3-st", w(3, "bahkan"), 0.3); sfx(w(3, "bahkan"), "click.mp3", 0.3)
for i, _, t in GOT + PAY:
    pop(f"#{i}", t, 0.35, 2); key(t)
JS.append(f'tl.to("#p3-p4", {{"scale": 1.06, "duration": 0.18, "yoyo": true, "repeat": 3, "ease": "sine.inOut"}}, {w(3, "keluarga") + 0.4});')
stamp("#p3-sp", w(3, "sepadan"), -6); key(w(3, "sepadan"))
type_in("#p3-a", w(3, "jangan"), box=True)
type_in("#p3-b", w(3, "pikirin"), box=True)
sfx(w(3, "dibayar", 2), "ui-action-complete.mp3", 0.2)
panel("p3", *PX["p3"], p3)

# ---------------------------------------------------------------- P4 RISK
p4 = (qhead("p4", 3, "RISK", "Apa akibat <b>terburuknya</b>?", w(4, "ketiga"), w(4, "apa"))
      + div("p4-un", 110, 350, f"{ico('trend-up', 46)}untung", "lab", f"font-size:44px;background:{SOFTGREEN}")
      + div("p4-rs", 490, 350, f"{ico('caution', 46)}risiko", "lab", f"font-size:44px;background:{SOFTRED}")
      + vstack("p4-v", 110, 500, [("p4-v0", f"{ico('shield', 46)}masih bisa <b>bertahan</b>?", w(4, "kalo"), PAPER),
                                  ("p4-v1", f"{ico('sync', 46)}bisa <b>diperbaiki</b>?", w(4, "kerusakannya"), PAPER),
                                  ("p4-v2", f"{ico('user', 46)}siap <b>nanggung</b>?", w(4, "siap"), PAPER)], gap=20, width=860, size=42)
      + divider_v("p4-dv", 1010, w(4, "karena") - 0.3, 230)
      + div("p4-sb", COL2, 260, "ngga semua risiko <b>sama beratnya</b>", "tag", "font-size:34px")
      + div("p4-k0", COL2, 400, f'{icon("trend-down", 120)}<div class="ct">rugi <b>sebulan</b></div>', "card", "width:340px")
      + div("p4-k1", 1500, 400, f'{icon("home", 120)}<div class="ct">rumah <b>disita</b></div>', "card", f"width:340px;background:{SOFTRED}")
      + div("p4-bd", 1414, 460, "≠", "hd", "font-size:110px")
      + div("p4-ds", 1520, 680, "DISITA", "stamp", f"font-size:52px;color:{RED};border-color:{RED}")
      + rc("p4", 3, "RISK", "terburuknya", w(4, "karena") + 0.8))
pop("#p4-un", w(4, "ngitung"), 0.4, 2); key(w(4, "ngitung"))
JS.append(f'tl.to("#p4-un", {{"scale": 1.08, "duration": 0.18, "yoyo": true, "repeat": 1}}, {w(4, "untungnya")});')
pop("#p4-rs", w(4, "risikonya"), 0.4, 2); sfx(w(4, "risikonya"), "error.mp3", 0.1)
type_in("#p4-sb", w(4, "karena"), box=True)
pop("#p4-k0", w(4, "rugi"), 0.4, 2); key(w(4, "rugi"))
pop("#p4-bd", w(4, "beda"), 0.35, 2); key(w(4, "beda"))
pop("#p4-k1", w(4, "rumah"), 0.4, 2); key(w(4, "rumah"))
stamp("#p4-ds", w(4, "disita"), -8); sfx(w(4, "disita"), "error.mp3", 0.12)
panel("p4", *PX["p4"], p4)

# ---------------------------------------------------------------- P5 TIME
BASE = 900
BX = [(170, 40, GREEN, "hari"), (530, 130, ORANGE, "setahun"), (880, 250, RED, "lima")]
bars = "".join(f'<rect id="p5-b{k}" x="{x - 45}" y="{BASE - h}" width="90" height="{h}" rx="12" fill="{c}" stroke="{INK}" stroke-width="7"/>' for k, (x, h, c, _) in enumerate(BX))
dots = "".join(f'<circle id="p5-d{k}" cx="{x}" cy="{BASE}" r="20" fill="{INK}"/>' for k, (x, *_r) in enumerate(BX))
p5 = (qhead("p5", 4, "TIME", "Dampaknya <b>jangka panjang</b>?", w(5, "keempat"), w(5, "gimana"))
      + div("p5-en", 110, 330, "enak <b>hari ini</b>.. nyusahin <b>di belakang</b>", "tag", "font-size:34px")
      + div("p5-ci", 110, 430, f"{ico('shopping-cart', 50)}cicilan <b>gaya hidup</b>", "lab", f"font-size:44px;background:{YELLOW}")
      + div("p5-e1", 110, 550, "enak <b>sebulan</b>", "lab", f"font-size:38px;background:{SOFTGREEN}")
      + div("p5-e2", 450, 550, "berat <b>bertahun-tahun</b>", "lab", f"font-size:38px;background:{SOFTRED}")
      + svg(pline([(120, BASE), (970, BASE)], INK, 9, "p5-tl") + bars + dots, "p5-ts")
      + div("p5-l0", 105, BASE + 28, "hari ini", "tag", "font-size:28px")
      + div("p5-l1", 465, BASE + 28, "1 tahun", "tag", "font-size:28px")
      + div("p5-l2", 815, BASE + 28, "5 tahun", "tag", "font-size:28px")
      + divider_v("p5-dv", 1010, w(5, "keputusan", 2) - 0.3, 230)
      + div("p5-mk", COL2, 260, "makin dekat ke..", "tag", "font-size:32px")
      + div("p5-h0", COL2, 360, f"{ico('home', 48)}hidup yang <b>pengen dibangun</b>", "lab", f"font-size:40px;background:{SOFTGREEN}")
      + div("p5-or", COL2, 500, "atau cuma nuker masa depan sama..", "tag", "font-size:30px")
      + div("p5-h1", COL2, 590, f"{ico('sofa', 48)}kenyamanan <b>sesaat</b>", "lab", f"font-size:40px;background:{SOFTRED}")
      + rc("p5", 4, "TIME", "1 tahun.. 5 tahun", w(5, "atau")))
type_in("#p5-en", w(5, "banyak"), box=True)
type_in("#p5-ci", w(5, "cicilan"), box=True)
pop("#p5-e1", w(5, "enak", 2), 0.4, 2); key(w(5, "enak", 2))
pop("#p5-e2", w(5, "beratnya"), 0.4, 2); sfx(w(5, "beratnya"), "error.mp3", 0.1)
draw("p5-tl", w(5, "coba") - 0.1, 0.9)
for k, (x, h, c, word) in enumerate(BX):
    t = w(5, word) if word != "hari" else w(5, "coba") + 0.2
    pop(f"#p5-d{k}", t, 0.3, 2.4)
    grow_y(f"#p5-b{k}", t + 0.1, 0.5); key(t)
    type_in(f"#p5-l{k}", t + 0.1, box=True, sound=False)
type_in("#p5-mk", w(5, "ngedeketin"), box=True, sound=False)
pop("#p5-h0", w(5, "hidup", 2), 0.4, 2); key(w(5, "hidup", 2))
type_in("#p5-or", w(5, "atau"), box=True, sound=False)
pop("#p5-h1", w(5, "kenyamanan"), 0.4, 2); key(w(5, "kenyamanan"))
panel("p5", *PX["p5"], p5)

# ---------------------------------------------------------------- P6 trap 1: emotion dressed as logic
p6 = (div("p6-sb", 110, 80, "sebelum pertanyaan terakhir..", "tag", "font-size:34px")
      + div("p6-h", 110, 170, "3 hal bikin <b>meleset</b>", "hd", "font-size:84px;white-space:nowrap")
      + vstack("p6-v", 110, 300, [("p6-s0", "1 &nbsp;emosi", w(6, "tiga"), PAPER),
                                  ("p6-s1", "2 &nbsp;bisa dibatalin?", w(6, "tiga") + 0.2, PAPER),
                                  ("p6-s2", "3 &nbsp;kalo diam?", w(6, "tiga") + 0.4, PAPER)], gap=14, width=600, size=36)
      + div("p6-em", 110, 680, f"{ico('fire', 60)}EMOSI", "lab", f"font-size:60px;background:{SOFTRED};color:{RED}")
      + div("p6-lg", 140, 660, f"{ico('bulb', 60)}logika", "lab", f"font-size:60px;background:#d6e4f5")
      + div("p6-ny", 580, 710, "jago <b>nyamar</b>", "tag", "font-size:32px")
      + divider_v("p6-dv0", 1010, w(6, "resign") - 0.4)
      + vstack("p6-c", COL2, 90, [("p6-c0", "resign karena <b>kesel</b>", w(6, "resign"), PAPER),
                                  ("p6-c1", "belanja karena <b>stres</b>", w(6, "belanja"), PAPER),
                                  ("p6-c2", "putus karena <b>sekali bertengkar</b>", w(6, "mutusin"), PAPER)], gap=16, width=800, size=40)
      + divider_h("p6-dv", 420, w(6, "coba") - 0.3, COL2, 1820)
      + div("p6-mn", COL2, 470, icon("night", 110), "", "")
      + div("p6-sn", COL2, 470, icon("sun", 110), "", "")
      + div("p6-bs", COL2 + 150, 490, "masih masuk akal <b>besok</b>?", "lab", f"font-size:40px;background:{YELLOW}")
      + div("p6-mm", COL2, 680, "memutuskan", "lab", f"font-size:46px;background:{SOFTGREEN}")
      + div("p6-at", 1428, 698, "atau", "tag", "font-size:30px")
      + div("p6-br", 1555, 680, "bereaksi", "lab", f"font-size:46px;background:{SOFTRED}"))
type_in("#p6-sb", w(6, "sebelum"), box=True, sound=False)
type_in("#p6-h", w(6, "tiga"))
JS.append(f'tl.to(["#p6-s1", "#p6-s2"], {{"opacity": 0.4, "duration": 0.2}}, {w(6, "pertama")});')
JS.append(f'tl.to("#p6-s0", {{"backgroundColor": "{YELLOW}", "scale": 1.06, "duration": 0.2}}, {w(6, "pertama")});')
key(w(6, "pertama"))
pop("#p6-em", w(6, "emosi"), 0.45, 2.2); key(w(6, "emosi"))
tw("#p6-lg", {"opacity": 0, "y": -120, "rotation": -6}, {"opacity": 1, "y": 0, "rotation": -3}, w(6, "nyamar"), 0.4, "back.out(2)")
sfx(w(6, "nyamar"), "pop.mp3", 0.2)
type_in("#p6-ny", w(6, "nyamar") + 0.3, box=True, sound=False)
to("#p6-lg", {"y": 160, "opacity": 0, "rotation": 14}, w(6, "resign") - 0.3, 0.4, "power2.in")
pop("#p6-mn", w(6, "dipikirin"), 0.4, 2)
to("#p6-mn", {"opacity": 0, "y": 60}, w(6, "besok"), 0.3)
tw("#p6-sn", {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0}, w(6, "besok"), 0.4)
type_in("#p6-bs", w(6, "masih"), box=True)
pop("#p6-mm", w(6, "memutuskan"), 0.4, 2); key(w(6, "memutuskan"))
fade("#p6-at", w(6, "atau"), 0.2)
pop("#p6-br", w(6, "bereaksi"), 0.4, 2); sfx(w(6, "bereaksi"), "error.mp3", 0.1)
panel("p6", *PX["p6"], p6)

# ---------------------------------------------------------------- P7 trap 2: can it be undone?
p7 = (num("p7-n", 2, 110, 80, w(7, "kedua"), ORANGE)
      + div("p7-h", 270, 90, "Bisa <b>dibatalin</b>?", "hd", "font-size:80px;white-space:nowrap")
      + div("p7-ns", 110, 240, "ngga semua keputusan <b>diperlakukan sama</b>", "tag", "font-size:32px")
      + svg(f'<g id="p7-d0"><rect x="110" y="340" width="330" height="340" rx="26" fill="{SOFTGREEN}" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="195" y="420" width="160" height="260" rx="12" fill="#fff" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="330" cy="560" r="12" fill="{INK}"/></g>'
            f'<g id="p7-d1"><rect x="520" y="340" width="330" height="340" rx="26" fill="{DIM}" stroke="{INK}" stroke-width="8"/>'
            f'<rect x="570" y="390" width="230" height="240" rx="20" fill="{GREY}" stroke="{INK}" stroke-width="8"/>'
            f'<circle cx="685" cy="510" r="58" fill="#fff" stroke="{INK}" stroke-width="8"/>'
            + "".join(f'<line x1="685" y1="510" x2="{685 + 48 * math.cos(a):.0f}" y2="{510 + 48 * math.sin(a):.0f}" stroke="{INK}" stroke-width="7"/>' for a in (0, 2.1, 4.2))
            + "</g>", "p7-ds")
      + div("p7-i0", 230, 460, icon("sync", 90), "", "")
      + div("p7-l0", 110, 720, "gampang <b>diubah</b>", "lab", "font-size:38px")
      + div("p7-t0", 110, 830, "ambil <b>cepat</b>", "tag", "font-size:32px")
      + div("p7-l1", 520, 720, "<b>permanen</b>", "lab", "font-size:38px")
      + div("p7-t1", 520, 830, "<b>pelan-pelan</b>", "tag", "font-size:32px")
      + divider_v("p7-dv", 950, w(7, "dan") - 0.3)
      + div("p7-ck", 1000, 150, "coba <b>kecil</b> dulu", "hd", "font-size:72px;white-space:nowrap")
      + div("p7-a0", 1000, 330, f"{ico('shop', 46)}cabang restoran", "lab", f"font-size:38px;background:{DIM}")
      + arrow_in("p7-r0", 1450, 375, 1515, 375, w(7, "coba") + 0.1, RUST, 9, 5)
      + div("p7-b0", 1535, 330, "pop-up store", "lab", f"font-size:38px;background:{YELLOW}")
      + div("p7-a1", 1000, 500, f"{ico('user', 46)}10 karyawan", "lab", f"font-size:38px;background:{DIM}")
      + arrow_in("p7-r1", 1450, 545, 1515, 545, w(7, "coba", 2) + 0.1, RUST, 9, 5)
      + div("p7-b1", 1535, 500, "1–2 dulu", "lab", f"font-size:38px;background:{YELLOW}"))
type_in("#p7-h", w(7, "keputusan"))
type_in("#p7-ns", w(7, "ngga", 2), box=True)
pop("#p7-d0", w(7, "gampang"), 0.4, 1.8); pop("#p7-i0", w(7, "gampang") + 0.1, 0.4, 2)
type_in("#p7-l0", w(7, "gampang"), box=True, sound=False); key(w(7, "gampang"))
JS.append(f'tl.to("#p7-i0", {{"rotation": 360, "duration": 0.8, "ease": "power2.inOut"}}, {w(7, "ambil")});')
type_in("#p7-t0", w(7, "ambil"), box=True)
pop("#p7-d1", w(7, "permanen"), 0.4, 1.8)
type_in("#p7-l1", w(7, "permanen"), box=True, sound=False); key(w(7, "permanen"))
type_in("#p7-t1", w(7, "pelan"), box=True)
type_in("#p7-ck", w(7, "dicoba"))
pop("#p7-a0", w(7, "cabang"), 0.4, 2); key(w(7, "cabang"))
pop("#p7-b0", w(7, "pop"), 0.4, 2); key(w(7, "pop"))
to("#p7-a0", {"opacity": 0.45}, w(7, "pop"), 0.3)
pop("#p7-a1", w(7, "rekrut"), 0.4, 2); key(w(7, "rekrut"))
pop("#p7-b1", w(7, "satu"), 0.4, 2); key(w(7, "satu"))
to("#p7-a1", {"opacity": 0.45}, w(7, "satu"), 0.3)
panel("p7", *PX["p7"], p7)

# ---------------------------------------------------------------- P8 trap 3: what if we do nothing?
BALL = (1650, 770)
p8 = (num("p8-n", 3, 110, 80, w(8, "ketiga"), ORANGE)
      + div("p8-h", 270, 90, "Kalo <b>diam</b>?", "hd", "font-size:90px;white-space:nowrap")
      + div("p8-nm", 110, 240, "ngga memutuskan <b>apa-apa</b>", "tag", "font-size:32px")
      + div("p8-so", 110, 330, icon("sofa", 300), "", "")
      + svg(f'<g id="p8-me">{person(260, 380, 0.42, BLUE)}</g>', "p8-ms")
      + div("p8-am", 450, 350, "aman?", "lab", f"font-size:48px;background:{SOFTGREEN}")
      + div("p8-ck", 760, 320, icon("clock", 170), "", "")
      + div("p8-ak", 450, 510, "diam juga ada <b>akibatnya</b>", "tag", "font-size:32px")
      + divider_v("p8-dv", 1010, w(8, "peluang") - 0.3)
      + div("p8-pl", COL2, 90, f"{ico('rocket', 50)}peluang", "lab", f"font-size:46px;background:{YELLOW}")
      + div("p8-mo", COL2, 210, "kehilangan <b>momentum</b>", "tag", "font-size:32px")
      + div("p8-mk", COL2, 360, f"{ico('home', 50)}masalah keluarga", "lab", "font-size:42px")
      + div("p8-mb", COL2, 480, "ngga dibicarain.. <b>makin besar</b>", "tag", "font-size:32px")
      + svg(f'<circle id="p8-ball" cx="{BALL[0]}" cy="{BALL[1]}" r="130" fill="#fff" stroke="{INK}" stroke-width="8"/>', "p8-bs")
      + divider_h("p8-dv2", 670, w(8, "kita", 3) - 0.3, 90, 950)
      + div("p8-wt", 110, 720, f"{ico('clock', 48)}nunggu waktu yang <b>tepat</b>", "lab", f"font-size:40px;background:{SOFTGREEN}")
      + div("p8-at", 110, 860, "atau sebenarnya..", "tag", "font-size:30px")
      + div("p8-tk", 440, 840, "cuma takut", "stamp", f"font-size:66px;color:{RED};border-color:{RED}"))
type_in("#p8-h", w(8, "apa"))
type_in("#p8-nm", w(8, "ngga"), box=True)
pop("#p8-so", w(8, "kita", 2), 0.4, 2); fade("#p8-me", w(8, "kita", 2) + 0.2, 0.3)
pop("#p8-am", w(8, "aman"), 0.4, 2); key(w(8, "aman"))
pop("#p8-ck", w(8, "padahal"), 0.4, 2)
JS.append(f'tl.to("#p8-ck", {{"rotation": 720, "duration": 2.2, "ease": "none"}}, {w(8, "padahal") + 0.3});')
sfx(w(8, "padahal"), "ping.mp3", 0.16)
type_in("#p8-ak", w(8, "diam", 2), box=True)
pop("#p8-pl", w(8, "peluang"), 0.4, 2); key(w(8, "peluang"))
to("#p8-pl", {"x": 900, "opacity": 0}, w(8, "kehilangan"), 0.9, "power2.in")
sfx(w(8, "kehilangan"), "whoosh-short.mp3", 0.2)
type_in("#p8-mo", w(8, "kehilangan"), box=True, sound=False)
pop("#p8-mk", w(8, "masalah"), 0.4, 2); key(w(8, "masalah"))
tw("#p8-ball", {"scale": 0.15, "transformOrigin": "50% 50%", "svgOrigin": f"{BALL[0]} {BALL[1]}"}, {"scale": 1}, w(8, "dibicarain"), 1.4, "power2.in")
type_in("#p8-mb", w(8, "makin"), box=True)
pop("#p8-wt", w(8, "nunggu"), 0.4, 2); key(w(8, "nunggu"))
type_in("#p8-at", w(8, "atau"), box=True, sound=False)
stamp("#p8-tk", w(8, "takut"), -6); key(w(8, "takut"))
panel("p8", *PX["p8"], p8)

# ---------------------------------------------------------------- P9 VALUE
p9 = (qhead("p9", 5, "VALUE", "Sesuai <b>prinsip hidup</b>?", w(9, "pertanyaan"), w(9, "keputusan"), 76)
      + div("p9-pp", 110, 360, "yang <b>paling penting</b>", "tag", "font-size:34px")
      + div("p9-cp", 790, 350, icon("navigation", 170), "", "")
      + vstack("p9-v", 110, 540, [("p9-v0", f"{ico('user', 46)}masih <b>hormat</b> sama diri sendiri?", w(9, "setelah"), PAPER),
                                  ("p9-v1", f"{ico('home', 46)}rela kalo <b>keluarga tahu</b>?", w(9, "kalo"), PAPER),
                                  ("p9-v2", f"{ico('star', 46)}<b>bangga</b> sama caranya?", w(9, "bangga"), PAPER)], gap=20, width=880, size=40)
      + divider_v("p9-dv", 1010, w(9, "karena") - 0.3, 230)
      + div("p9-cn", COL2, 330, icon("coin", 120), "", "")
      + div("p9-c2", COL2 + 70, 360, icon("coin", 120), "", "")
      + div("p9-a", COL2 + 240, 330, "ngga semua yang <b>menguntungkan</b>..", "hd", "font-size:48px;width:560px")
      + div("p9-b", COL2 + 20, 560, "layak dilakuin", "stamp", f"font-size:80px;color:{RUST};border-color:{RUST}")
      + rc("p9", 5, "VALUE", "prinsip hidup", w(9, "karena")))
type_in("#p9-pp", w(9, "paling"), box=True)
tw("#p9-cp", {"opacity": 0, "rotation": -160}, {"opacity": 1, "rotation": 0}, w(9, "prinsip"), 1.0, "elastic.out(1, 0.5)")
sfx(w(9, "prinsip"), "chime.mp3", 0.18)
pop("#p9-cn", w(9, "menguntungkan") - 0.2, 0.35, 2); pop("#p9-c2", w(9, "menguntungkan"), 0.35, 2)
sfx(w(9, "menguntungkan") - 0.2, "cha-ching-cut.mp3", 0.14)
type_in("#p9-a", w(9, "ngga", 5))
stamp("#p9-b", w(9, "layak"), -5); key(w(9, "layak"))
wiggle("#p9-cp", w(9, "ngehormatin"), 10, 3)
panel("p9", *PX["p9"], p9)

# ---------------------------------------------------------------- P10 recap: the full receipt, then YA
RECAP = [("WHY", "kenapa mau ngelakuin ini?", w(10, "kenapa")),
         ("COST", "apa yang dikorbankan?", w(10, "apa")),
         ("RISK", "akibat terburuknya?", w(10, "akibat")),
         ("TIME", "dampak jangka panjang?", w(10, "gimana")),
         ("VALUE", "sesuai prinsip hidup?", w(10, "sesuai"))]
rows = "".join(f'<div id="p10-r{k}" class="ri2"><span class="rn">{k + 1:02d}</span><span class="rk">{en}</span><span class="rq">{q}</span></div>'
               for k, (en, q, _) in enumerate(RECAP))
p10 = (div("p10-h", 110, 110, "Jadi.. <b>5 pertanyaan</b>", "hd", "font-size:76px;white-space:nowrap")
       + div("p10-st", 110, 240, f'<div class="sh">STRUK KEPUTUSAN</div>{rows}<div class="sf">bayar dulu pakai pertanyaan.. baru bilang ya</div>', "struk", "width:840px;padding-top:20px;padding-bottom:44px")
       + div("p10-dp", COL2, 160, "dipakai buat <b>apa aja</b>", "tag", "font-size:34px")
       + vstack("p10-v", COL2, 270, [("p10-v0", f"{ico('suitcase', 44)}ambil proyek", w(10, "proyek"), PAPER),
                                     ("p10-v1", f"{ico('flag', 44)}pindah kerja", w(10, "pindah"), PAPER),
                                     ("p10-v2", f"{ico('coin', 44)}minjem uang", w(10, "minjem"), PAPER),
                                     ("p10-v3", f"{ico('message', 44)}ajakan teman", w(10, "ajakan"), PAPER)], gap=14, width=420, size=36)
       + ya_button("p10-ya", 1500, 310, 280)
       + div("p10-hand", 1570, 700, icon("point-up", 140), "", ""))
type_in("#p10-h", w(10, "jadi"))
fade("#p10-st", w(10, "lima") - 0.2, 0.3); sfx(w(10, "lima") - 0.2, "click.mp3", 0.3)
for k, (_, _, t) in enumerate(RECAP):
    tw(f"#p10-r{k}", {"opacity": 0, "x": -40}, {"opacity": 1, "x": 0}, t, 0.35); key(t)
    JS.append(f'tl.fromTo("#p10-r{k}", {{"backgroundColor": "{YELLOW}"}}, {{"backgroundColor": "rgba(255,255,255,0)", "duration": 1.0, "ease": "power1.out"}}, {round(t + 0.3, 3)});')
fade("#p10-st .sf", w(10, "lima", 2), 0.3)
type_in("#p10-dp", w(10, "bisa"), box=True)
pop("#p10-ya", w(10, "mau", 2), 0.45, 2.2)
tw("#p10-hand", {"opacity": 0, "y": 120}, {"opacity": 1, "y": 0}, w(10, "minjem"), 0.4)
t_ya = w(10, "bilang", 1) + 0.25
to("#p10-hand", {"y": -110}, t_ya - 0.25, 0.25, "power2.in")
JS.append(f'tl.to("#p10-ya", {{"scale": 0.9, "boxShadow": "0 4px 0 {INK}", "y": 16, "duration": 0.1, "yoyo": true, "repeat": 1}}, {round(t_ya, 3)});')
sfx(t_ya, "click.mp3", 0.4); sfx(t_ya + 0.1, "ui-action-complete.mp3", 0.24)
panel("p10", *PX["p10"], p10)

# ---------------------------------------------------------------- P11 closing
p11 = (div("p11-ms", 110, 80, "Menurut saya..", "tag", "font-size:38px")
       + div("p11-h", 110, 170, "Hidup bukan soal yang <b>paling untung</b>", "hd", "font-size:66px;width:860px")
       + div("p11-k0", 110, 370, f"{ico('coin', 44)}penghasilan lebih kecil → <b>waktu keluarga</b>", "lab", "font-size:32px")
       + div("p11-k1", 110, 470, f"{ico('cross', 44)}nolak peluang besar → <b>tetap sesuai prinsip</b>", "lab", "font-size:32px")
       + div("p11-ph", 110, 620, '<img src="assets/images/vatih-foto.jpg" alt="" />', "photo")
       + div("p11-end", 480, 700, "Terima<br/>kasih.", "hd", "font-size:84px;width:500px")
       + divider_v("p11-dv", 1010, w(11, "keputusan", 2) - 0.3)
       + div("p11-a", COL2, 250, "bukan yang <b>untungnya paling besar</b>", "lab", f"font-size:36px;background:{DIM}")
       + svg(strike("p11-ax", COL2 - 10, 1745, 290, w(11, "tapi") - 0.1), "p11-axs")
       + div("p11-b", COL2, 370, "tapi yang akibatnya <b>udah dipahami</b>", "lab", "font-size:36px")
       + div("p11-c", COL2 + 20, 520, "dan siap ditanggung", "stamp", f"font-size:60px;color:{RUST};border-color:{RUST}"))
type_in("#p11-ms", w(11, "menurut"), box=True, sound=False)
type_in("#p11-h", w(11, "hidup"))
pop("#p11-k0", w(11, "penghasilan"), 0.4, 2); key(w(11, "penghasilan"))
pop("#p11-k1", w(11, "nolak"), 0.4, 2); key(w(11, "nolak"))
type_in("#p11-a", w(11, "bukan", 2), box=True)
type_in("#p11-b", w(11, "tapi") + 0.2, box=True)
stamp("#p11-c", w(11, "siap"), -4); sfx(w(11, "siap"), "ui-action-complete.mp3", 0.22)
pop("#p11-ph", w(11, "terima") - 0.3, 0.45, 1.8)
type_in("#p11-end", w(11, "terima"))
JS.append(f'tl.to("#p11-h", {{"scale": 1.04, "duration": 0.18, "yoyo": true, "repeat": 1, "transformOrigin": "0% 50%"}}, {w(11, "untung")});')
JS.append(f'tl.to("#p11-k0", {{"backgroundColor": "{SOFTGREEN}", "duration": 0.3}}, {w(11, "keluarga")});'); key(w(11, "keluarga"))
JS.append(f'tl.to("#p11-k1", {{"backgroundColor": "{SOFTGREEN}", "duration": 0.3}}, {w(11, "prinsip")});'); key(w(11, "prinsip"))
panel("p11", *PX["p11"], p11)

# ================================================================== HUD
HUD.append('<div id="hud-tag" class="rubrik">GROWTH MINDSET</div>')
pop("#hud-tag", 0.05, 0.4, 2)
to("#hud-tag", {"opacity": 0}, 2.2, 0.4, "power1.in")

# ================================================================== camera path (same beats as the Reels cut)
cam_start(fit("p1"))
go("p2", 2)
go("p3", 3)
go("p4", 4)
go("p5", 5, 1.6, -0.6, 0.6)
go("p6", 6)
go("p7", 7)
go("p8", 8)
go("p9", 9, 1.6, -0.6, 0.6)
go("p10", 10)
go("p11", 11)

# ================================================================== write
setup()
write(f"""
.num {{ width: 120px; height: 120px; border-radius: 30px; color: #fff; border: 7px solid {INK}; font: 900 80px/104px "Rubik"; text-align: center;
  box-shadow: 8px 8px 0 rgba(43,33,24,.18); }}
.ya {{ border-radius: 50%; background: {RED}; color: #fff; border: 10px solid {INK}; font-family: "Rubik"; font-weight: 900; text-align: center;
  box-shadow: 0 20px 0 {INK}; letter-spacing: .04em; }}
.struk {{ background: #fff; border: 6px solid {INK}; border-radius: 10px 10px 0 0; padding: 26px 36px 50px; box-shadow: 12px 12px 0 rgba(43,33,24,.14);
  -webkit-mask: linear-gradient(#000 0 0) top/100% calc(100% - 22px) no-repeat, conic-gradient(from -45deg at bottom, #0000, #000 1deg 90deg, #0000 91deg) bottom/44px 22px repeat-x;
  font-family: "Open Sans", sans-serif; }}
.struk .sh {{ font: 900 40px "Rubik"; letter-spacing: .18em; text-align: center; padding-bottom: 14px; border-bottom: 5px dashed {INK}; margin-bottom: 6px; }}
.struk .cols {{ display: flex; gap: 20px; }}
.struk .col {{ flex: 1; }}
.struk .col.pay {{ border-left: 5px dashed {GREY}; padding-left: 22px; }}
.struk .colh {{ font: 800 28px "Rubik"; color: {GREY}; letter-spacing: .1em; text-transform: uppercase; padding: 6px 0 4px; }}
.struk .ri {{ font: 800 34px/1.2 "Rubik"; padding: 9px 10px; border-radius: 12px; white-space: nowrap; }}
.struk .ri b {{ color: {RUST}; }}
.struk .ri.hot {{ background: {SOFTRED}; }}
.struk .ri2 {{ display: flex; align-items: baseline; gap: 22px; padding: 16px 12px; border-bottom: 4px dashed rgba(43,33,24,.25); border-radius: 10px; white-space: nowrap; }}
.struk .sf {{ font: 700 28px "Open Sans"; text-align: center; padding-top: 16px; color: {RUST}; }}
.rn {{ font: 900 34px "Rubik"; color: {GREY}; }}
.rk {{ font: 900 46px "Rubik"; color: {RUST}; min-width: 160px; }}
.rq {{ font: 700 34px "Open Sans"; }}
.rc {{ width: 800px; display: flex; align-items: baseline; gap: 20px; padding: 18px 30px 22px; background: #fff; border: 5px solid {INK};
  border-top: 5px dashed {INK}; border-radius: 0 0 14px 14px; box-shadow: 8px 8px 0 rgba(43,33,24,.12); white-space: nowrap; }}
.rc .rk {{ font-size: 40px; min-width: 130px; }}
.rc .rq {{ font-size: 32px; }}
.rc .rt {{ margin-left: auto; font: 900 44px "Rubik"; color: {GREEN}; }}
.card {{ width: 380px; height: 300px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 20px; background: #fff;
  border: 7px solid {INK}; border-radius: 30px; box-shadow: 10px 10px 0 rgba(43,33,24,.14); box-sizing: border-box; }}
.card .ct {{ font: 800 42px "Rubik"; }}
.card .ct b {{ color: {RUST}; }}
.photo {{ width: 320px; height: 320px; border-radius: 50%; overflow: hidden; border: 10px solid {INK}; box-shadow: 12px 12px 0 rgba(43,33,24,.16); }}
.photo img {{ width: 100%; height: 100%; object-fit: cover; }}
""")

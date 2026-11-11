"""Episode 08 covers.

  python tools/cover.py

-> cover.png               1080x1920, series cover (key content inside the 1080x1350 IG grid band, y 285-1635)
-> thumbnail-youtube.png   1280x720, YouTube thumbnail (the video itself is 16:9)

No name, photo or identity on the cover (series rule). Key text stays big enough to read at small thumbnail size."""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))
INK, CREAM, PAPER, RUST, YELLOW, RED = "#2b2118", "#ede3c8", "#fdf9da", "#d4560a", "#ffc83d", "#d93a26"

thumb = f"""<!doctype html>
<html><head><meta charset="utf-8" />
<style>
  @font-face {{ font-family: "Open Sans"; src: url("../assets/fonts/open-sans.woff2") format("woff2"); font-weight: 300 800; }}
  @font-face {{ font-family: "Rubik"; src: url("../assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
  html, body {{ margin: 0; width: 1280px; height: 720px; overflow: hidden; }}
  body {{ position: relative; background-color: {CREAM};
    background-image: linear-gradient(rgba(43,33,24,.07) 3px, transparent 3px), linear-gradient(90deg, rgba(43,33,24,.07) 3px, transparent 3px);
    background-size: 80px 80px; font-family: "Open Sans", sans-serif; color: {INK}; }}
  .card {{ position: absolute; background: {PAPER}; border: 6px solid {INK}; border-radius: 26px; box-shadow: 12px 12px 0 rgba(43,33,24,.15); }}
  #c1 {{ left: 820px; top: 70px; width: 380px; height: 230px; transform: rotate(5deg); }}
  #c2 {{ left: 870px; top: 360px; width: 340px; height: 210px; transform: rotate(-4deg); }}
  .ln {{ position: absolute; left: 34px; height: 18px; border-radius: 9px; background: #e3d7b4; }}
  #thread {{ position: absolute; left: 0; top: 0; }}
  #kick {{ position: absolute; left: 70px; top: 64px; padding: 8px 22px; border-radius: 12px; background: {RUST}; color: #fff; font: 900 30px "Rubik"; letter-spacing: .14em; border: 4px solid {INK}; }}
  #t1 {{ position: absolute; left: 66px; top: 150px; font: 900 92px/1 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ position: absolute; left: 62px; top: 240px; font: 900 190px/1 "Rubik"; letter-spacing: -.04em; color: {RUST}; }}
  #t3 {{ position: absolute; left: 66px; top: 430px; font: 900 96px/1 "Rubik"; letter-spacing: -.02em; }}
  #t3 b {{ color: {RED}; }}
  #pill {{ position: absolute; left: 70px; top: 572px; padding: 14px 30px 16px; border-radius: 999px; background: {YELLOW};
    border: 6px solid {INK}; font: 900 44px "Rubik"; transform: rotate(-2deg); }}
  #q {{ position: absolute; left: 930px; top: 180px; width: 250px; height: 250px; border-radius: 50%; background: {RED}; color: #fff;
    font: 900 210px/250px "Rubik"; text-align: center; border: 12px solid {INK}; transform: rotate(8deg); }}
</style></head>
<body>
  <svg id="thread" width="1280" height="720"><path d="M1010 180 C 1120 330, 940 380, 1040 470" fill="none" stroke="{RED}" stroke-width="10" stroke-dasharray="26 18" stroke-linecap="round"/></svg>
  <div class="card" id="c1"><div class="ln" style="top:40px;width:240px"></div><div class="ln" style="top:80px;width:300px"></div><div class="ln" style="top:120px;width:200px"></div></div>
  <div class="card" id="c2"><div class="ln" style="top:40px;width:200px"></div><div class="ln" style="top:80px;width:260px"></div></div>
  <div id="q">?</div>
  <div id="kick">SELANCAR</div>
  <div id="t1">Utang</div>
  <div id="t2">Rp40 T</div>
  <div id="t3">dijamin <b>saham</b></div>
  <div id="pill">kalo macet, siapa nanggung?</div>
</body></html>
"""
tall = f"""<!doctype html>
<html><head><meta charset="utf-8" />
<style>
  @font-face {{ font-family: "Open Sans"; src: url("../assets/fonts/open-sans.woff2") format("woff2"); font-weight: 300 800; }}
  @font-face {{ font-family: "Rubik"; src: url("../assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
  html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; }}
  body {{ position: relative; background-color: {CREAM};
    background-image: linear-gradient(rgba(43,33,24,.07) 3px, transparent 3px), linear-gradient(90deg, rgba(43,33,24,.07) 3px, transparent 3px);
    background-size: 90px 90px; font-family: "Open Sans", sans-serif; color: {INK}; }}
  .card {{ position: absolute; background: {PAPER}; border: 7px solid {INK}; border-radius: 30px; box-shadow: 14px 14px 0 rgba(43,33,24,.15); }}
  #c1 {{ left: 120px; top: 1060px; width: 470px; height: 280px; transform: rotate(-5deg); }}
  #c2 {{ left: 450px; top: 1170px; width: 470px; height: 260px; transform: rotate(4deg); }}
  .ln {{ position: absolute; left: 40px; height: 22px; border-radius: 11px; background: #e3d7b4; }}
  #thread {{ position: absolute; left: 0; top: 0; }}
  #kick {{ position: absolute; left: 90px; top: 330px; padding: 10px 28px; border-radius: 14px; background: {RUST}; color: #fff; font: 900 40px "Rubik"; letter-spacing: .14em; border: 5px solid {INK}; }}
  #t1 {{ position: absolute; left: 84px; top: 440px; font: 900 130px/1 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ position: absolute; left: 76px; top: 575px; font: 900 245px/1 "Rubik"; letter-spacing: -.04em; color: {RUST}; }}
  #t3 {{ position: absolute; left: 84px; top: 840px; font: 900 116px/1 "Rubik"; letter-spacing: -.02em; }}
  #t3 b {{ color: {RED}; }}
  #pill {{ position: absolute; left: 90px; top: 1515px; padding: 16px 36px 18px; border-radius: 999px; background: {YELLOW};
    border: 7px solid {INK}; font: 900 50px "Rubik"; transform: rotate(-2deg); white-space: nowrap; }}
  #q {{ position: absolute; left: 690px; top: 990px; width: 250px; height: 250px; border-radius: 50%; background: {RED}; color: #fff;
    font: 900 210px/250px "Rubik"; text-align: center; border: 12px solid {INK}; transform: rotate(8deg); }}
</style></head>
<body>
  <svg id="thread" width="1080" height="1920"><path d="M360 1230 C 480 1150, 600 1330, 760 1290" fill="none" stroke="{RED}" stroke-width="11" stroke-dasharray="28 20" stroke-linecap="round"/></svg>
  <div class="card" id="c1"><div class="ln" style="top:50px;width:300px"></div><div class="ln" style="top:100px;width:380px"></div><div class="ln" style="top:150px;width:240px"></div></div>
  <div class="card" id="c2"><div class="ln" style="top:50px;width:260px"></div><div class="ln" style="top:100px;width:360px"></div></div>
  <div id="q">?</div>
  <div id="kick">SELANCAR</div>
  <div id="t1">Utang</div>
  <div id="t2">Rp40 T</div>
  <div id="t3">dijamin <b>saham</b></div>
  <div id="pill">kalo macet, siapa nanggung?</div>
</body></html>
"""


def shoot(html, name, w, h, out):
    (ROOT / "cover").mkdir(exist_ok=True)
    src = ROOT / f"cover/{name}.html"
    src.write_text(html, encoding="utf-8")
    raw = ROOT / f"cover/{name}-raw.png"
    subprocess.run([str(CHROME), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={w + 40},{h + 200}", "--virtual-time-budget=3000", f"--screenshot={raw}", src.as_uri()], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vf", f"crop={w}:{h}:0:0", str(out)], check=True)
    print("ok", out)


shoot(tall, "cover", 1080, 1920, ROOT / "cover.png")
shoot(thumb, "thumbnail-youtube", 1280, 720, ROOT / "thumbnail-youtube.png")

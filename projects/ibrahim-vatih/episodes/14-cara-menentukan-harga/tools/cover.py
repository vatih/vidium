"""Reels cover for episode 14 -> cover.png (1080x1920).

  python tools/cover.py

Everything that matters sits inside the 1080x1350 centre band (y 285-1635), which is what the Instagram
profile grid shows; the strips above and below only show in the full-screen Reel. No name or photo (series rule)."""
import subprocess
from pathlib import Path

from board import CREAM, INK, RED, RUST, YELLOW

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))

html = f"""<!doctype html>
<html><head><meta charset="utf-8" />
<style>
  @font-face {{ font-family: "Open Sans"; src: url("../assets/fonts/open-sans.woff2") format("woff2"); font-weight: 300 800; }}
  @font-face {{ font-family: "Rubik"; src: url("../assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
  html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; }}
  body {{ position: relative; background-color: {CREAM};
    background-image: linear-gradient(rgba(43,33,24,.07) 3px, transparent 3px), linear-gradient(90deg, rgba(43,33,24,.07) 3px, transparent 3px);
    background-size: 90px 90px; font-family: "Open Sans", sans-serif; color: {INK}; }}
  div, img {{ position: absolute; }}
  #kick {{ left: 90px; top: 330px; font: 800 40px "Rubik"; letter-spacing: .22em; color: {RUST}; }}
  #t1 {{ left: 86px; top: 392px; font: 800 104px/1.02 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ left: 80px; top: 500px; font: 900 190px/1 "Rubik"; letter-spacing: -.03em; color: {RUST}; }}
  #t3 {{ left: 86px; top: 690px; font: 800 104px/1 "Rubik"; letter-spacing: -.02em; }}
  #string {{ left: 0; top: 0; }}
  #tag {{ left: 230px; top: 930px; width: 730px; height: 440px; border: 10px solid {INK}; border-radius: 40px; background: {YELLOW};
    box-shadow: 18px 18px 0 rgba(43,33,24,.18); rotate: -7deg; }}
  #tag .hole {{ left: 44px; top: 190px; width: 46px; height: 46px; border-radius: 50%; border: 9px solid {INK}; background: {CREAM}; }}
  #tag .old {{ left: 130px; top: 76px; font: 800 58px "Rubik"; color: rgba(43,33,24,.55); white-space: nowrap; }}
  #tag .x {{ left: 115px; top: 104px; width: 470px; height: 12px; background: {RED}; border-radius: 6px; rotate: -4deg; }}
  #tag .new {{ left: 130px; top: 196px; font: 900 86px/1 "Rubik"; color: {INK}; white-space: nowrap; }}
  #tag .new b {{ color: {RUST}; }}
  #tag .sub {{ left: 132px; top: 320px; font: 700 40px "Open Sans"; color: {INK}; white-space: nowrap; }}
  #db {{ left: 760px; top: 560px; width: 260px; rotate: 12deg; filter: drop-shadow(10px 12px 0 rgba(43,33,24,.18)); }}
</style></head>
<body>
  <svg id="string" width="1080" height="1920"><path d="M300 1160 C 200 1120, 160 1000, 230 900" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/></svg>
  <div id="kick">MARKETHINK</div>
  <div id="t1">Harga yang pas</div>
  <div id="t2">BUKAN</div>
  <div id="t3">dari modal.</div>
  <div id="tag"><div class="hole"></div><div class="old">modal + untung</div><div class="x"></div>
    <div class="new">rela <b>dibayar</b></div><div class="sub">oleh pembeli</div></div>
  <img id="db" src="../assets/images/st/dumbbell.png" />
</body></html>
"""
(ROOT / "cover").mkdir(exist_ok=True)
src = ROOT / "cover/cover.html"
src.write_text(html, encoding="utf-8")
out = ROOT / "cover.png"
raw = ROOT / "cover/raw.png"
subprocess.run([str(CHROME), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                "--window-size=1120,2100", "--virtual-time-budget=3000", f"--screenshot={raw}", src.as_uri()], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
# headless Chrome eats part of the window height; shoot taller, keep the top 1080x1920
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vf", "crop=1080:1920:0:0", str(out)], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf", "crop=1080:1350:0:285", str(ROOT / "cover/grid-crop.png")], check=True)
print("ok", out)

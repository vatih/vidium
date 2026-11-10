"""Reels cover for episode 06 -> cover.png (1080x1920).

  python tools/cover.py

Everything that matters sits inside the 1080x1350 centre band (y 285-1635), which is what the Instagram
profile grid shows. No name, photo or identity on the cover."""
import subprocess
from pathlib import Path

from art import CREAM, INK, PAPER, RED, RUST, YELLOW, GREEN
from art6 import note, shredder, press

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))

ill = (f'<path d="M150 1420 C 330 1260, 760 1560, 930 1380" fill="none" stroke="{INK}" stroke-width="12" stroke-dasharray="28 20" stroke-linecap="round"/>'
       + f'<circle cx="150" cy="1420" r="48" fill="{GREEN}" stroke="{INK}" stroke-width="7"/>'
       + f'<circle cx="930" cy="1380" r="48" fill="{RED}" stroke="{INK}" stroke-width="7"/>'
       + note("cv-n", 540, 1150, 2.3, rot=-7))

html = f"""<!doctype html>
<html><head><meta charset="utf-8" />
<style>
  @font-face {{ font-family: "Open Sans"; src: url("../assets/fonts/open-sans.woff2") format("woff2"); font-weight: 300 800; }}
  @font-face {{ font-family: "Rubik"; src: url("../assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
  html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; }}
  body {{ position: relative; background-color: {CREAM};
    background-image: linear-gradient(rgba(43,33,24,.07) 3px, transparent 3px), linear-gradient(90deg, rgba(43,33,24,.07) 3px, transparent 3px);
    background-size: 90px 90px; font-family: "Open Sans", sans-serif; color: {INK}; }}
  svg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
  #kick {{ position: absolute; left: 90px; top: 334px; font: 800 36px "Rubik"; letter-spacing: .14em; color: {RUST}; }}
  #t1 {{ position: absolute; left: 86px; top: 395px; font: 800 96px/1 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ position: absolute; left: 80px; top: 500px; font: 900 168px/1 "Rubik"; letter-spacing: -.03em; color: {INK}; }}
  #t3 {{ position: absolute; left: 80px; top: 668px; font: 900 168px/1 "Rubik"; letter-spacing: -.03em; color: {RUST}; }}
  #pill {{ position: absolute; left: 440px; top: 1510px; padding: 18px 34px 20px; border-radius: 999px; background: {YELLOW};
    border: 6px solid {INK}; font: 900 54px "Rubik"; transform: rotate(-3deg); }}
</style></head>
<body>
  <svg viewBox="0 0 1080 1920">{ill}</svg>
  <div id="kick">DICETAK SAMPAI DIMUSNAHKAN</div>
  <div id="t1">Perjalanan uang</div>
  <div id="t2">Rp100</div><div id="t3">RIBU.</div>
  <div id="pill">ke mana aja dia?</div>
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
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vf", "crop=1080:1920:0:0", str(out)], check=True)
print("ok", out)

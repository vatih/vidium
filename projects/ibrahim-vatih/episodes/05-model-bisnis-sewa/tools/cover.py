"""Reels cover for episode 05 -> cover.png (1080x1920).

  python tools/cover.py

Everything that matters sits inside the 1080x1350 centre band (y 285-1635), which is what the Instagram
profile grid shows. No name, photo or identity on the cover."""
import subprocess
from pathlib import Path

from art import CREAM, INK, PAPER, RED, RUST, YELLOW, arrow_down, camera

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))

ill = (camera("cv-cam", 400, 1290, 1.7)
       + f'<g transform="translate(800,1060) rotate(8)"><path d="M-150 -60 H90 L150 0 L90 60 H-150Z" fill="{PAPER}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
       f'<circle cx="90" cy="0" r="12" fill="{INK}"/><text x="-30" y="20" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="46" fill="{INK}">Rp 15 jt</text>'
       f'<path d="M-160 -14 L160 14" stroke="{RED}" stroke-width="16" stroke-linecap="round"/></g>'
       + arrow_down("cv-ad", 860, 1300, 0.9, RUST))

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
  #kick {{ position: absolute; left: 90px; top: 330px; font: 800 40px "Rubik"; letter-spacing: .22em; color: {RUST}; }}
  #t1 {{ position: absolute; left: 86px; top: 395px; font: 800 96px/1 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ position: absolute; left: 80px; top: 500px; font: 900 168px/1 "Rubik"; letter-spacing: -.03em; color: {INK}; }}
  #t3 {{ position: absolute; left: 80px; top: 668px; font: 900 168px/1 "Rubik"; letter-spacing: -.03em; color: {RUST}; }}
  #pill {{ position: absolute; left: 90px; top: 1470px; padding: 18px 34px 20px; border-radius: 999px; background: {YELLOW};
    border: 6px solid {INK}; font: 900 54px "Rubik"; transform: rotate(-3deg); }}
</style></head>
<body>
  <svg viewBox="0 0 1080 1920">{ill}</svg>
  <div id="kick">MODEL BISNIS SEWA</div>
  <div id="t1">Modalnya bukan</div>
  <div id="t2">HARGA</div><div id="t3">BARANG.</div>
  <div id="pill">tapi penyusutannya</div>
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

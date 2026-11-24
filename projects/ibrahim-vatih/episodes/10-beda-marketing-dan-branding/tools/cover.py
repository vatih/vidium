"""Reels cover for episode 10 -> cover.png (1080x1920).

  python tools/cover.py

Everything that matters sits inside the 1080x1350 centre band (y 285-1635), which is what the Instagram
profile grid shows; the strips above and below only show in the full-screen Reel. No name or photo (series rule)."""
import subprocess
from pathlib import Path

from board import CREAM, INK, RED, RUST, YELLOW, kedai, person

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))

phone = (f'<rect x="110" y="960" width="300" height="540" rx="46" fill="{INK}"/>'
         f'<rect x="132" y="1012" width="256" height="440" rx="16" fill="#fff"/>'
         f'<rect x="156" y="1040" width="208" height="220" rx="14" fill="{YELLOW}" stroke="{INK}" stroke-width="5"/>'
         f'<text x="260" y="1150" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="50" fill="{INK}">IKLAN</text>'
         f'<text x="260" y="1205" text-anchor="middle" font-family="Rubik" font-weight="800" font-size="28" fill="{RUST}">promo!</text>'
         f'<rect x="156" y="1290" width="208" height="20" rx="10" fill="#e4dccb"/><rect x="156" y="1326" width="150" height="20" rx="10" fill="#e4dccb"/>'
         f'<rect x="156" y="1384" width="208" height="50" rx="14" fill="{RUST}"/>'
         + "".join(f'<circle cx="{170 + k * 60}" cy="{905 + (k % 2) * 22}" r="34" fill="{YELLOW}" stroke="{INK}" stroke-width="6"/>'
                   f'<text x="{170 + k * 60}" y="{917 + (k % 2) * 22}" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="28" fill="{INK}">Rp</text>'
                   for k in range(4)))
cloud = (f'<ellipse cx="770" cy="1060" rx="250" ry="185" fill="#fff" stroke="{INK}" stroke-width="8"/>'
         f'<circle cx="680" cy="1292" r="16" fill="#fff" stroke="{INK}" stroke-width="6"/>'
         f'<circle cx="708" cy="1252" r="24" fill="#fff" stroke="{INK}" stroke-width="6"/>'
         + kedai("cv-k", 770, 1150, 300)
         + f'<path d="M905 940 c0 -26 40 -26 40 0 c0 -26 40 -26 40 0 c0 30 -40 50 -40 62 c0 -12 -40 -32 -40 -62 Z" fill="{RED}" stroke="{INK}" stroke-width="5"/>')
neq = f'<text x="462" y="1140" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="150" fill="{RED}">≠</text>'
ill = phone + cloud + neq + person(800, 1360, 0.95)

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
  #t1 {{ position: absolute; left: 86px; top: 392px; font: 800 104px/1.02 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ position: absolute; left: 80px; top: 612px; font: 900 154px/1 "Rubik"; letter-spacing: -.03em; color: {RUST}; }}
</style></head>
<body>
  <svg viewBox="0 0 1080 1920">{ill}</svg>
  <div id="kick">MARKETHINK</div>
  <div id="t1">Pasang iklan<br/>itu bukan</div>
  <div id="t2">BRANDING.</div>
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

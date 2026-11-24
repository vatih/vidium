"""Reels cover for episode 12 -> cover.png (1080x1920).

  python tools/cover.py

Everything that matters sits inside the 1080x1350 centre band (y 285-1635), which is what the Instagram
profile grid shows; the strips above and below only show in the full-screen Reel. No name or photo (series rule)."""
import subprocess
from pathlib import Path

from board import CREAM, GREEN, INK, ORANGE, RUST

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))

def pl(pts, c):
    return f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{c}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/>'
# left: physical cost climbs in stairs; right: digital cost spikes once, then stays flat
B = 1500
stairs = [(110, B)] + [p for k in range(5) for p in ((110 + k * 80, B - k * 70 - 0), (190 + k * 80, B - k * 70), (190 + k * 80, B - (k + 1) * 70))][1:]
digital = [(600, B), (630, B), (665, 1150), (700, B - 25), (980, B - 25)]
ill = (f'<polyline points="100,1110 100,{B + 10} 500,{B + 10}" fill="none" stroke="{INK}" stroke-width="6" opacity=".55"/>'
       + f'<polyline points="590,1110 590,{B + 10} 990,{B + 10}" fill="none" stroke="{INK}" stroke-width="6" opacity=".55"/>'
       + pl(stairs, ORANGE) + pl(digital, GREEN)
       + f'<rect x="110" y="1540" width="170" height="60" rx="16" fill="{ORANGE}"/><text x="195" y="1582" text-anchor="middle" font-family="Open Sans" font-weight="800" font-size="32" fill="#fff">fisik</text>'
       + f'<rect x="600" y="1540" width="190" height="60" rx="16" fill="{GREEN}"/><text x="695" y="1582" text-anchor="middle" font-family="Open Sans" font-weight="800" font-size="32" fill="#fff">digital</text>')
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
  #t2 {{ position: absolute; left: 80px; top: 500px; font: 900 150px/1 "Rubik"; letter-spacing: -.03em; color: {RUST}; }}
  #t3 {{ position: absolute; left: 86px; top: 660px; font: 800 104px/1 "Rubik"; letter-spacing: -.02em; }}
  #kb {{ position: absolute; left: 80px; top: 800px; width: 260px; rotate: -7deg; filter: drop-shadow(10px 12px 0 rgba(43,33,24,.18)); }}
  #lp {{ position: absolute; left: 560px; top: 830px; width: 440px; rotate: 4deg; filter: drop-shadow(10px 12px 0 rgba(43,33,24,.18)); }}
</style></head>
<body>
  <svg viewBox="0 0 1080 1920">{ill}</svg>
  <div id="kick">BEDAH STRATEGI</div>
  <div id="t1">Sekali bikin,</div>
  <div id="t2">DIJUAL</div>
  <div id="t3">berkali-kali.</div>
  <img id="kb" src="../assets/images/st/cakebox.png" /><img id="lp" src="../assets/images/st/laptop.png" />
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

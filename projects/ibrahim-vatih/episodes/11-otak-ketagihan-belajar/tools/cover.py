"""Reels cover for episode 11 -> cover.png (1080x1920).

  python tools/cover.py

Everything that matters sits inside the 1080x1350 centre band (y 285-1635), which is what the Instagram
profile grid shows; the strips above and below only show in the full-screen Reel. No name or photo (series rule)."""
import subprocess
from pathlib import Path

from board import CREAM, GREEN, INK, RED, RUST

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))

SB = 1150
scroll = [(120, SB)] + [p for k in range(5) for p in ((150 + k * 60, 960 + (k % 2) * 30), (180 + k * 60, SB - 40))] + [(470, 1330), (540, 1300)]
learn = [(580, 1330), (660, 1290), (740, 1250), (820, 1190), (900, 1120), (960, 1060)]
def pl(pts, c):
    return f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{c}" stroke-width="16" stroke-linejoin="round" stroke-linecap="round"/>'
ill = (f'<line x1="100" y1="{SB}" x2="990" y2="{SB}" stroke="{INK}" stroke-width="6" stroke-dasharray="22 16" opacity=".5"/>'
       + pl(scroll, RED) + pl(learn, GREEN)
       + f'<rect x="120" y="1390" width="200" height="64" rx="16" fill="{RED}"/><text x="220" y="1434" text-anchor="middle" font-family="Open Sans" font-weight="800" font-size="34" fill="#fff">scroll</text>'
       + f'<rect x="740" y="1390" width="230" height="64" rx="16" fill="{GREEN}"/><text x="855" y="1434" text-anchor="middle" font-family="Open Sans" font-weight="800" font-size="34" fill="#fff">belajar</text>')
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
  #ph {{ position: absolute; left: 70px; top: 790px; width: 280px; rotate: -8deg; filter: drop-shadow(10px 12px 0 rgba(43,33,24,.18)); }}
  #bk {{ position: absolute; left: 560px; top: 830px; width: 430px; rotate: 4deg; filter: drop-shadow(10px 12px 0 rgba(43,33,24,.18)); }}
</style></head>
<body>
  <svg viewBox="0 0 1080 1920">{ill}</svg>
  <div id="kick">GROWTH MINDSET</div>
  <div id="t1">Bikin otak</div>
  <div id="t2">KETAGIHAN</div>
  <div id="t3">belajar.</div>
  <img id="ph" src="../assets/images/st/phone.png" /><img id="bk" src="../assets/images/st/book.png" />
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

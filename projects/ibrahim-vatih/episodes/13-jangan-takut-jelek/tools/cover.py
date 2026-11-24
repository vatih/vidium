"""Reels cover for episode 13 -> cover.png (1080x1920).

  python tools/cover.py

Everything that matters sits inside the 1080x1350 centre band (y 285-1635), which is what the Instagram
profile grid shows. No name or photo (series rule)."""
import subprocess
from pathlib import Path

from board import CREAM, GREEN, INK, RED, RUST, SOFTGREEN, SOFTRED, YELLOW

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))


def paper(x, y, wd, ht, ver, mess, rot):
    rows, yy, k = [], 80, 0
    while yy < ht - 50:
        x1 = wd - 40 - (k * 37 % 90)
        if mess:
            pts = " ".join(f"{30 + j * (x1 - 30) / 8:.0f},{yy + (8 if j % 2 else -8) * mess / 2:.0f}" for j in range(9))
            rows.append(f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round" opacity=".55"/>')
        else:
            rows.append(f'<line x1="30" y1="{yy}" x2="{x1}" y2="{yy}" stroke="{INK}" stroke-width="9" stroke-linecap="round" opacity=".4"/>')
        yy += 56; k += 1
    red = ""
    if mess >= 1:
        red += f'<path d="M24 {ht*.3:.0f} L{wd-30} {ht*.38:.0f}" stroke="{RED}" stroke-width="11" stroke-linecap="round"/>'
    if mess >= 2:
        red += (f'<path d="M30 {ht*.58:.0f} L{wd*.7:.0f} {ht*.68:.0f} M30 {ht*.68:.0f} L{wd*.7:.0f} {ht*.58:.0f}" stroke="{RED}" stroke-width="11" stroke-linecap="round"/>'
                f'<ellipse cx="{wd*.5:.0f}" cy="{ht*.2:.0f}" rx="{wd*.36:.0f}" ry="44" fill="none" stroke="{RED}" stroke-width="9"/>')
    col = {2: SOFTRED, 1: YELLOW}.get(mess, SOFTGREEN)
    return (f'<div class="paper" style="left:{x}px;top:{y}px;width:{wd}px;height:{ht}px;rotate:{rot}deg">'
            f'<svg viewBox="0 0 {wd} {ht}" style="width:{wd}px;height:{ht}px">{"".join(rows)}{red}</svg>'
            f'<div class="ver" style="background:{col}">V{ver}</div></div>')


html = f"""<!doctype html>
<html><head><meta charset="utf-8" />
<style>
  @font-face {{ font-family: "Open Sans"; src: url("../assets/fonts/open-sans.woff2") format("woff2"); font-weight: 300 800; }}
  @font-face {{ font-family: "Rubik"; src: url("../assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
  html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; }}
  body {{ position: relative; background-color: {CREAM};
    background-image: linear-gradient(rgba(43,33,24,.07) 3px, transparent 3px), linear-gradient(90deg, rgba(43,33,24,.07) 3px, transparent 3px);
    background-size: 90px 90px; font-family: "Open Sans", sans-serif; color: {INK}; }}
  #kick {{ position: absolute; left: 90px; top: 330px; font: 800 40px "Rubik"; letter-spacing: .22em; color: {RUST}; }}
  #t1 {{ position: absolute; left: 86px; top: 392px; font: 800 120px/1 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ position: absolute; left: 76px; top: 510px; font: 900 250px/1 "Rubik"; letter-spacing: -.03em; color: {RUST}; }}
  .paper {{ position: absolute; background: #fff; border: 9px solid {INK}; border-radius: 16px; box-shadow: 16px 16px 0 rgba(43,33,24,.16); }}
  .paper svg {{ position: absolute; left: 0; top: 0; }}
  .ver {{ position: absolute; right: -22px; top: -28px; padding: 2px 20px; border: 7px solid {INK}; border-radius: 16px; font: 900 54px/1.1 "Rubik"; }}
</style></head>
<body>
  <div id="kick">GROWTH MINDSET</div>
  <div id="t1">Jangan takut</div>
  <div id="t2">JELEK.</div>
  {paper(640, 830, 300, 400, 3, 0, 6)}
  {paper(470, 880, 320, 430, 2, 1, -2)}
  {paper(110, 860, 400, 560, 1, 2, -5)}
</body></html>
"""
(ROOT / "cover").mkdir(exist_ok=True)
src = ROOT / "cover/cover.html"
src.write_text(html, encoding="utf-8")
out, raw = ROOT / "cover.png", ROOT / "cover/raw.png"
subprocess.run([str(CHROME), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                "--window-size=1120,2100", "--virtual-time-budget=3000", f"--screenshot={raw}", src.as_uri()], check=True,
               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vf", "crop=1080:1920:0:0", str(out)], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf", "crop=1080:1350:0:285", str(ROOT / "cover/grid-crop.png")], check=True)
print("ok", out)

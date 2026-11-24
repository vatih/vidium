"""Reels cover for episode 16 -> cover.png (1080x1920).

  python tools/cover.py

Everything that matters sits inside the 1080x1350 centre band (y 285-1635), which is what the Instagram
profile grid shows. No name or photo (series rule)."""
import subprocess
from pathlib import Path

from board import CREAM, GREEN, INK, ORANGE, RUST, YELLOW

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))



cells = "".join(f'<div class="cell">{"<span>✓</span>" if k < 26 else ""}</div>' for k in range(28))
CURVE = " ".join(f"{120 + 800 * d / 365:.0f},{1420 - 560 * (1.01 ** d - 1) / (1.01 ** 365 - 1):.0f}" for d in range(0, 366, 5))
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
  #t1 {{ position: absolute; left: 86px; top: 392px; font: 800 96px/1 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ position: absolute; left: 80px; top: 500px; font: 900 120px/1 "Rubik"; letter-spacing: -.04em; color: {RUST}; }}
  #t3 {{ position: absolute; left: 90px; top: 660px; padding: 12px 30px; border-radius: 18px; background: {INK}; color: #fff; font: 800 52px "Rubik"; }}
  #t3 b {{ color: {YELLOW}; }}
  #cal {{ position: absolute; left: 110px; top: 900px; display: grid; grid-template-columns: repeat(7, 108px); gap: 14px; }}
  .cell {{ width: 108px; height: 108px; border: 7px solid {INK}; border-radius: 16px; background: #fff; box-sizing: border-box; text-align: center;
    font: 900 74px/94px "Rubik"; color: {GREEN}; }}
  svg {{ position: absolute; left: 0; top: 0; }}
</style></head>
<body>
  <div id="kick">GROWTH MINDSET</div>
  <div id="t1">Konsisten itu</div>
  <div id="t2">membosankan</div>
  <div id="t3">justru itu <b>kuncinya</b></div>
  <div id="cal">{cells}</div>
  <svg width="1080" height="1920" viewBox="0 0 1080 1920">
    <polyline points="{CURVE}" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>
    <polyline points="{CURVE}" fill="none" stroke="{ORANGE}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M880 900 L925 852 L950 918" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M880 900 L925 852 L950 918" fill="none" stroke="{ORANGE}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
  </svg>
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

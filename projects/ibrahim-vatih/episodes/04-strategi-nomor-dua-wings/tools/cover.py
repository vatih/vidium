"""Reels cover for episode 04 -> cover.png (1080x1920).

  python tools/cover.py

Everything that matters sits inside the 1080x1350 centre band (y 285-1635), which is what the Instagram
profile grid shows; the strips above and below only show in the full-screen Reel."""
import subprocess
from pathlib import Path

from art import CREAM, GROUND, INK, RUST, YELLOW, pack, person, podium

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))

ill = (f'<rect x="-100" y="1500" width="1300" height="500" fill="{GROUND}"/><rect x="-100" y="1494" width="1300" height="12" fill="{INK}"/>'
       + f'<polygon points="220,640 340,640 480,1240 80,1240" fill="{YELLOW}" opacity="0.4"/>'
       + podium("cv", 540, 1500, 260)
       + person("cv-two", 215, 1240, YELLOW, 1.0)
       + pack("cv-cup", 335, 1240, 0.46, YELLOW, "MIE"))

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
  #t1 {{ position: absolute; left: 86px; top: 390px; font: 800 104px/1 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ position: absolute; left: 80px; top: 486px; font: 900 190px/1 "Rubik"; letter-spacing: -.03em; color: {RUST}; }}
  #t3 {{ position: absolute; left: 80px; top: 660px; font: 900 190px/1 "Rubik"; letter-spacing: -.03em; color: {INK}; }}
  #pill {{ position: absolute; left: 660px; top: 880px; padding: 16px 30px 18px; border-radius: 999px; background: {YELLOW};
    border: 6px solid {INK}; font: 900 46px "Rubik"; transform: rotate(-4deg); }}
</style></head>
<body>
  <svg viewBox="0 0 1080 1920"><g transform="translate(0,90)">{ill}</g></svg>
  <div id="kick">STRATEGI WINGS</div>
  <div id="t1">Ngga harus jadi</div>
  <div id="t2">NOMOR</div><div id="t3">SATU.</div>
  <div id="pill">tetap gede</div>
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
print("ok", out)

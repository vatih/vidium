"""Reels cover for episode 17 -> cover.png (1080x1920).

  python tools/cover.py

Everything that matters sits inside the 1080x1350 centre band (y 285-1635), which is what the Instagram
profile grid shows. No name or photo (series rule)."""
import subprocess
from pathlib import Path

from board import CREAM, GREEN, GREY, INK, RED, RUST, YELLOW

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))

ROWS = [("WHY", "kenapa?"), ("COST", "dikorbankan?"), ("RISK", "terburuknya?"), ("TIME", "jangka panjang?"), ("VALUE", "prinsip?")]
rows = "".join(f'<div class="r"><span class="n">{k + 1:02d}</span><span class="k">{en}</span><span class="q">{q}</span><span class="t">✓</span></div>'
               for k, (en, q) in enumerate(ROWS))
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
  #t2 {{ position: absolute; left: 80px; top: 500px; font: 900 150px/1 "Rubik"; letter-spacing: -.04em; color: {RUST}; }}
  #t3 {{ position: absolute; left: 90px; top: 680px; padding: 12px 30px; border-radius: 18px; background: {INK}; color: #fff; font: 800 52px "Rubik"; }}
  #t3 b {{ color: {YELLOW}; }}
  #st {{ position: absolute; left: 90px; top: 850px; width: 650px; background: #fff; border: 7px solid {INK}; border-radius: 12px 12px 0 0;
    padding: 24px 30px 46px; box-sizing: border-box; box-shadow: 14px 14px 0 rgba(43,33,24,.14); transform: rotate(-2deg);
    -webkit-mask: linear-gradient(#000 0 0) top/100% calc(100% - 22px) no-repeat, conic-gradient(from -45deg at bottom, #0000, #000 1deg 90deg, #0000 91deg) bottom/44px 22px repeat-x; }}
  .sh {{ font: 900 34px "Rubik"; letter-spacing: .16em; text-align: center; padding-bottom: 14px; border-bottom: 5px dashed {INK}; }}
  .r {{ display: flex; align-items: baseline; gap: 16px; padding: 16px 4px; border-bottom: 4px dashed rgba(43,33,24,.2); }}
  .n {{ font: 900 30px "Rubik"; color: {GREY}; }}
  .k {{ font: 900 50px "Rubik"; color: {RUST}; min-width: 170px; }}
  .q {{ font: 700 30px "Open Sans"; white-space: nowrap; }}
  .t {{ margin-left: auto; font: 900 44px "Rubik"; color: {GREEN}; }}
  #ya {{ position: absolute; left: 760px; top: 1110px; width: 270px; height: 270px; border-radius: 50%; background: {RED}; color: #fff;
    border: 10px solid {INK}; box-sizing: border-box; font: 900 112px/250px "Rubik"; text-align: center; box-shadow: 0 20px 0 {INK}; }}
  #hand {{ position: absolute; left: 850px; top: 1380px; width: 140px; }}
</style></head>
<body>
  <div id="kick">GROWTH MINDSET</div>
  <div id="t1">Sebelum ambil</div>
  <div id="t2">keputusan</div>
  <div id="t3">tanya ini <b>dulu</b>..</div>
  <div id="st"><div class="sh">STRUK KEPUTUSAN</div>{rows}</div>
  <div id="ya">YA</div>
  <img id="hand" src="../assets/icons/point-up.svg" alt="" />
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

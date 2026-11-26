"""YouTube thumbnail + 16:9 cover for episode 17, same look as cover.png:
  thumbnail-youtube.png (1280x720) and youtube/cover.png (1920x1080, same layout at 1.5x).

  python tools/thumb_yt.py
"""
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
  html, body {{ margin: 0; width: 1280px; height: 720px; overflow: hidden; }}
  body {{ position: relative; background-color: {CREAM};
    background-image: linear-gradient(rgba(43,33,24,.07) 3px, transparent 3px), linear-gradient(90deg, rgba(43,33,24,.07) 3px, transparent 3px);
    background-size: 64px 64px; font-family: "Open Sans", sans-serif; color: {INK}; }}
  #kick {{ position: absolute; left: 60px; top: 70px; font: 800 30px "Rubik"; letter-spacing: .22em; color: {RUST}; }}
  #t1 {{ position: absolute; left: 56px; top: 118px; font: 800 82px/1 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ position: absolute; left: 52px; top: 214px; font: 900 112px/1 "Rubik"; letter-spacing: -.04em; color: {RUST}; }}
  #t3 {{ position: absolute; left: 60px; top: 372px; padding: 10px 26px; border-radius: 16px; background: {INK}; color: #fff; font: 800 44px "Rubik"; }}
  #t3 b {{ color: {YELLOW}; }}
  #st {{ position: absolute; left: 720px; top: 70px; width: 520px; background: #fff; border: 6px solid {INK}; border-radius: 12px 12px 0 0;
    padding: 18px 24px 40px; box-sizing: border-box; box-shadow: 12px 12px 0 rgba(43,33,24,.14); transform: rotate(2deg);
    -webkit-mask: linear-gradient(#000 0 0) top/100% calc(100% - 20px) no-repeat, conic-gradient(from -45deg at bottom, #0000, #000 1deg 90deg, #0000 91deg) bottom/40px 20px repeat-x; }}
  .sh {{ font: 900 28px "Rubik"; letter-spacing: .16em; text-align: center; padding-bottom: 10px; border-bottom: 4px dashed {INK}; }}
  .r {{ display: flex; align-items: baseline; gap: 12px; padding: 11px 4px; border-bottom: 3px dashed rgba(43,33,24,.2); }}
  .n {{ font: 900 24px "Rubik"; color: {GREY}; }}
  .k {{ font: 900 40px "Rubik"; color: {RUST}; min-width: 136px; }}
  .q {{ font: 700 25px "Open Sans"; white-space: nowrap; }}
  .t {{ margin-left: auto; font: 900 36px "Rubik"; color: {GREEN}; }}
  #ya {{ position: absolute; left: 440px; top: 440px; width: 190px; height: 190px; border-radius: 50%; background: {RED}; color: #fff;
    border: 8px solid {INK}; box-sizing: border-box; font: 900 80px/174px "Rubik"; text-align: center; box-shadow: 0 14px 0 {INK}; }}
  #hand {{ position: absolute; left: 585px; top: 555px; width: 90px; transform: rotate(-30deg); }}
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
src = ROOT / "cover/thumb-youtube.html"
src.write_text(html, encoding="utf-8")
out, raw = ROOT / "thumbnail-youtube.png", ROOT / "cover/thumb-raw.png"
for scale, dst, size in ((1, out, "1280:720"), (1.5, ROOT / "youtube/cover.png", "1920:1080")):
    subprocess.run([str(CHROME), "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--force-device-scale-factor={scale}",
                    "--window-size=1320,900", "--virtual-time-budget=3000", f"--screenshot={raw}", src.as_uri()], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vf", f"crop={size}:0:0", str(dst)], check=True)
print("ok", out, ROOT / "youtube/cover.png")

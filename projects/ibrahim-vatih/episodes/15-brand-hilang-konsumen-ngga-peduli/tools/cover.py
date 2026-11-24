"""Episode 15 cover.

  python tools/cover.py   -> cover.png 1080x1920 (key content inside the 1080x1350 IG grid band, y 285-1635)

No name, photo or identity on the cover (series rule)."""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))
INK, CREAM, PAPER, RUST, YELLOW, RED, GREEN = "#2b2118", "#ede3c8", "#fdf9da", "#d4560a", "#ffc83d", "#d93a26", "#3fa66b"
ABU, GELAP = "#9a9083", "#4a3434"

SHELF = '<div class="pk" style="left:120px;top:1130px"><svg viewBox="0 0 170 230" width="170" height="230"><rect x="6" y="6" width="158" height="218" rx="18" fill="none" stroke="#2b2118" stroke-width="6" stroke-dasharray="22 16" opacity=".45"/></svg></div><div class="pk" style="left:340px;top:1130px"><svg viewBox="0 0 170 230" width="170" height="230"><rect x="6" y="6" width="158" height="218" rx="18" fill="none" stroke="#2b2118" stroke-width="6" stroke-dasharray="22 16" opacity=".45"/></svg></div><div class="pk" style="left:560px;top:1130px;filter:drop-shadow(0 0 34px #ffc83d)"><svg viewBox="0 0 170 230" width="170" height="230"><rect x="5" y="5" width="160" height="220" rx="18" fill="#ff7a1a" stroke="#2b2118" stroke-width="8"/><rect x="5" y="5" width="160" height="46" rx="18" fill="rgba(43,33,24,.18)" stroke="#2b2118" stroke-width="8"/><rect x="27" y="97" width="116" height="69" rx="12" fill="#fff" stroke="#2b2118" stroke-width="6"/><line x1="46" y1="120" x2="124" y2="120" stroke="#2b2118" stroke-width="8" stroke-linecap="round"/></svg></div><div class="pk" style="left:780px;top:1130px"><svg viewBox="0 0 170 230" width="170" height="230"><rect x="6" y="6" width="158" height="218" rx="18" fill="none" stroke="#2b2118" stroke-width="6" stroke-dasharray="22 16" opacity=".45"/></svg></div>'
tall = f"""<!doctype html>
<html><head><meta charset="utf-8" />
<style>
  @font-face {{ font-family: "Open Sans"; src: url("../assets/fonts/open-sans.woff2") format("woff2"); font-weight: 300 800; }}
  @font-face {{ font-family: "Rubik"; src: url("../assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
  html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; }}
  body {{ position: relative; background-color: {CREAM};
    background-image: linear-gradient(rgba(43,33,24,.07) 3px, transparent 3px), linear-gradient(90deg, rgba(43,33,24,.07) 3px, transparent 3px);
    background-size: 90px 90px; font-family: "Open Sans", sans-serif; color: {INK}; }}
  #kick {{ position: absolute; left: 90px; top: 330px; padding: 10px 28px; border-radius: 14px; background: {RUST}; color: #fff; font: 900 40px "Rubik"; letter-spacing: .14em; border: 5px solid {INK}; }}
  #t1 {{ position: absolute; left: 84px; top: 440px; font: 900 104px/1 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ position: absolute; left: 66px; top: 550px; font: 900 236px/1 "Rubik"; letter-spacing: -.04em; color: {RUST}; }}
  #t3 {{ position: absolute; left: 84px; top: 800px; font: 900 82px/1.05 "Rubik"; letter-spacing: -.02em; }}
  #t3 b {{ color: {RED}; }}
  .pk {{ position: absolute; line-height: 0; }}
  #plank {{ position: absolute; left: 90px; top: 1360px; width: 900px; height: 30px; background: #c98b4f; border: 7px solid {INK}; border-radius: 10px; box-shadow: 0 14px 0 rgba(43,33,24,.14); }}
  #tag {{ position: absolute; left: 150px; top: 1460px; padding: 14px 30px; border-radius: 18px; border: 6px solid {INK}; background: {YELLOW}; font: 900 48px "Rubik"; transform: rotate(-2deg); }}
</style></head>
<body>
  <div id="kick">SELANCAR</div>
  <div id="t1">Kalau brand kamu</div>
  <div id="t2">HILANG</div>
  <div id="t3">konsumen <b>ngga peduli</b></div>
  {SHELF}
  <div id="plank"></div>
  <div id="tag">3 dari 4 brand, ngga dicariin</div>
</body></html>
"""


def shoot(html, name, w, h, out):
    (ROOT / "cover").mkdir(exist_ok=True)
    src = ROOT / f"cover/{name}.html"
    src.write_text(html, encoding="utf-8")
    raw = ROOT / f"cover/{name}-raw.png"
    subprocess.run([str(CHROME), "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={w + 40},{h + 200}", "--virtual-time-budget=3000", f"--screenshot={raw}", src.as_uri()], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-vf", f"crop={w}:{h}:0:0", str(out)], check=True)
    print("ok", out)


shoot(tall, "cover", 1080, 1920, ROOT / "cover.png")

"""Episode 09 cover.

  python tools/cover.py   -> cover.png 1080x1920 (key content inside the 1080x1350 IG grid band, y 285-1635)

No name, photo or identity on the cover (series rule)."""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHROME = next(Path.home().glob("AppData/Local/ms-playwright/chromium-*/chrome-win*/chrome.exe"))
INK, CREAM, PAPER, RUST, YELLOW, RED, GREEN = "#2b2118", "#ede3c8", "#fdf9da", "#d4560a", "#ffc83d", "#d93a26", "#3fa66b"
ABU, GELAP = "#9a9083", "#4a3434"

tall = f"""<!doctype html>
<html><head><meta charset="utf-8" />
<style>
  @font-face {{ font-family: "Open Sans"; src: url("../assets/fonts/open-sans.woff2") format("woff2"); font-weight: 300 800; }}
  @font-face {{ font-family: "Rubik"; src: url("../assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
  html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; }}
  body {{ position: relative; background-color: {CREAM};
    background-image: linear-gradient(rgba(43,33,24,.07) 3px, transparent 3px), linear-gradient(90deg, rgba(43,33,24,.07) 3px, transparent 3px);
    background-size: 90px 90px; font-family: "Open Sans", sans-serif; color: {INK}; }}
  #roads {{ position: absolute; left: 0; top: 0; }}
  #kick {{ position: absolute; left: 90px; top: 330px; padding: 10px 28px; border-radius: 14px; background: {RUST}; color: #fff; font: 900 40px "Rubik"; letter-spacing: .14em; border: 5px solid {INK}; }}
  #t1 {{ position: absolute; left: 84px; top: 440px; font: 900 112px/1 "Rubik"; letter-spacing: -.02em; }}
  #t2 {{ position: absolute; left: 84px; top: 560px; font: 900 112px/1 "Rubik"; letter-spacing: -.02em; }}
  #t3 {{ position: absolute; left: 70px; top: 690px; font: 900 250px/1 "Rubik"; letter-spacing: -.04em; color: {RUST}; }}
  .sign {{ position: absolute; padding: 12px 26px; border-radius: 18px; border: 6px solid {INK}; font: 900 44px "Rubik"; color: #fff; white-space: nowrap; }}
  #search {{ position: absolute; left: 290px; top: 1000px; width: 500px; height: 96px; border: 7px solid {INK}; border-radius: 60px; background: #fff;
    box-shadow: 10px 10px 0 rgba(43,33,24,.14); display: flex; align-items: center; padding: 0 30px; gap: 20px; font: 700 38px "Open Sans"; }}
  #search i {{ width: 34px; height: 34px; border: 7px solid {INK}; border-radius: 50%; display: inline-block; }}
</style></head>
<body>
  <svg id="roads" width="1080" height="1920">
    <path d="M540 1100 L540 1200 L180 1560" fill="none" stroke="{GREEN}" stroke-width="70" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M540 1200 L540 1580" fill="none" stroke="{ABU}" stroke-width="70" stroke-linecap="round"/>
    <path d="M540 1200 L900 1560" fill="none" stroke="{GELAP}" stroke-width="70" stroke-linecap="round"/>
    <path d="M540 1100 L540 1200" fill="none" stroke="#d3c497" stroke-width="70" stroke-linecap="round"/>
  </svg>
  <div id="search"><i></i>ngecilin pajak?</div>
  <div class="sign" style="left:90px;top:1400px;background:{GREEN};transform:rotate(-4deg)">terang</div>
  <div class="sign" style="left:400px;top:1480px;background:{ABU}">abu-abu</div>
  <div class="sign" style="left:790px;top:1400px;background:{GELAP};transform:rotate(4deg)">gelap</div>
  <div id="kick">SELANCAR</div>
  <div id="t1">Cara pengusaha</div>
  <div id="t2">ngecilin</div>
  <div id="t3">PAJAK</div>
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

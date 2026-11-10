"""Assemble the film from the per-line voiceover takes.

Reads tools/lines.json + assets/voice/lines/NN.wav, then writes:
  assets/voice/vo.wav          the whole voiceover, gaps included, loudness-normalised
  compositions/captions.html   one caption group per short phrase
  index.html                   scene hosts, voiceover, music and SFX at their cues
and rewrites each scene's `const C = {...}` cue line.

Usage: python tools/build.py
"""
import json
import re
import subprocess
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LINES = json.loads((ROOT / "tools/lines.json").read_text(encoding="utf-8"))
SCENES = ["s1", "s2", "s3", "s4", "s5", "s6", "s7"]
FILES = {
    "s1": "s1-hook", "s2": "s2-konsep", "s3": "s3-contoh", "s4": "s4-harga",
    "s5": "s5-kunci", "s6": "s6-pilihan", "s7": "s7-penutup",
}
LEAD = 0.2         # scene start -> its first line
GAP_LINE = 0.28    # between lines inside a scene
GAP_SCENE = 0.5    # last line -> next scene start
TAIL = 1.8         # hold after the last word
SR = 48000


def dur(path):
    with wave.open(str(path)) as w:
        return w.getnframes() / w.getframerate()


def frac_of(text, word):
    """Fraction of the line's speaking time before `word` starts (by characters)."""
    i = text.find(word)
    return max(0.0, i / len(text)) if i >= 0 else 0.0


# ---- timing ---------------------------------------------------------------
t = 0.0
placed = []  # (line, abs_start, duration)
scene_start = {}
for sc in SCENES:
    scene_start[sc] = t
    t += LEAD
    for i, line in enumerate(LINES, 1):
        if line["scene"] != sc:
            continue
        d = dur(ROOT / f"assets/voice/lines/{i:02d}.wav")
        placed.append((line, t, d, i))
        t += d + GAP_LINE
    t += GAP_SCENE - GAP_LINE
total = round(placed[-1][1] + placed[-1][2] + TAIL, 2)
scene_end = {sc: (scene_start[SCENES[k + 1]] if k + 1 < len(SCENES) else total) for k, sc in enumerate(SCENES)}

cues = {sc: {} for sc in SCENES}
for line, start, d, _ in placed:
    sc = line["scene"]
    local = start - scene_start[sc]
    cues[sc][line["cue"]] = round(local, 2)
    for key, word in line.get("marks", {}).items():
        cues[sc][key] = round(local + d * frac_of(line["text"], word), 2)
    if "end" in line:
        cues[sc][line["end"]] = round(local + d, 2)

# ---- voiceover track ------------------------------------------------------
buf = bytearray(int(total * SR) * 2)
for line, start, d, i in placed:
    with wave.open(str(ROOT / f"assets/voice/lines/{i:02d}.wav")) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1 and w.getsampwidth() == 2
        data = w.readframes(w.getnframes())
    off = int(start * SR) * 2
    buf[off:off + len(data)] = data
raw = ROOT / "assets/voice/vo-raw.wav"
with wave.open(str(raw), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(bytes(buf))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af",
                "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=7",
                "-ar", str(SR), str(ROOT / "assets/voice/vo.wav")], check=True)
raw.unlink()

# ---- scene cue lines ------------------------------------------------------
for sc, name in FILES.items():
    p = ROOT / f"compositions/{name}.html"
    src = p.read_text(encoding="utf-8")
    c = ", ".join(f"{k}: {v}" for k, v in cues[sc].items())
    src = re.sub(r"const C = \{[^}]*\};", "const C = { " + c + " };", src, count=1)
    p.write_text(src, encoding="utf-8")

# ---- captions -------------------------------------------------------------
def chunks(text, max_chars=30):
    words, out, cur = text.split(), [], []
    for w in words:
        if cur and (len(" ".join(cur + [w])) > max_chars or cur[-1][-1] in ",.?"):
            out.append(" ".join(cur)); cur = []
        cur.append(w)
    out.append(" ".join(cur))
    return out

caps = []
for line, start, d, _ in placed:
    parts = chunks(line["text"])
    total_chars = sum(len(p) for p in parts)
    s = start
    for k, p in enumerate(parts):
        pd = d * len(p) / total_chars
        end = start + d + GAP_LINE - 0.02 if k == len(parts) - 1 else s + pd
        caps.append((round(s, 2), round(end - s, 2), p))
        s += pd

cap_html = []
cap_js = []
for n, (s, d, p) in enumerate(caps, 1):
    cap_html.append(f'    <div id="cap-{n}" class="clip cap" data-start="{s}" data-duration="{d}"><span>{p}</span></div>')
    cap_js.append(f'    tl.fromTo("#cap-{n} span", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.16, ease: "power3.out" }}, {s});')
(ROOT / "compositions/captions.html").write_text(f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cap {{ position: absolute; left: 90px; right: 90px; top: 1176px; text-align: center; }}
    .cap span {{ display: inline-block; padding: 10px 26px; border-radius: 14px; background: rgba(12, 12, 16, 0.84); color: #fff; font: 600 40px/1.25 "Open Sans", sans-serif; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="1080" data-height="1920">
{chr(10).join(cap_html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(cap_js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
""", encoding="utf-8")

# ---- sound effects --------------------------------------------------------
sfx = []  # (file, abs_time, volume)
whooshes = ["whoosh", "whoosh-short"]
for k, sc in enumerate(SCENES[1:]):
    sfx.append((whooshes[k % 2], scene_start[sc] - 0.06, 0.32))
S, Cq = scene_start, cues
sfx.append(("impact-bass-1", S["s1"] + Cq["s1"]["b"], 0.4))
sfx.append(("pop", S["s2"] + Cq["s2"]["b"] + 1.7, 0.38))           # crate lands in the crowd
sfx.append(("whoosh-short", S["s3"] + Cq["s3"]["c"], 0.28))         # billboard rises
sfx.append(("impact-bass-1", S["s3"] + Cq["s3"]["d"] + 0.4, 0.34))  # billboard hits the ground
sfx.append(("pop", S["s3"] + Cq["s3"]["a"] + 0.95, 0.35))
sfx.append(("pop", S["s3"] + Cq["s3"]["b"] + 0.75, 0.35))
sfx.append(("click-soft", S["s3"] + Cq["s3"]["c"] + 1.0, 0.4))
step4 = (Cq["s4"]["cEnd"] - Cq["s4"]["c"]) / 4
for r in range(4):
    sfx.append(("click-soft", S["s4"] + Cq["s4"]["c"] + r * step4, 0.3))
sfx.append(("impact-bass-1", S["s4"] + Cq["s4"]["d"] + 0.1, 0.38))
step5 = (Cq["s5"]["cEnd"] - Cq["s5"]["c"]) / 5
for r in (0, 2, 4):
    sfx.append(("pop", S["s5"] + Cq["s5"]["c"] + r * step5, 0.32))
sfx.append(("pop", S["s6"] + Cq["s6"]["c2"], 0.35))

audio = [f'      <audio id="vo" data-start="0" data-duration="{total}" data-track-index="10" data-volume="1" src="assets/voice/vo.wav"></audio>']
music = sorted((ROOT / "assets/music").glob("*.*")) if (ROOT / "assets/music").exists() else []
music = [m for m in music if m.suffix.lower() in (".mp3", ".wav", ".m4a", ".ogg")]
if music:
    audio.append(f'      <audio id="bgm" data-start="0" data-duration="{total}" data-track-index="11" data-volume="0.14" data-fade-in="0.6" data-fade-out="1.6" src="assets/music/{music[0].name}"></audio>')
lane_free = [0.0, 0.0]  # two SFX lanes so overlapping hits don't share a track
for n, (name, at, vol) in enumerate(sorted(sfx, key=lambda x: x[1]), 1):
    f = next((ROOT / "assets/sfx").glob(name + ".*"))
    fd = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                              capture_output=True, text=True).stdout)
    at = round(max(at, 0), 2)
    lane = 0 if lane_free[0] <= at else 1
    lane_free[lane] = at + fd
    audio.append(f'      <audio id="sfx-{n}" data-start="{at}" data-duration="{round(fd, 2)}" data-track-index="{12 + lane}" data-volume="{vol}" src="assets/sfx/{f.name}"></audio>')

hosts = []
for k, sc in enumerate(SCENES):
    s, e = round(scene_start[sc], 2), round(scene_end[sc], 2)
    hosts.append(f'      <div id="{sc}" class="clip" data-composition-id="{sc}" data-composition-src="compositions/{FILES[sc]}.html" '
                 f'data-start="{s}" data-duration="{round(e - s, 2)}" data-track-index="{k % 2}" data-track-kind="graphics" data-width="1080" data-height="1920"></div>')

(ROOT / "index.html").write_text(f"""<!doctype html>
<html lang="id" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #10131c; }}
      #root {{ position: relative; width: 100%; height: 100%; background: #10131c; }}
      #captions {{ z-index: 50; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
{chr(10).join(hosts)}
      <div id="captions" class="clip" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{total}" data-track-index="5" data-track-kind="captions" data-width="1080" data-height="1920"></div>
{chr(10).join(audio)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""", encoding="utf-8")

print(f"total {total}s | scenes " + ", ".join(f"{sc}@{scene_start[sc]:.2f}" for sc in SCENES))
print(f"music: {music[0].name if music else 'none yet'} | sfx: {len(sfx)} | captions: {len(caps)}")

"""Join assets/voice/lines/NN.wav into assets/voice/vo.wav with the gaps below; write tools/timing.json
(line start/end and every word's global start/end). Run: python tools/assemble.py"""
import json, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
L = ROOT / "assets/voice/lines"
lines = json.loads((ROOT / "tools/lines.json").read_text(encoding="utf-8"))
SPEED = 1.2   # the series runs fast: every line is sped up (pitch kept) and the gaps shrink with it
LEAD, TAIL = 0.15, 1.4
GAP = {2: 0.45, 3: 0.4, 4: 0.5, 5: 0.45, 6: 0.5, 7: 0.5, 8: 0.35, 9: 0.5, 10: 0.35, 11: 0.5, 12: 0.6}   # gap BEFORE chunk n (already at speed); default 0.3
FAST = ROOT / "assets/voice/fast"
FAST.mkdir(exist_ok=True)
def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]))
t, out, parts = LEAD, [], []
for i, ln in enumerate(lines, 1):
    if i > 1:
        t += GAP.get(i, 0.3)
    src = FAST / f"{i:02d}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(L / f"{i:02d}.wav"), "-af", f"atempo={SPEED}", str(src)], check=True)
    d = dur(src)
    words = json.loads((L / f"{i:02d}.words.json").read_text(encoding="utf-8"))
    out.append({"n": i, "text": ln["text"], "start": round(t, 3), "end": round(t + d, 3),
                "words": [{"w": w["w"], "start": round(t + w["start"] / SPEED, 3), "end": round(t + w["end"] / SPEED, 3)} for w in words]})
    parts.append((round(t, 3), src))
    t += d
total = round(t + TAIL, 2)
inputs, filt = [], []
for k, (st, p) in enumerate(parts):
    inputs += ["-i", str(p)]
    filt.append(f"[{k}]adelay={int(st*1000)}:all=1[a{k}]")
mix = "".join(f"[a{k}]" for k in range(len(parts)))
filt.append(f"{mix}amix=inputs={len(parts)}:normalize=0,apad,atrim=0:{total},loudnorm=I=-16:TP=-1.5:LRA=11[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[o]", "-ar", "48000", "-ac", "1",
                str(ROOT / "assets/voice/vo.wav")], check=True)
(ROOT / "tools/timing.json").write_text(json.dumps({"total": total, "lines": out}, ensure_ascii=False, indent=1), encoding="utf-8")
for l in out:
    print(f'{l["n"]:2d} {l["start"]:6.2f}-{l["end"]:6.2f}  {l["text"][:60]}')
print("total", total)

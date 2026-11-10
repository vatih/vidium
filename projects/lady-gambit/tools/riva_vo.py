"""Lady Gambit voiceover in the Riva voice (VoxCPM2 clone through the local VoiceStudio API).

Run with VoiceStudio's venv (needs faster-whisper), backend on :3900:
  ../../voicestudio/.venv/Scripts/python.exe tools/riva_vo.py --test
  ../../voicestudio/.venv/Scripts/python.exe tools/riva_vo.py LINES.json OUTDIR [nums]

LINES.json is a list of {"text": "..."} (an optional "seed" per line overrides SEED).
Each line writes OUTDIR/NN.wav (48 kHz mono) and OUTDIR/NN.words.json (word start/end seconds
from faster-whisper, for syncing board arrows). No nums = all missing lines.
Every take is transcribed back; lines whose words differ from the script are listed as MISMATCH
so they can be re-rolled:  SEED=11 ... riva_vo.py LINES.json OUTDIR 4
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOICE = ROOT / "assets/voice/riva"
API = "http://127.0.0.1:3900/generate"
SEED = int(os.environ.get("SEED", 7))
TEST_LINE = ("Ooh, look at that queen sneaking out so early. Somebody's getting greedy... "
             "and in chess, sweetie, greedy gets punished. Let's watch.")

_model = None


def whisper():
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel("small", device="cpu", compute_type="int8")
    return _model


def norm(text):
    return re.sub(r"[^a-z0-9 ]", "", text.lower().replace("-", " ")).split()


def tts(text, dst, seed):
    ref_text = (VOICE / "ref.txt").read_text(encoding="utf-8").strip()
    raw = dst.with_suffix(".raw")
    cmd = ["curl", "-s", "-m", "1200", "-o", str(raw), "-w", "%{http_code}",
           "-F", f"text={text}", "-F", "language=English", "-F", "engine=voxcpm2",
           "-F", f"ref_audio=@{VOICE / 'ref.wav'}", "-F", f"ref_text={ref_text}",
           "-F", f"seed={seed}", API]
    code = subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
    if code != "200":
        msg = raw.read_text(errors="replace")[:400] if raw.exists() else "no response (backend down?)"
        sys.exit(f"VoiceStudio {code}: {msg}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-ac", "1", "-ar", "48000", str(dst)], check=True)
    raw.unlink()

    segs, _ = whisper().transcribe(str(dst), language="en", word_timestamps=True, vad_filter=False)
    ws = [w for s in segs for w in s.words]
    words = [{"w": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)} for w in ws]
    dst.with_suffix(".words.json").write_text(json.dumps(words, indent=1), encoding="utf-8")
    heard = " ".join(w["w"] for w in words)
    return heard, norm(heard) == norm(text)


if sys.argv[1:] == ["--test"]:
    out = ROOT / "assets/voice/tests/riva-test.wav"
    out.parent.mkdir(parents=True, exist_ok=True)
    heard, ok = tts(TEST_LINE, out, SEED)
    print(f"{'ok' if ok else 'MISMATCH'}  {out}\n  heard: {heard}")
    sys.exit(0)

if len(sys.argv) < 3:
    sys.exit(__doc__)
lines = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
outdir = Path(sys.argv[2])
outdir.mkdir(parents=True, exist_ok=True)
only = {int(a) for a in sys.argv[3:]}
bad = []
for i, line in enumerate(lines, 1):
    dst = outdir / f"{i:02d}.wav"
    if (only and i not in only) or (not only and dst.exists()):
        continue
    heard, ok = tts(line["text"], dst, int(line.get("seed", SEED)))
    print(f"{i:02d} {'ok' if ok else 'MISMATCH'}  {line['text']}" + ("" if ok else f"\n   heard: {heard}"), flush=True)
    if not ok:
        bad.append(i)
if bad:
    print("re-roll:", " ".join(map(str, bad)))

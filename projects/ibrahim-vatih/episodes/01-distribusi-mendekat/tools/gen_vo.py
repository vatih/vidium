"""Generate one voiceover take per line through the local VoiceStudio API.

Usage: python tools/gen_vo.py [line numbers...]   (no args = all missing lines)
Writes assets/voice/lines/NN.wav (48 kHz mono).
"""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "http://127.0.0.1:3900/generate"
REF = ROOT / "assets/voice/ref.wav"
REF_TEXT = (ROOT / "assets/voice/ref.txt").read_text(encoding="utf-8").strip()
OUT = ROOT / os.environ.get("VO_OUT", "assets/voice/lines")
ENGINE = "voxcpm2"
SEED = int(os.environ.get("SEED", 7))

lines = json.loads((ROOT / "tools/lines.json").read_text(encoding="utf-8"))
OUT.mkdir(parents=True, exist_ok=True)
only = {int(a) for a in sys.argv[1:]}

for i, line in enumerate(lines, 1):
    dst = OUT / f"{i:02d}.wav"
    if (only and i not in only) or (not only and dst.exists()):
        continue
    raw = OUT / f"{i:02d}.raw"
    cmd = [
        "curl", "-s", "-m", "900", "-o", str(raw), "-w", "%{http_code}",
        "-F", f"text={line['text']}", "-F", "language=Indonesian",
        "-F", f"engine={ENGINE}", "-F", f"seed={SEED}",
        "-F", f"ref_text={REF_TEXT}",
        "-F", f"ref_audio=@{REF}", API,
    ]
    code = subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
    if code != "200":
        print(f"{i:02d} FAILED {code}: {raw.read_text(errors='replace')[:400]}")
        sys.exit(1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-ac", "1", "-ar", "48000",
                    "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                           "silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                    str(dst)], check=True)
    raw.unlink()
    print(f"{i:02d} ok  {line['text']}")

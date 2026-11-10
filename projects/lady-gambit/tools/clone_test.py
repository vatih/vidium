"""Clone a reference voice with VoxCPM2 through the local VoiceStudio API.

Usage: python tools/clone_test.py <voice-dir> [out-dir]
  <voice-dir> holds ref.wav + ref.txt (e.g. assets/voice/riva).
Writes <out-dir>/test-NN.wav (48 kHz mono). SEED env var picks the seed (default 7).
"""
import os
import subprocess
import sys
from pathlib import Path

API = "http://127.0.0.1:3900/generate"
SEED = int(os.environ.get("SEED", 7))

LINES = [
    "Alright darlings, let's see who blunders first.",
    "Oh, the knight is feeling brave today. Watch the bishop, she's eyeing f7... and boom!",
    "Checkmate, sweetie. See you next game.",
]

voice = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else voice / "tests"
out.mkdir(parents=True, exist_ok=True)
ref_text = (voice / "ref.txt").read_text(encoding="utf-8").strip()

for i, line in enumerate(LINES, 1):
    dst = out / f"test-{i:02d}.wav"
    raw = out / f"test-{i:02d}.raw"
    cmd = ["curl", "-s", "-m", "1200", "-o", str(raw), "-w", "%{http_code}",
           "-F", f"text={line}", "-F", "language=English", "-F", "engine=voxcpm2",
           "-F", f"ref_audio=@{voice / 'ref.wav'}", "-F", f"ref_text={ref_text}",
           "-F", f"seed={SEED}", API]
    code = subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
    if code != "200":
        print(f"{i} FAILED {code}: {raw.read_text(errors='replace')[:400]}")
        sys.exit(1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-ac", "1", "-ar", "48000", str(dst)], check=True)
    raw.unlink()
    print(f"{dst.name} ok", flush=True)

"""Chatterbox candidates for Lady Gambit, to compare with the VoxCPM2 voice designs.

Run with the Chatterbox venv:
  ../../engines/chatterbox/.venv/Scripts/python.exe tools/chatterbox_samples.py
Writes assets/voice/samples/chatterbox-default.wav (built-in voice) and
chatterbox-<id>.wav for every voxcpm-<id>.wav (that design cloned, exaggeration raised).
"""
import os
import subprocess
from pathlib import Path

import torch
import torchaudio
from chatterbox.tts import ChatterboxTTS

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets/voice/samples"
EXAG = float(os.environ.get("EXAG", 0.75))
CFG = float(os.environ.get("CFG", 0.3))

LINE = ("Alright darlings, let's see who blunders first. "
        "Oh, the knight is feeling brave today. "
        "Watch the bishop, she's eyeing f7... and boom! Ohhh, that's nasty. "
        "Checkmate, sweetie. See you next game.")

torch.manual_seed(7)
model = ChatterboxTTS.from_pretrained(device="cuda")

jobs = [("default", None)] + [
    (p.stem.removeprefix("voxcpm-"), p) for p in sorted(OUT.glob("voxcpm-*.wav"))
]
for key, ref in jobs:
    dst = OUT / f"chatterbox-{key}.wav"
    if dst.exists():
        continue
    wav = model.generate(LINE, audio_prompt_path=str(ref) if ref else None,
                         exaggeration=EXAG, cfg_weight=CFG)
    tmp = OUT / f"chatterbox-{key}.tmp.wav"
    torchaudio.save(str(tmp), wav.cpu(), model.sr)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp), "-ac", "1", "-ar", "48000", str(dst)], check=True)
    tmp.unlink()
    print(f"{key} ok")

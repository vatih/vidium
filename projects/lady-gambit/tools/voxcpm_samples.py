"""Voice-design candidates for Lady Gambit through the local VoiceStudio API (VoxCPM2).

Usage: python tools/voxcpm_samples.py [ids...]   (no args = all missing)
Writes assets/voice/samples/voxcpm-<id>.wav (48 kHz mono).
"""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "http://127.0.0.1:3900/generate"
OUT = ROOT / "assets/voice/samples"
SEED = int(os.environ.get("SEED", 7))

LINE = ("Alright darlings, let's see who blunders first. "
        "Oh, the knight is feeling brave today. "
        "Watch the bishop, she's eyeing f7... and boom! Ohhh, that's nasty. "
        "Checkmate, sweetie. See you next game.")

DESIGNS = {
    "a-playful": "A young woman in her twenties, playful and cheeky, energetic American English, teasing and witty",
    "b-sassy-uk": "A confident young woman with a British accent, sassy and amused, lively and sarcastic",
    "c-streamer": "A bubbly young woman, fast-talking, giggly and mischievous, American accent, like a fun game streamer",
    "d-smoky": "A woman with a low smoky voice, dry humor, laid-back, sly and amused, American English",
    # round 2: feminine, mature (30s), cheerful
    "e-warm30": "A woman in her thirties, warm feminine voice, cheerful and bright, smiling while she talks, American English",
    "f-elegant30": "An elegant feminine woman in her mid-thirties, mature and confident, cheerful and lively with a light laugh in her voice, American English",
    "g-host30": "A cheerful woman in her thirties, mature and feminine, upbeat like a friendly radio host, clear and engaging, American English",
    "h-sweet30": "A mature feminine woman around thirty-five, soft and sweet yet cheerful and witty, gently teasing, American English",
    # round 3: friendly, comforting, soft (text only, no reference audio), 30s, cheerful
    "i-friendly30": "A friendly woman in her early thirties, soft and warm voice, comforting and gentle, with a cheerful smile in her tone, American English",
    "j-comfort30": "A comforting feminine woman in her thirties, soft-spoken and calm but upbeat and cheerful, kind and reassuring, American English",
    "k-softbright30": "A soft, slightly breathy, friendly woman around thirty, warm and intimate, light and cheerful with a playful smile, American English",
    "l-cozyhost30": "A gentle, friendly woman in her thirties, soft and soothing like a cozy podcast host, cheerful and warm, American English",
}

OUT.mkdir(parents=True, exist_ok=True)
only = set(sys.argv[1:])
for key, desc in DESIGNS.items():
    dst = OUT / f"voxcpm-{key}.wav"
    if (only and key not in only) or (not only and dst.exists()):
        continue
    raw = OUT / f"voxcpm-{key}.raw"
    cmd = ["curl", "-s", "-m", "1200", "-o", str(raw), "-w", "%{http_code}",
           "-F", f"text={LINE}", "-F", "language=English", "-F", "engine=voxcpm2",
           "-F", f"instruct={desc}", "-F", f"seed={SEED}", API]
    code = subprocess.run(cmd, capture_output=True, text=True).stdout.strip()
    if code != "200":
        print(f"{key} FAILED {code}: {raw.read_text(errors='replace')[:400]}")
        sys.exit(1)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-ac", "1", "-ar", "48000", str(dst)], check=True)
    raw.unlink()
    print(f"{key} ok")

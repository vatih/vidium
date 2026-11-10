"""Transcribe English voice takes to catch mispronounced words.

Run with VoiceStudio's venv:  ../../voicestudio/.venv/Scripts/python.exe tools/transcribe.py FILE...
"""
import sys

from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")
for path in sys.argv[1:]:
    segs, info = model.transcribe(path, language="en", vad_filter=False)
    print(f"{path}: {' '.join(s.text.strip() for s in segs)}")

"""Transcribe wav files (Indonesian) with faster-whisper; prints text and word timings.

Run with VoiceStudio's venv:  ../../../../voicestudio/.venv/Scripts/python.exe tools/transcribe.py FILE...
"""
import sys

from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")
for path in sys.argv[1:]:
    segs, info = model.transcribe(path, language="id", word_timestamps=True, vad_filter=False)
    words = [w for s in segs for w in s.words]
    text = "".join(w.word for w in words).strip()
    print(f"== {path}  ({info.duration:.2f}s)\n{text}")
    print("   " + " ".join(f"{w.word.strip()}@{w.start:.2f}" for w in words))

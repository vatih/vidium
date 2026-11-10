"""Generate an episode's voiceover with the voice chosen in its episode.json.

  python tools/vo.py episodes/05-...                 all missing lines
  python tools/vo.py episodes/05-... 3 7             only lines 3 and 7 (re-roll)
  python tools/vo.py episodes/05-... --redo          throw away every take and make them again
  python tools/vo.py episodes/05-... --voice elevenlabs   override episode.json for this run

episode.json keys:
  "voice": "riva" (default, VoxCPM2 clone via VoiceStudio on :3900) or "elevenlabs" (API, paid)
  "elevenlabs_voice": optional ElevenLabs voice_id; else voice_id from assets/voice/elevenlabs.json

Reads EPISODE/tools/lines.json, writes EPISODE/assets/voice/lines/NN.wav + NN.words.json
(the files build.py reads, same for both voices). A marker file .voice in that folder remembers
which voice made the takes, so one episode never ends up with two voices mixed.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
VOICESTUDIO_PY = TOOLS.parents[2] / "voicestudio/.venv/Scripts/python.exe"
VOICES = {"riva": "riva_vo.py", "elevenlabs": "elevenlabs_vo.py"}

args = sys.argv[1:]
if not args or args[0].startswith("-"):
    sys.exit(__doc__)
ep = Path(args.pop(0)).resolve()
cfg = json.loads((ep / "tools/episode.json").read_text(encoding="utf-8"))
voice = cfg.get("voice", "riva")
if "--voice" in args:
    i = args.index("--voice")
    voice = args[i + 1]
    del args[i:i + 2]
redo = "--redo" in args
nums = [a for a in args if a != "--redo"]
if voice not in VOICES:
    sys.exit(f"Unknown voice {voice!r}; choose one of: {', '.join(VOICES)}")

out = ep / "assets/voice/lines"
marker = out / ".voice"
if redo and out.exists():
    shutil.rmtree(out)
out.mkdir(parents=True, exist_ok=True)
made_by = marker.read_text().strip() if marker.exists() else (None if not any(out.glob("*.wav")) else "riva")
if made_by and made_by != voice:
    sys.exit(f"The takes in {out} were made with {made_by!r}, not {voice!r}. "
             f"Run again with --redo to remake every line in {voice!r}.")
marker.write_text(voice)

env = dict(os.environ)
if voice == "elevenlabs" and cfg.get("elevenlabs_voice"):
    env["ELEVEN_VOICE_ID"] = cfg["elevenlabs_voice"]
py = str(VOICESTUDIO_PY) if voice == "riva" else sys.executable
print(f"voice: {voice}  ->  {out}", flush=True)
sys.exit(subprocess.run([py, str(TOOLS / VOICES[voice]), str(ep / "tools/lines.json"), str(out), *nums],
                        env=env).returncode)

"""Lady Gambit voiceover through the ElevenLabs API (settings in assets/voice/elevenlabs.json).

Usage (any Python 3, stdlib only; usually called through tools/vo.py):
  python tools/elevenlabs_vo.py --voices                    list the voices in your account (id + name)
  python tools/elevenlabs_vo.py --models                    list TTS models your plan can use
  python tools/elevenlabs_vo.py --test                      one test line -> assets/voice/tests/elevenlabs-test.wav
  python tools/elevenlabs_vo.py LINES.json OUTDIR [nums]    one take per line (no nums = all missing)

Env ELEVEN_VOICE_ID overrides voice_id from the config (vo.py sets it from episode.json "elevenlabs_voice").

LINES.json is a list of {"text": "..."}. Each line writes OUTDIR/NN.wav (48 kHz mono) and
OUTDIR/NN.words.json (word start/end seconds, for syncing board arrows to the commentary).
Needs the env var ELEVENLABS_API_KEY (never stored in this project) and a voice_id in the config.
"""
import base64
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "assets/voice/elevenlabs.json").read_text(encoding="utf-8"))
TEST_LINE = ("Ooh, look at that queen sneaking out so early. Somebody's getting greedy... "
             "and in chess, sweetie, greedy gets punished. Let's watch.")


def words(al):
    """Character alignment -> [{"w", "start", "end"}] per word."""
    out, cur = [], None
    for ch, s, e in zip(al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]):
        if ch.isspace():
            cur = None
            continue
        if cur is None:
            cur = {"w": "", "start": round(s, 3), "end": round(e, 3)}
            out.append(cur)
        cur["w"] += ch
        cur["end"] = round(e, 3)
    return out


def api_key():
    """Env var first; on Windows fall back to the user variable `setx` wrote (running shells miss it)."""
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key and sys.platform == "win32":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                key = winreg.QueryValueEx(k, "ELEVENLABS_API_KEY")[0]
        except OSError:
            pass
    return key


def need_key():
    key = api_key()
    if not key:
        sys.exit("ELEVENLABS_API_KEY is not set. In a terminal: setx ELEVENLABS_API_KEY \"<your key>\"")
    return key


def get(path):
    req = urllib.request.Request("https://api.elevenlabs.io" + path, headers={"xi-api-key": need_key()})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs {e.code}: {e.read().decode(errors='replace')[:500]}")


def tts(text, dst, prev="", nxt=""):
    key = need_key()
    voice = os.environ.get("ELEVEN_VOICE_ID") or CFG["voice_id"]
    if not voice:
        sys.exit("No voice: fill voice_id in assets/voice/elevenlabs.json (see --voices for your IDs).")
    url = (f"https://api.elevenlabs.io/v1/text-to-speech/{voice}/with-timestamps"
           f"?output_format={CFG['output_format']}")
    body = {"text": text, "model_id": os.environ.get("ELEVEN_MODEL_ID") or CFG["model_id"], "voice_settings": CFG["voice_settings"]}
    if prev:
        body["previous_text"] = prev
    if nxt:
        body["next_text"] = nxt
    req = urllib.request.Request(url, json.dumps(body).encode(), method="POST",
                                 headers={"xi-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            res = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"ElevenLabs {e.code}: {e.read().decode(errors='replace')[:500]}")
    raw = dst.with_suffix(".mp3")
    raw.write_bytes(base64.b64decode(res["audio_base64"]))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-ac", "1", "-ar", "48000", str(dst)], check=True)
    raw.unlink()
    al = res.get("alignment")
    if al:
        dst.with_suffix(".words.json").write_text(json.dumps(words(al), indent=1), encoding="utf-8")


if sys.argv[1:] == ["--voices"]:
    for v in get("/v1/voices")["voices"]:
        print(f"{v['voice_id']}  {v['name']}  [{v.get('category', '')}]")
    sys.exit(0)

if sys.argv[1:] == ["--models"]:
    for m in get("/v1/models"):
        if m.get("can_do_text_to_speech"):
            print(f"{m['model_id']}  {m.get('name', '')}")
    sys.exit(0)

if sys.argv[1:] == ["--test"]:
    out = ROOT / "assets/voice/tests/elevenlabs-test.wav"
    out.parent.mkdir(parents=True, exist_ok=True)
    tts(TEST_LINE, out)
    print(f"ok  {out}")
    sys.exit(0)

if len(sys.argv) < 3:
    sys.exit(__doc__)
lines = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
outdir = Path(sys.argv[2])
outdir.mkdir(parents=True, exist_ok=True)
only = {int(a) for a in sys.argv[3:]}
for i, line in enumerate(lines, 1):
    dst = outdir / f"{i:02d}.wav"
    if (only and i not in only) or (not only and dst.exists()):
        continue
    prev = lines[i - 2]["text"] if i > 1 else ""
    nxt = lines[i]["text"] if i < len(lines) else ""
    tts(line["text"], dst, prev, nxt)
    print(f"{i:02d} ok  {line['text']}")

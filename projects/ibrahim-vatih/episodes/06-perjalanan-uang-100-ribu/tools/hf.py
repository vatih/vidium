"""Shared HyperFrames scene builder for @vatih episodes: timing lookup, Scene/shot/tween helpers, SFX list and the root writer.
An episode's tools/build.py imports this, defines its scenes, then calls write_root(S)."""
import json
from pathlib import Path

from art import CREAM, INK, PAPER, RUST

ROOT = Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "tools/timing.json").read_text(encoding="utf-8"))
TOTAL = T["total"]
CAPTIONS = False  # @vatih videos run without subtitles (user, 2026-11-09); True brings the caption track back
IDLE = False  # idle float/bob after landing: tried 2026-11-09, user chose not to use it
ANIM = 1 / 1.2  # every tween and stagger runs 1.2x faster, matching the sped-up VO


def w(n, word, occ=1):
    """Global start time of the occ-th word in line n that starts with `word` (case-insensitive)."""
    k = 0
    for x in T["lines"][n - 1]["words"]:
        if x["w"].lower().strip(",.?!:").startswith(word.lower().strip(",.?!:")):
            k += 1
            if k == occ:
                return x["start"]
    raise KeyError(f"{word!r} not in line {n}")


def line(n):
    return T["lines"][n - 1]


CSS = f"""
@font-face {{ font-family: "Rubik"; src: url("assets/fonts/rubik.woff2") format("woff2"); font-weight: 300 900; }}
.sh {{ position: absolute; inset: 0; overflow: hidden; background: {CREAM}; }}
.grid {{ background-color: {CREAM}; background-image: linear-gradient(rgba(43,33,24,.07) 3px, transparent 3px), linear-gradient(90deg, rgba(43,33,24,.07) 3px, transparent 3px); background-size: 90px 90px; }}
.svg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; }}
.tx {{ position: absolute; left: 90px; width: 900px; text-align: center; color: {INK}; font-family: "Rubik"; font-weight: 900; letter-spacing: -.02em; }}
.tx b {{ color: {RUST}; }}
.chip {{ display: inline-block; width: 110px; height: 110px; border-radius: 28px; background: {RUST}; color: #fff; text-align: center; font: 900 76px/98px "Rubik"; border: 6px solid {INK}; }}
.lab {{ display: inline-block; padding: 16px 28px 18px; border-radius: 22px; background: {PAPER}; color: {INK}; font: 800 52px/1.08 "Rubik"; border: 6px solid {INK}; }}
.lab b {{ color: {RUST}; }}
.tag {{ position: absolute; padding: 14px 26px; border-radius: 18px; background: {INK}; color: #fff; text-align: center; font: 700 36px/1.2 "Open Sans", sans-serif; }}
.card {{ position: absolute; border-radius: 36px; background: {PAPER}; border: 6px solid {INK}; overflow: hidden; box-shadow: 14px 14px 0 rgba(43,33,24,.14); }}
"""


class Scene:
    def __init__(self, sid, t0, t1, captions=True):
        self.id, self.t0, self.t1 = sid, t0, t1
        self.dur = round(t1 - t0, 3)
        self.html, self.js, self.css = [], [], ""
        self.cur_end = self.dur      # local end of the shot being built, for idle motion
        self.idles, self.touched = [], []
        self.no_idle = set()         # selectors that have their own motion after landing

    def L(self, t):
        return round(t - self.t0, 3)

    def shot(self, name, g0, g1, inner, cls="sh"):
        a, b = self.L(g0), self.L(g1)
        self.html.append(f'<div id="{self.id}-{name}" class="clip {cls}" data-start="{max(0, a)}" data-duration="{round(b - max(0, a), 3)}" data-track-index="1">{inner}</div>')
        self.cur_end = b

    def tw(self, sel, frm, to, g, dur=0.4, ease="power3.out", later=False):
        to = dict(to, duration=round(dur * ANIM, 3), ease=ease)
        if later:
            to["immediateRender"] = False
        self.js.append(f'tl.fromTo({json.dumps(sel)}, {json.dumps(frm)}, {json.dumps(to)}, {max(0, self.L(g))});')
        for one in ([sel] if isinstance(sel, str) else sel):
            self.touched.append((one, set(frm) | set(to), max(0, self.L(g))))

    def _idle(self, sel, g, dur, kind):
        if isinstance(sel, str):
            self.idles.append((sel, max(0, self.L(g)) + dur * ANIM, self.cur_end, kind))

    def pop(self, sel, g, dur=0.45, s=3):
        self.tw(sel, {"scale": 0, "transformOrigin": "50% 50%"}, {"scale": 1}, g, dur, f"back.out({s})")
        self._idle(sel, g, dur, "bob")

    def drop(self, sel, g):
        self.tw(sel, {"opacity": 0, "y": -90}, {"opacity": 1, "y": 0}, g, 0.4, "bounce.out")
        self._idle(sel, g, 0.4, "hover")

    def rise(self, sel, g, dy=40, dur=0.4):
        self.tw(sel, {"opacity": 0, "y": dy}, {"opacity": 1, "y": 0}, g, dur)
        self._idle(sel, g, dur, "float")

    def idle_js(self):
        """Gentle motion after an element lands (float / bob / hover). Finite yoyo, so the timeline stays seekable.
        Skipped for no_idle, for elements tweened again on y/rotation after landing, and when under 1.2 s is left."""
        KIND = {"float": (4, 0, 1.0), "bob": (7, 1.6, 0.8), "hover": (6, 0, 0.7)}  # px up, degrees, seconds per half cycle
        out = []
        for i, (sel, start, end, kind) in enumerate(self.idles):
            if sel in self.no_idle or end - start < 1.2:
                continue
            if any(o == sel and t >= start - 0.01 and props & {"y", "rotation"} for o, props, t in self.touched):
                continue
            amp, rot, half = KIND[kind]
            start += 0.05 + (i % 4) * 0.13  # small offsets so neighbours do not move in lockstep
            n = int((end - start) / half) - 1
            if n < 1:
                continue
            frm = {"y": 0}
            to = {"y": -amp, "duration": half, "ease": "sine.inOut", "yoyo": True, "repeat": n, "immediateRender": False}
            if rot:
                frm["rotation"] = 0
                to["rotation"] = rot if i % 2 else -rot
            out.append(f'tl.fromTo({json.dumps(sel)}, {json.dumps(frm)}, {json.dumps(to)}, {round(start, 3)});')
        return out

    def out(self, sel, g, dur=0.25):
        self.tw(sel, {"opacity": 1}, {"opacity": 0}, g, dur, "power1.in", later=True)

    def write(self):
        body = "\n".join(self.html)
        js = "\n        ".join(self.js + (self.idle_js() if IDLE else []))
        doc = f"""<!doctype html>
<!-- Generated by tools/build.py: edit there, not here. Scene {self.id} ({self.t0:.2f}-{self.t1:.2f} s of the film). -->
<html lang="id">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      #{self.id}-root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: {CREAM}; font-family: "Open Sans", sans-serif; }}
      {CSS}
      {self.css}
    </style>
  </head>
  <body>
    <div id="{self.id}-root" data-composition-id="{self.id}" data-start="0" data-duration="{self.dur}" data-width="1080" data-height="1920">
{body}
    </div>
    <script>
      (function () {{
        const tl = gsap.timeline({{ paused: true }});
        {js}
        window.__timelines = window.__timelines || {{}};
        window.__timelines["{self.id}"] = tl;
      }})();
    </script>
  </body>
</html>
"""
        (ROOT / f"compositions/{self.id}.html").write_text(doc, encoding="utf-8")


def svg(inner, vb="0 0 1080 1920", cls="svg", par="xMidYMid meet", extra=""):
    return f'<svg class="{cls}" viewBox="{vb}" preserveAspectRatio="{par}" {extra}>{inner}</svg>'


def tx(id_, html, top, size=96, color=INK, extra=""):
    return f'<div id="{id_}" class="tx" style="top:{top}px;font-size:{size}px;line-height:1.04;color:{color};{extra}">{html}</div>'


SFX = []  # (global time, file, volume, duration or None)


def sfx(t, f, v=0.35, d=None):
    if any(abs(x[0] - round(t, 2)) < 0.02 and x[1] == f for x in SFX):
        return  # the same sound at the same moment once is enough
    SFX.append((round(t, 2), f, v, d))


def typing(t, d=0.6, v=0.3):
    """Keyboard typing under a headline as it appears (series rule: text on screen gets typing)."""
    sfx(t, "typing-cut.mp3", v, min(d, 1.08))  # typing.mp3 opens with 0.4 s of silence; the cut starts on the first keystroke


def key(t, v=0.38):
    """One key press for a chip, label, tag, button or list item popping in."""
    sfx(t, "key-press.mp3", v)




def write_root(S):
    CAP_HOST = (f'      <div id="captions" class="clip" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" '
                f'data-duration="{TOTAL}" data-track-index="5" data-track-kind="captions" data-width="1080" data-height="1920"></div>\n' if CAPTIONS else "")
    hosts = "\n".join(
        f'      <div id="{sc.id}" class="clip" data-composition-id="{sc.id}" data-composition-src="compositions/{sc.id}.html" data-start="{sc.t0}" '
        f'data-duration="{sc.dur}" data-track-index="{i % 2}" data-track-kind="graphics" data-width="1080" data-height="1920"></div>' for i, sc in enumerate(S))
    # a soft whoosh on every cut between scenes
    for sc in S[2:]:
        sfx(sc.t0 - 0.05, "whoosh-short.mp3", 0.28)
    DUR = {"riser-cut.mp3": 2.7, "whoosh-cinematic-cut.mp3": 3.0, "glitch-1-cut.mp3": 0.9, "glitch-2-cut.mp3": 0.6, "impact-bass-2.mp3": 2.59,
           "sparkle.mp3": 1.8, "chime.mp3": 2.5, "ping.mp3": 1.32, "click.mp3": 0.37, "notification.mp3": 2.46, "pop.mp3": 0.72, "whoosh.mp3": 0.57, "whoosh-short.mp3": 0.57, "click-soft.mp3": 0.37, "impact-bass-1.mp3": 2.12, "error.mp3": 1.62, "typing.mp3": 1.5, "typing-cut.mp3": 1.08, "cha-ching-cut.mp3": 1.8, "ui-action-complete.mp3": 1.1, "key-press.mp3": 0.4}
    lanes, rows = [], []  # first free Studio lane per sound, so no two sounds overlap on one track
    for i, (t, f, v, d) in enumerate(sorted(SFX, key=lambda x: x[0])):
        t = max(0, t)
        d = d or DUR[f]
        k = next((j for j, e in enumerate(lanes) if e <= t), None)
        if k is None:
            lanes.append(0)
            k = len(lanes) - 1
        lanes[k] = t + d
        rows.append(f'      <audio id="sfx-{i + 1}" data-start="{t}" data-duration="{d}" data-track-index="{12 + k}" data-volume="{v}" src="assets/sfx/{f}"></audio>')
    aud = "\n".join(rows)
    (ROOT / "index.html").write_text(f"""<!doctype html>
    <html lang="id" data-resolution="portrait">
      <head>
        <meta charset="UTF-8" />
        <meta name="viewport" content="width=1080, height=1920" />
        <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
        <style>
          * {{ margin: 0; padding: 0; box-sizing: border-box; }}
          html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {CREAM}; }}
          #root {{ position: relative; width: 100%; height: 100%; background: {CREAM}; }}
        </style>
      </head>
      <body>
        <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
    {hosts}
    {CAP_HOST}      <audio id="vo" data-start="0" data-duration="{TOTAL}" data-track-index="10" data-volume="1" src="assets/voice/vo.wav"></audio>
    {aud}
        </div>
        <script>
          window.__timelines = window.__timelines || {{}};
          window.__timelines["main"] = gsap.timeline({{ paused: true }});
        </script>
      </body>
    </html>
    """, encoding="utf-8")

"""Generate hand-drawn doodle line SVGs (stroke-based, animatable).

Output: library/icons/doodle/svg/lines/*.svg
Each shape is ONE continuous <path> (except where noted) with pathLength="1",
so a draw-on animation is just stroke-dasharray:1; stroke-dashoffset 1 -> 0.
Colour: stroke="currentColor" (inline SVG takes the CSS color; as <img> it renders black).

Run: python library/tools/doodle_lines.py
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "icons" / "doodle" / "svg" / "lines"
SW = 8  # default stroke width (in viewBox units)


def catmull(pts):
    """Smooth path through points (Catmull-Rom -> cubic Bezier)."""
    if len(pts) < 2:
        return ""
    d = [f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"]
    ext = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1], ext[i], ext[i + 1], ext[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}")
    return " ".join(d)


def polyline(pts):
    """Sharp-cornered path (zigzag, check, arrow heads)."""
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def jit(pts, amt, rng):
    return [(x + rng.uniform(-amt, amt), y + rng.uniform(-amt, amt)) for x, y in pts]


def svg(name, w, h, paths, sw=SW):
    body = "\n".join(
        f'  <path d="{d}" pathLength="1"/>' for d in paths
    )
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'fill="none" stroke="currentColor" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">\n'
        f"{body}\n</svg>\n",
        encoding="utf-8",
    )


def arrow_head(tip, ang, size=26, spread=0.5):
    """Continues the shaft (no new subpath): tip -> left barb -> tip -> right barb."""
    l = (tip[0] - size * math.cos(ang - spread), tip[1] - size * math.sin(ang - spread))
    r = (tip[0] - size * math.cos(ang + spread), tip[1] - size * math.sin(ang + spread))
    return " " + " ".join(f"L{x:.1f} {y:.1f}" for x, y in [l, tip, r])


def main():
    rng = random.Random(7)

    # --- underlines (viewBox 400 wide) ---
    svg("underline-1", 400, 60, [catmull(jit([(12, 36), (100, 30), (200, 28), (300, 30), (388, 24)], 2, rng))])
    svg("underline-2", 400, 70, [catmull(jit(
        [(12, 30), (120, 26), (250, 25), (388, 22), (300, 36), (150, 44), (30, 50)], 2, rng))])
    svg("underline-double", 400, 70, [
        catmull(jit([(12, 24), (130, 20), (260, 20), (388, 16)], 2, rng)),
        catmull(jit([(30, 48), (150, 44), (270, 45), (370, 42)], 2, rng)),
    ])
    wave = [(12 + i * 18.8, 35 + (12 if i % 2 else -12)) for i in range(21)]
    svg("underline-wavy", 400, 70, [catmull(jit(wave, 1.5, rng))])
    svg("underline-swoosh", 400, 80, [catmull(jit([(12, 56), (90, 44), (200, 38), (310, 34), (388, 18)], 2, rng))], sw=10)

    # --- circles / enclosures ---
    def loose_ellipse(cx, cy, rx, ry, turns=1.12, n=40, a0=-2.6, wob=0.04):
        pts = []
        ph1, ph2 = rng.uniform(0, 6.3), rng.uniform(0, 6.3)
        for i in range(n + 1):
            t = a0 + 2 * math.pi * turns * i / n
            # low-frequency wobble only (smooth hand drift, no jagged bumps)
            k = 1 + wob * math.sin(2 * t + ph1) * 0.6 + wob * math.sin(3 * t + ph2) * 0.4 + 0.05 * i / n
            pts.append((cx + rx * k * math.cos(t), cy + ry * k * math.sin(t)))
        return pts

    svg("circle-1", 420, 220, [catmull(loose_ellipse(210, 112, 185, 85))])
    svg("circle-2", 420, 220, [catmull(loose_ellipse(210, 112, 180, 82, turns=2.05, n=70, wob=0.09))])
    svg("circle-round", 240, 240, [catmull(loose_ellipse(120, 122, 98, 96))])

    rect = [(30, 30), (390, 26), (394, 170), (26, 174), (32, 22)]
    svg("box", 420, 200, [polyline(jit(rect, 3, rng))])

    # --- strike / cross ---
    svg("strike", 400, 60, [catmull(jit([(10, 34), (120, 30), (260, 28), (390, 26)], 2, rng))])
    svg("cross-out", 240, 240, [
        polyline(jit([(30, 30), (120, 118), (212, 212)], 3, rng)),
        polyline(jit([(210, 28), (122, 120), (28, 214)], 3, rng)),
    ])
    scrib = []
    for i in range(9):
        x = 20 if i % 2 == 0 else 380
        scrib.append((x + rng.uniform(-8, 8), 30 + i * 12 + rng.uniform(-3, 3)))
    svg("scribble-out", 400, 150, [catmull(scrib)])

    # --- squiggle / zigzag / spiral / loops ---
    sq = [(12 + i * 25, 40 + 18 * math.sin(i * 1.3)) for i in range(16)]
    svg("squiggle", 400, 80, [catmull(jit(sq, 2, rng))])
    zz = [(12 + i * 31.3, 20 if i % 2 else 55) for i in range(13)]
    svg("zigzag", 400, 75, [polyline(jit(zz, 2, rng))])
    sp = []
    for i in range(80):
        t = i / 79 * 3 * 2 * math.pi
        r = 6 + i * 1.15
        sp.append((120 + r * math.cos(t), 120 + r * math.sin(t)))
    svg("spiral", 240, 240, [catmull(sp)])
    loops = []
    for i in range(60):
        t = i / 59 * 5 * 2 * math.pi
        loops.append((20 + i * 6 + 22 * math.cos(t + math.pi), 45 + 22 * math.sin(t + math.pi)))
    svg("loops", 400, 90, [catmull(loops)])

    # --- brackets ---
    brace = [(70, 12), (48, 20), (46, 70), (40, 112), (14, 120), (40, 128), (46, 170), (48, 220), (70, 228)]
    svg("brace-left", 90, 240, [catmull(brace)])
    svg("brace-right", 90, 240, [catmull([(90 - x, y) for x, y in brace])])
    svg("bracket-corner", 120, 120, [polyline(jit([(110, 12), (14, 14), (12, 110)], 2, rng))])

    # --- highlight (thick marker) ---
    svg("highlight", 400, 80, [catmull(jit([(16, 44), (130, 40), (260, 38), (384, 34)], 2, rng))], sw=40)

    # --- arrows (shaft + head in one stroke) ---
    shaft = jit([(20, 150), (90, 70), (190, 40), (300, 60)], 2, rng)
    ang = math.atan2(shaft[-1][1] - shaft[-2][1], shaft[-1][0] - shaft[-2][0])
    svg("arrow-curve", 340, 180, [catmull(shaft) + arrow_head(shaft[-1], ang)])

    lp = []
    for i in range(50):
        t = i / 49
        x = 20 + 300 * t
        y = 110 - 50 * t
        if 0.35 < t < 0.65:
            k = (t - 0.35) / 0.3 * 2 * math.pi
            x += -40 * math.sin(k)
            y += -40 * (1 - math.cos(k)) * 0.8
        lp.append((x, y))
    ang = math.atan2(lp[-1][1] - lp[-3][1], lp[-1][0] - lp[-3][0])
    svg("arrow-loop", 340, 150, [catmull(lp) + arrow_head(lp[-1], ang)])

    st = jit([(20, 60), (150, 56), (290, 52)], 2, rng)
    svg("arrow-straight", 320, 110, [catmull(st) + arrow_head(st[-1], math.atan2(-4, 140))])

    dn = jit([(60, 10), (40, 70), (55, 130), (60, 190)], 2, rng)
    ang = math.atan2(dn[-1][1] - dn[-2][1], dn[-1][0] - dn[-2][0])
    svg("arrow-down-curve", 120, 210, [catmull(dn) + arrow_head(dn[-1], ang)])

    # --- marks ---
    svg("check", 200, 160, [polyline(jit([(20, 86), (70, 136), (180, 22)], 2, rng))], sw=10)
    svg("emphasis", 140, 140, [
        polyline([(20, 90), (54, 100)]),
        polyline([(36, 46), (66, 76)]),
        polyline([(84, 18), (92, 58)]),
    ])
    star = []
    for i in range(11):
        r = 90 if i % 2 == 0 else 38
        t = -math.pi / 2 + i * math.pi / 5
        star.append((110 + r * math.cos(t), 110 + r * math.sin(t)))
    svg("star", 220, 220, [polyline(jit(star, 3, rng))])
    burst = []
    for i in range(12):
        t = i * math.pi / 6
        burst.append(polyline([(110 + 45 * math.cos(t), 110 + 45 * math.sin(t)),
                               (110 + 92 * math.cos(t), 110 + 92 * math.sin(t))]))
    svg("burst", 220, 220, burst)

    print(f"wrote {len(list(OUT.glob('*.svg')))} svgs to {OUT}")


if __name__ == "__main__":
    main()

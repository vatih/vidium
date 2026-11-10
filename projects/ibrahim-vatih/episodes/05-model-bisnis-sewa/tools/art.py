"""Flat 2D drawing pieces (SVG strings) shared by every scene of this episode.
Style: cream background, thick ink outlines (6 px), orange/yellow/cream fills, Rubik for lettering."""

INK = "#2b2118"
CREAM = "#f3ead2"
PAPER = "#fdf9da"
ORANGE = "#ff7a1a"
RUST = "#d4560a"
YELLOW = "#ffc83d"
GROUND = "#e6d3a8"
SKIN = "#e8b48a"
RED = "#e0402a"
GREEN = "#3fa66b"


def building(x, base, w, h, fill, win=None, sw=6, roof=True):
    win = win or ("#fff6d6" if fill != PAPER else YELLOW)
    s = f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{INK}" stroke-width="{sw}"/>'
    if roof:
        s += f'<rect x="{x-6}" y="{base-h-14}" width="{w+12}" height="18" rx="5" fill="{INK}"/>'
    cols = max(1, int(w // 60))
    gx = w / (cols + 1)
    r = 0
    while True:
        wy = base - h + 40 + r * 70
        if wy + 40 >= base - 30:
            break
        for c in range(cols):
            s += f'<rect x="{x + gx * (c + 1) - 14:.0f}" y="{wy}" width="28" height="38" rx="4" fill="{win}"/>'
        r += 1
    return s


def city(prefix, npins=10):
    """Skyline in 1080x1920 coords (ground at y=1520). Returns (svg, pin ids)."""
    back = [(40, 120, 420), (170, 140, 520), (320, 110, 380), (440, 150, 560), (600, 120, 440), (730, 140, 500), (880, 150, 420)]
    mid = [(0, 150, 420, YELLOW), (160, 130, 330, PAPER), (300, 160, 470, ORANGE), (470, 120, 300, PAPER), (600, 150, 400, YELLOW), (760, 130, 350, ORANGE), (900, 170, 440, PAPER)]
    front = [(-20, 170, 300, PAPER), (160, 150, 380, ORANGE), (320, 180, 260, YELLOW), (510, 160, 340, PAPER), (680, 150, 280, ORANGE), (840, 170, 360, YELLOW)]
    s = f'<rect x="-200" y="1520" width="1480" height="600" fill="{GROUND}"/><rect x="-200" y="1514" width="1480" height="12" fill="{INK}"/>'
    tops = []
    for x, w, h in back:
        s += building(x, 1240, w, h, "#eadfc2", "#f7f0dc", sw=4)
    for base, row in ((1380, mid), (1520, front)):
        for x, w, h, f in row:
            s += building(x, base, w, h, f)
            tops.append((x + w / 2, base - h - 14))
    ids = []
    for i, (cx, ty) in enumerate(tops[:npins]):
        pid = f"{prefix}-pin{i}"
        ids.append(pid)
        s += pin(pid, cx, ty)
    return s, ids


def pin(pid, x, y, color=RUST):
    return (f'<g transform="translate({x:.0f},{y:.0f})"><g id="{pid}">'
            f'<path d="M0 0 C-30 -40 -40 -55 -40 -78 A40 40 0 1 1 40 -78 C40 -55 30 -40 0 0Z" fill="{color}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="0" cy="-80" r="15" fill="{PAPER}"/></g></g>')


def person(pid, x, base, body, scale=1.0, hair=INK, head=SKIN, mood="smile"):
    """Standing figure, feet at (x, base). Outer g places it; #pid is free for GSAP; .bob inside for walking."""
    face = {
        "smile": f'<path d="M-14 -222 Q0 -208 14 -222" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>',
        "sad": f'<path d="M-14 -212 Q0 -226 14 -212" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>',
        "flat": f'<path d="M-12 -216 H12" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>',
    }[mood]
    return (f'<g transform="translate({x},{base}) scale({scale})"><g id="{pid}"><g class="bob">'
            f'<rect x="-34" y="-190" width="68" height="120" rx="30" fill="{body}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-28" y="-80" width="22" height="80" rx="10" fill="{INK}"/><rect x="6" y="-80" width="22" height="80" rx="10" fill="{INK}"/>'
            f'<circle cx="0" cy="-232" r="40" fill="{head}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-42 -236 Q0 -300 42 -236 Q20 -258 -42 -236Z" fill="{hair}"/>'
            f'<circle cx="-13" cy="-238" r="5" fill="{INK}"/><circle cx="13" cy="-238" r="5" fill="{INK}"/>{face}'
            f'</g></g></g>')


def shop(prefix, sign="WARUNG", closing=True):
    """The warung, 1080x1920 coords, standing on y=1500 between x 210 and 870."""
    stripes = "".join(
        f'<path d="M{240+i*75} 930 h75 v70 a37.5 37.5 0 0 1 -75 0Z" fill="{ORANGE if i % 2 == 0 else PAPER}" stroke="{INK}" stroke-width="6"/>'
        for i in range(8))
    s = f'''<rect x="240" y="930" width="600" height="570" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>
<rect x="210" y="780" width="660" height="150" rx="14" fill="{INK}"/>
<text x="540" y="882" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="78" fill="{YELLOW}">{sign}</text>
{stripes}
<rect x="290" y="1080" width="260" height="230" rx="10" fill="#f7e6b8" stroke="{INK}" stroke-width="6"/>
<rect x="300" y="1170" width="240" height="10" fill="{INK}"/><rect x="300" y="1240" width="240" height="10" fill="{INK}"/>
<rect x="320" y="1125" width="40" height="45" rx="6" fill="{ORANGE}"/><rect x="375" y="1135" width="40" height="35" rx="6" fill="{YELLOW}"/><rect x="440" y="1120" width="40" height="50" rx="6" fill="{RUST}"/>
<rect x="330" y="1195" width="50" height="45" rx="6" fill="{YELLOW}"/><rect x="400" y="1200" width="40" height="40" rx="6" fill="{ORANGE}"/><rect x="460" y="1190" width="50" height="50" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>
<rect x="610" y="1100" width="180" height="400" rx="8" fill="{ORANGE}" stroke="{INK}" stroke-width="6"/>
<circle cx="760" cy="1310" r="10" fill="{INK}"/>'''
    if closing:
        s += f'''<rect x="625" y="1150" width="150" height="90" rx="10" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>
<text x="700" y="1192" text-anchor="middle" font-family="Rubik" font-weight="800" font-size="30" fill="{INK}">TUTUP</text>
<text x="700" y="1226" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="30" fill="{RUST}">16.00</text>'''
    return s


def car(cid, x, base, color=RUST):
    return f'''<g transform="translate({x},{base})"><g id="{cid}">
<path d="M-200 -40 v-70 a20 20 0 0 1 20 -20 h60 l50 -70 h160 l50 70 h40 a20 20 0 0 1 20 20 v70Z" fill="{color}" stroke="{INK}" stroke-width="6"/>
<path d="M-100 -132 l38 -52 h60 v52Z M10 -132 v-52 h60 l38 52Z" fill="#cfe6f0" stroke="{INK}" stroke-width="5"/>
<circle cx="-120" cy="-30" r="38" fill="{INK}"/><circle cx="-120" cy="-30" r="14" fill="{PAPER}"/>
<circle cx="120" cy="-30" r="38" fill="{INK}"/><circle cx="120" cy="-30" r="14" fill="{PAPER}"/></g></g>'''


def tower(prefix, x, base, w, floors, fh=90, fill=ORANGE):
    """A tower made of floor blocks #prefix-f0.. (bottom first) so it can grow floor by floor."""
    s = ""
    for i in range(floors):
        y = base - (i + 1) * fh
        wins = "".join(f'<rect x="{x + 22 + k * ((w - 44 - 30) / 3):.0f}" y="{y + 22}" width="30" height="{fh - 44}" rx="4" fill="#fff6d6"/>' for k in range(4))
        s += (f'<g id="{prefix}-f{i}"><rect x="{x}" y="{y}" width="{w}" height="{fh}" fill="{fill}" stroke="{INK}" stroke-width="6"/>{wins}</g>')
    return s


def check(cid, x, y, r=70):
    return (f'<g transform="translate({x},{y})"><g id="{cid}"><circle r="{r}" fill="{GREEN}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M{-r*0.45:.0f} 0 L{-r*0.1:.0f} {r*0.35:.0f} L{r*0.5:.0f} {-r*0.35:.0f}" fill="none" stroke="#fff" stroke-width="{r*0.22:.0f}" stroke-linecap="round" stroke-linejoin="round"/></g></g>')


def heart(hid, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{hid}">'
            f'<path d="M0 30 C-60 -10 -40 -60 0 -30 C40 -60 60 -10 0 30Z" fill="{RED}" stroke="{INK}" stroke-width="5"/></g></g>')


def scale_bar(prefix, y=1250, label_l="warung", label_r="gedung"):
    """Horizontal scale from a small shop icon to a tower icon. Marker #prefix-mk moves along x (140..940)."""
    return f'''<g id="{prefix}-bar">
<rect x="140" y="{y-14}" width="800" height="28" rx="14" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>
{''.join(f'<rect x="{140 + k*100 - 3}" y="{y-34}" width="6" height="20" fill="{INK}"/>' for k in range(1, 8))}
<g transform="translate(140,{y+70})"><rect x="-50" y="0" width="100" height="70" fill="{PAPER}" stroke="{INK}" stroke-width="5"/><rect x="-60" y="-14" width="120" height="22" rx="6" fill="{ORANGE}" stroke="{INK}" stroke-width="5"/></g>
<text x="140" y="{y+190}" text-anchor="middle" font-family="Rubik" font-weight="800" font-size="40" fill="{INK}">{label_l}</text>
<g transform="translate(940,{y+40})"><rect x="-35" y="0" width="70" height="130" fill="{ORANGE}" stroke="{INK}" stroke-width="5"/><rect x="-20" y="15" width="14" height="18" fill="#fff6d6"/><rect x="6" y="15" width="14" height="18" fill="#fff6d6"/><rect x="-20" y="50" width="14" height="18" fill="#fff6d6"/><rect x="6" y="50" width="14" height="18" fill="#fff6d6"/></g>
<text x="940" y="{y+220}" text-anchor="middle" font-family="Rubik" font-weight="800" font-size="40" fill="{INK}">{label_r}</text>
</g>'''


def marker(mid, y=1250, color=RUST, x=140):
    return (f'<g transform="translate({x},{y})"><g id="{mid}">'
            f'<path d="M0 -20 L-34 -70 H34Z" fill="{color}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="0" cy="-104" r="38" fill="{color}" stroke="{INK}" stroke-width="6"/></g></g>')


# ---- episode 03 pieces --------------------------------------------------------------------------------------
BLUE = "#3d7fc4"
WATER = "#8fc3e8"
DEEP = "#2f5f93"


def box(bid, x, y, s=1.0, fill=ORANGE, label="PRODUK"):
    """A product box, centred on (x, y) bottom. #bid is free for GSAP."""
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{bid}">'
            f'<path d="M-120 -40 L0 -100 L120 -40 L0 20Z" fill="{YELLOW}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-120 -40 V120 L0 180 V20Z" fill="{fill}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M120 -40 V120 L0 180 V20Z" fill="{RUST}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<text x="-60" y="78" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="24" fill="{PAPER}" transform="skewY(26.5)">{label}</text>'
            f'</g></g>')


def price(pid, x, y, text, fill=PAPER, color=INK):
    return (f'<g transform="translate({x},{y})"><g id="{pid}">'
            f'<path d="M-90 -40 H60 L100 0 L60 40 H-90Z" fill="{fill}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<circle cx="60" cy="0" r="9" fill="{INK}"/>'
            f'<text x="-15" y="14" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="40" fill="{color}">{text}</text></g></g>')


def stamp(sid, x, y, text, color=RED, w=300, rot=-10, size=64):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><g id="{sid}">'
            f'<rect x="{-w/2}" y="-55" width="{w}" height="110" rx="18" fill="none" stroke="{color}" stroke-width="12"/>'
            f'<text x="0" y="{size*0.36:.0f}" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="{size}" fill="{color}">{text}</text></g></g>')


def gear(gid, x, y, r=90, fill=YELLOW, teeth=10):
    t = "".join(f'<rect x="-14" y="{-r-26}" width="28" height="36" rx="6" fill="{fill}" stroke="{INK}" stroke-width="5" transform="rotate({k*360/teeth})"/>' for k in range(teeth))
    return (f'<g transform="translate({x},{y})"><g id="{gid}">{t}<circle r="{r}" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<circle r="{r*0.32:.0f}" fill="{PAPER}" stroke="{INK}" stroke-width="6"/></g></g>')


def dumbbell(did, x, y, s=1.0, fill=RUST):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{did}">'
            f'<rect x="-110" y="-12" width="220" height="24" rx="10" fill="{INK}"/>'
            f'<rect x="-130" y="-60" width="40" height="120" rx="12" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="90" y="-60" width="40" height="120" rx="12" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-170" y="-40" width="36" height="80" rx="10" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="134" y="-40" width="36" height="80" rx="10" fill="{fill}" stroke="{INK}" stroke-width="6"/></g></g>')


def eye(eid, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{eid}">'
            f'<path d="M-160 0 Q0 -130 160 0 Q0 130 -160 0Z" fill="{PAPER}" stroke="{INK}" stroke-width="8"/>'
            f'<circle r="62" fill="{BLUE}" stroke="{INK}" stroke-width="8"/><circle r="26" fill="{INK}"/><circle cx="18" cy="-18" r="10" fill="#fff"/></g></g>')


def lock(lid, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{lid}">'
            f'<path d="M-50 -20 V-60 A50 50 0 0 1 50 -60 V-20" fill="none" stroke="{INK}" stroke-width="18"/>'
            f'<rect x="-80" y="-30" width="160" height="130" rx="20" fill="{YELLOW}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="0" cy="25" r="16" fill="{INK}"/><rect x="-6" y="30" width="12" height="40" rx="5" fill="{INK}"/></g></g>')


def brick(bid, x, y, fill=RUST):
    return f'<g transform="translate({x},{y})"><g id="{bid}"><rect x="-70" y="-34" width="140" height="68" rx="8" fill="{fill}" stroke="{INK}" stroke-width="6"/></g></g>'


def numchip(cid, x, y, n, s=1.0, fill=RUST):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{cid}"><rect x="-55" y="-55" width="110" height="110" rx="26" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<text x="0" y="28" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="78" fill="#fff">{n}</text></g></g>')


# ---- episode 04 pieces --------------------------------------------------------------------------------------
def podium(prefix, cx=540, base=1500, w=240):
    """Three blocks 2-1-3 with ids prefix-p1/p2/p3 (inner groups)."""
    s = ""
    for n, dx, h, fill in ((2, -w, 260, YELLOW), (1, 0, 380, ORANGE), (3, w, 180, PAPER)):
        x = cx + dx - w / 2
        s += (f'<g id="{prefix}-p{n}"><rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
              f'<text x="{x + w/2}" y="{base - h + 110}" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="100" fill="{INK}">{n}</text></g>')
    return s


def cup(cid, x, y, s=1.0, fill=RED, label="MIE"):
    """Generic noodle cup, bottom centre at (x, y)."""
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{cid}">'
            f'<path d="M-80 -220 L80 -220 L62 0 L-62 0Z" fill="{fill}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-92" y="-246" width="184" height="30" rx="10" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-74" y="-150" width="148" height="56" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>'
            f'<text x="0" y="-108" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="38" fill="{INK}">{label}</text></g></g>')


def pouch(pid, x, y, s=1.0, fill=BLUE, label="DETERJEN"):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{pid}">'
            f'<path d="M-85 -240 H85 L95 -20 Q95 0 75 0 H-75 Q-95 0 -95 -20Z" fill="{fill}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-85" y="-250" width="170" height="26" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>'
            f'<circle cx="0" cy="-120" r="52" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>'
            f'<text x="0" y="-108" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="26" fill="{INK}">{label}</text></g></g>')


def bottle(bid, x, y, s=1.0, fill=GREEN, label="SABUN"):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{bid}">'
            f'<rect x="-22" y="-280" width="44" height="40" rx="8" fill="{INK}"/>'
            f'<path d="M-70 -200 Q-70 -240 -30 -244 H30 Q70 -240 70 -200 V-12 Q70 0 58 0 H-58 Q-70 0 -70 -12Z" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-56" y="-150" width="112" height="60" rx="8" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>'
            f'<text x="0" y="-110" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="30" fill="{INK}">{label}</text></g></g>')


def coin(cid, x, y, r=34):
    return (f'<g transform="translate({x},{y})"><g id="{cid}"><circle r="{r}" fill="{YELLOW}" stroke="{INK}" stroke-width="5"/>'
            f'<text x="0" y="{r*0.36:.0f}" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="{r:.0f}" fill="{RUST}">$</text></g></g>')


def truck(tid, x, base, s=1.0, color=ORANGE):
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{tid}">'
            f'<rect x="-220" y="-230" width="300" height="190" rx="12" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M80 -170 H170 L220 -110 V-40 H80Z" fill="{color}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M100 -155 H160 L195 -112 H100Z" fill="#cfe6f0" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="-140" cy="-30" r="36" fill="{INK}"/><circle cx="-140" cy="-30" r="13" fill="{PAPER}"/>'
            f'<circle cx="140" cy="-30" r="36" fill="{INK}"/><circle cx="140" cy="-30" r="13" fill="{PAPER}"/>'
            f'<rect x="-190" y="-200" width="70" height="60" rx="6" fill="{RED}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-110" y="-200" width="70" height="60" rx="6" fill="{BLUE}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="-30" y="-200" width="70" height="60" rx="6" fill="{GREEN}" stroke="{INK}" stroke-width="4"/></g></g>')


def bubble(bid, x, y, text, w=420, size=44, tail="left"):
    tx_ = -w / 2 + 60 if tail == "left" else w / 2 - 60
    return (f'<g transform="translate({x},{y})"><g id="{bid}">'
            f'<rect x="{-w/2}" y="-70" width="{w}" height="120" rx="30" fill="#fff" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M{tx_-20} 48 L{tx_} 100 L{tx_+20} 48" fill="#fff" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="{tx_-17}" y="40" width="34" height="14" fill="#fff"/>'
            f'<text x="0" y="{size*0.12:.0f}" text-anchor="middle" font-family="Rubik" font-weight="800" font-size="{size}" fill="{INK}">{text}</text></g></g>')


def factory(fid, x, base, s=1.0):
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{fid}">'
            f'<path d="M-130 0 V-150 L-70 -200 V-150 L-10 -200 V-150 L50 -200 V-150 H130 V0Z" fill="{PAPER}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="70" y="-290" width="40" height="140" fill="{RUST}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-100" y="-110" width="50" height="50" fill="#cfe6f0" stroke="{INK}" stroke-width="4"/><rect x="-20" y="-110" width="50" height="50" fill="#cfe6f0" stroke="{INK}" stroke-width="4"/></g></g>')


def plant(pid, x, base, s=1.0):
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{pid}">'
            f'<rect x="-6" y="-180" width="12" height="180" fill="{GREEN}"/>'
            f'<ellipse cx="-40" cy="-110" rx="44" ry="20" fill="{GREEN}" stroke="{INK}" stroke-width="5" transform="rotate(-30 -40 -110)"/>'
            f'<ellipse cx="40" cy="-150" rx="44" ry="20" fill="{GREEN}" stroke="{INK}" stroke-width="5" transform="rotate(30 40 -150)"/>'
            f'<rect x="-70" y="-10" width="140" height="10" rx="5" fill="{INK}"/></g></g>')


def pack(pid, x, y, s=1.0, fill=YELLOW, label="MIE"):
    """Generic instant-noodle pillow pack (landscape, crimped ends), bottom centre at (x, y). No real brand look."""
    crimp = lambda x0: (f'<rect x="{x0}" y="-184" width="30" height="178" rx="6" fill="{fill}" stroke="{INK}" stroke-width="5"/>'
                        + "".join(f'<path d="M{x0 + 7 + k * 8} -176 V-14" stroke="{INK}" stroke-width="2" opacity=".5"/>' for k in range(3)))
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{pid}">'
            + crimp(-160) + crimp(130)
            + f'<rect x="-134" y="-190" width="268" height="190" rx="14" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-62" y="-172" width="124" height="44" rx="10" fill="{RUST}" stroke="{INK}" stroke-width="4"/>'
            f'<text x="0" y="-139" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="30" fill="#fff">{label}</text>'
            f'<path d="M-60 -92 q10 -18 20 0 t20 0 t20 0 t20 0 t20 0 t20 0" fill="none" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M44 -116 L90 -80 M58 -120 L102 -86" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M-78 -86 H78 A78 56 0 0 1 -78 -86 Z" fill="{RED}" stroke="{INK}" stroke-width="5"/></g></g>')


# ---- episode 05 pieces (rental) -----------------------------------------------------------------------------
GREY = "#9a8f80"


def camera(cid, x, y, s=1.0, fill=INK):
    """Generic mirrorless camera, centre at (x, y)."""
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{cid}">'
            f'<rect x="-60" y="-118" width="80" height="40" rx="10" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-150" y="-90" width="300" height="180" rx="28" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-150" y="-30" width="300" height="70" fill="{GREY}" opacity=".35"/>'
            f'<circle cx="10" cy="0" r="70" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="10" cy="0" r="46" fill="#3a5f7e" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="24" cy="-14" r="12" fill="#fff" opacity=".8"/>'
            f'<rect x="96" y="-74" width="34" height="20" rx="6" fill="{RED}"/></g></g>')


def tent(tid, x, base, s=1.0, fill=GREEN):
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{tid}">'
            f'<path d="M-160 0 L0 -220 L160 0Z" fill="{fill}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M0 -220 L-50 0 H50Z" fill="{INK}" opacity=".75"/>'
            f'<path d="M0 -220 V-250" stroke="{INK}" stroke-width="6" stroke-linecap="round"/></g></g>')


def dress(did, x, base, s=1.0, fill="#e85a9b"):
    """Kebaya / gown on a hanger."""
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{did}">'
            f'<path d="M0 -270 q-14 -2 -14 -16 q0 -14 14 -14 q14 0 14 14" fill="none" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-70 -230 L0 -258 L70 -230" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M-46 -236 L-70 -150 L-34 -140 L-110 0 H110 L34 -140 L70 -150 L46 -236 Q0 -200 -46 -236Z" fill="{fill}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-34 -140 H34" stroke="{YELLOW}" stroke-width="10"/></g></g>')


def stroller(sid, x, base, s=1.0, fill=BLUE):
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{sid}">'
            f'<path d="M-110 -110 A110 110 0 0 1 0 -220 V-110Z" fill="{fill}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-120 -110 H90 Q90 -50 30 -50 H-60 Q-120 -50 -120 -110Z" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M90 -110 L140 -210 H170" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="-70" cy="-22" r="22" fill="{INK}"/><circle cx="50" cy="-22" r="22" fill="{INK}"/></g></g>')


def speaker(sid, x, base, s=1.0, fill=ORANGE):
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{sid}">'
            f'<rect x="-80" y="-250" width="160" height="250" rx="16" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="0" cy="-185" r="30" fill="{INK}"/><circle cx="0" cy="-185" r="12" fill="{GREY}"/>'
            f'<circle cx="0" cy="-80" r="52" fill="{INK}"/><circle cx="0" cy="-80" r="20" fill="{GREY}"/></g></g>')


def phone(pid, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{pid}">'
            f'<rect x="-70" y="-130" width="140" height="260" rx="24" fill="{INK}"/>'
            f'<rect x="-56" y="-108" width="112" height="210" rx="10" fill="#cfe6f0"/>'
            f'<rect x="-20" y="110" width="40" height="8" rx="4" fill="{GREY}"/></g></g>')


def arrow_down(aid, x, y, s=1.0, fill=RED):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{aid}">'
            f'<path d="M-26 -80 H26 V0 H60 L0 70 L-60 0 H-26Z" fill="{fill}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g></g>')


def idcard(iid, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{iid}">'
            f'<rect x="-110" y="-70" width="220" height="140" rx="16" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
            f'<circle cx="-50" cy="-8" r="26" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-86 50 Q-50 10 -14 50" fill="{BLUE}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="10" y="-30" width="80" height="12" rx="6" fill="{INK}"/><rect x="10" y="0" width="60" height="12" rx="6" fill="{GREY}"/>'
            f'<rect x="10" y="28" width="70" height="12" rx="6" fill="{GREY}"/></g></g>')


def clapper(cid, x, y, s=1.0):
    """Film clapperboard (production house)."""
    stripes = "".join(f'<path d="M{-120 + k * 60} -80 l30 0 l-20 -50 l-30 0Z" fill="{PAPER}"/>' for k in range(4))
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{cid}">'
            f'<rect x="-130" y="-80" width="260" height="170" rx="10" fill="{INK}"/>'
            f'<path d="M-130 -80 L130 -80 L118 -140 L-142 -140Z" fill="{INK}" stroke="{INK}" stroke-width="6"/>{stripes}'
            f'<rect x="-100" y="-40" width="200" height="12" rx="6" fill="{PAPER}"/><rect x="-100" y="0" width="140" height="12" rx="6" fill="{PAPER}"/>'
            f'<rect x="-100" y="40" width="170" height="12" rx="6" fill="{PAPER}"/></g></g>')


def lamp(lid, x, base, s=1.0):
    """Studio light on a stand."""
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{lid}">'
            f'<path d="M0 -260 V0 M0 -30 L-60 0 M0 -30 L60 0" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
            f'<rect x="-70" y="-340" width="140" height="100" rx="14" fill="{YELLOW}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-52" y="-322" width="104" height="64" rx="8" fill="#fff6d6"/></g></g>')


def office(oid, x, base, s=1.0, fill=PAPER, label=""):
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{oid}">' + building(-110, 0, 220, 300, fill)
            + (f'<rect x="-100" y="-370" width="200" height="56" rx="12" fill="{INK}"/>'
               f'<text x="0" y="-330" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="32" fill="{YELLOW}">{label}</text>' if label else "")
            + '</g></g>')

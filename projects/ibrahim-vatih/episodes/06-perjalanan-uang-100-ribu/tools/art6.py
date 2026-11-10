"""Episode 06 pieces (journey of a banknote). The note is a generic red drawing: no portrait, no emblem, no real-note design."""
from art import BLUE, CREAM, GREEN, GREY, GROUND, INK, ORANGE, PAPER, RED, RUST, YELLOW

MONEY = "#e8706a"
MONEY_D = "#b8403a"


def note(nid, x, y, s=1.0, worn=False, rot=0):
    """Generic red Rp100.000 note centred at (x, y): 300x150."""
    fill = "#d9a39d" if worn else MONEY
    wr = (f'<path d="M-60 -75 L-40 75 M70 -75 L50 75" stroke="{INK}" stroke-width="3" opacity=".35"/>'
          f'<path d="M150 -75 L120 -75 L150 -45Z" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>') if worn else ""
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})"><g id="{nid}">'
            f'<rect x="-150" y="-75" width="300" height="150" rx="14" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-132" y="-57" width="264" height="114" rx="8" fill="none" stroke="{MONEY_D}" stroke-width="4" stroke-dasharray="10 6"/>'
            f'<circle cx="-90" cy="0" r="30" fill="{PAPER}" opacity=".55" stroke="{MONEY_D}" stroke-width="4"/>'
            f'<text x="34" y="-4" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="34" fill="{INK}">100.000</text>'
            f'<text x="34" y="32" text-anchor="middle" font-family="Rubik" font-weight="800" font-size="24" fill="{INK}">RUPIAH</text>'
            f'{wr}</g></g>')


def bank_bi(bid, x, base, s=1.0, label="BANK INDONESIA"):
    """Columned bank; the label sits on a dark frieze band under the roof, with room around it."""
    cols = "".join(f'<rect x="{-150 + k * 66}" y="-180" width="34" height="150" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>' for k in range(5))
    fs = 30 if len(label) > 4 else 40
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{bid}">'
            f'<rect x="-200" y="-30" width="400" height="30" fill="{GROUND}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-180" y="-240" width="360" height="212" fill="{YELLOW}" stroke="{INK}" stroke-width="6"/>{cols}'
            f'<rect x="-180" y="-250" width="360" height="62" fill="{INK}"/>'
            f'<text x="0" y="{-219 + fs * 0.36:.0f}" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="{fs}" fill="{YELLOW}">{label}</text>'
            f'<path d="M-210 -250 L0 -350 L210 -250Z" fill="{ORANGE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g></g>')


def doc(did, x, y, s=1.0, title="UU", sub="MATA UANG"):
    lines = "".join(f'<rect x="-80" y="{20 + k * 30}" width="{160 - (k % 2) * 40}" height="10" rx="5" fill="{GREY}"/>' for k in range(4))
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{did}">'
            f'<path d="M-110 -150 H60 L110 -100 V150 H-110Z" fill="{PAPER}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M60 -150 V-100 H110" fill="none" stroke="{INK}" stroke-width="6"/>'
            f'<text x="0" y="-60" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="64" fill="{RUST}">{title}</text>'
            f'<text x="0" y="-12" text-anchor="middle" font-family="Rubik" font-weight="800" font-size="30" fill="{INK}">{sub}</text>{lines}</g></g>')


def press(pid, x, base, s=1.0):
    """Printing press; rollers #pid-r0..2 can spin."""
    rol = "".join(f'<g transform="translate({-110 + k * 110},-170)"><g id="{pid}-r{k}"><circle r="46" fill="{GREY}" stroke="{INK}" stroke-width="6"/>'
                  f'<path d="M-46 0 H46 M0 -46 V46" stroke="{INK}" stroke-width="5"/></g></g>' for k in range(3))
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{pid}">'
            f'<rect x="-210" y="-280" width="420" height="230" rx="18" fill="{BLUE}" stroke="{INK}" stroke-width="6"/>{rol}'
            f'<rect x="-250" y="-60" width="500" height="60" rx="10" fill="{INK}"/>'
            f'<rect x="-190" y="-110" width="380" height="24" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="4"/></g></g>')


def cotton(cid, x, y, s=1.0):
    puffs = "".join(f'<circle cx="{dx}" cy="{dy}" r="34" fill="#fff" stroke="{INK}" stroke-width="5"/>' for dx, dy in ((-30, -10), (30, -10), (0, -40), (0, 14)))
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{cid}">'
            f'<path d="M0 30 V150" stroke="{GREEN}" stroke-width="10"/><path d="M-40 40 L0 60 L40 40 L20 20 L-20 20Z" fill="{GREEN}" stroke="{INK}" stroke-width="5"/>{puffs}</g></g>')


def ship(sid, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{sid}">'
            f'<path d="M-200 -40 H200 L150 50 H-150Z" fill="{RED}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="-120" y="-120" width="160" height="80" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="60" y="-100" width="90" height="60" fill="{YELLOW}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-40" y="-170" width="30" height="50" fill="{INK}"/></g></g>')


def plane(pid, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{pid}">'
            f'<path d="M-200 0 Q-200 -36 -150 -36 H170 Q210 -36 220 0 Q210 30 170 30 H-150 Q-200 30 -200 0Z" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
            f'<path d="M-20 -20 L-90 -130 H-40 L60 -20Z M-20 20 L-90 120 H-40 L60 20Z" fill="{BLUE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-170 -30 L-210 -110 H-170 L-120 -30Z" fill="{ORANGE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g></g>')


def atm(aid, x, base, s=1.0):
    keys = "".join(f'<rect x="{-80 + (k % 3) * 56}" y="{-210 + (k // 3) * 36}" width="44" height="26" rx="6" fill="{PAPER}"/>' for k in range(9))
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{aid}">'
            f'<rect x="-120" y="-400" width="240" height="400" rx="20" fill="{BLUE}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-90" y="-360" width="180" height="120" rx="10" fill="#cfe6f0" stroke="{INK}" stroke-width="5"/>'
            f'<text x="0" y="-284" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="48" fill="{INK}">ATM</text>{keys}'
            f'<rect x="-90" y="-80" width="180" height="20" rx="6" fill="{INK}"/></g></g>')


def shredder(sid, x, base, s=1.0):
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{sid}">'
            f'<rect x="-180" y="-300" width="360" height="160" rx="18" fill="{GREY}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-140" y="-300" width="280" height="22" fill="{INK}"/>'
            f'<path d="M-170 -140 L-150 0 H150 L170 -140Z" fill="{PAPER}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
            f'<text x="0" y="-205" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="40" fill="{INK}">RACIK</text></g></g>')


def sorter(sid, x, base, s=1.0):
    return (f'<g transform="translate({x},{base}) scale({s})"><g id="{sid}">'
            f'<rect x="-230" y="-260" width="460" height="260" rx="20" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>'
            f'<rect x="-200" y="-230" width="200" height="90" rx="10" fill="#cfe6f0" stroke="{INK}" stroke-width="5"/>'
            f'<text x="-100" y="-172" text-anchor="middle" font-family="Rubik" font-weight="900" font-size="34" fill="{INK}">SORTIR</text>'
            f'<circle cx="80" cy="-185" r="22" fill="{GREEN}" stroke="{INK}" stroke-width="5"/><circle cx="150" cy="-185" r="22" fill="{RED}" stroke="{INK}" stroke-width="5"/>'
            f'<rect x="-200" y="-110" width="400" height="40" rx="10" fill="{INK}"/></g></g>')


def bolt(bid, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{bid}">'
            f'<path d="M20 -110 L-60 10 H0 L-20 110 L60 -10 H0Z" fill="{YELLOW}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g></g>')


def lens(lid, x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{lid}">'
            f'<circle r="70" fill="#cfe6f0" fill-opacity=".5" stroke="{INK}" stroke-width="10"/>'
            f'<path d="M50 50 L120 120" stroke="{INK}" stroke-width="22" stroke-linecap="round"/></g></g>')


def bundle(bid, x, y, s=1.0):
    st = "".join(f'<rect x="-150" y="{-60 + k * 14}" width="300" height="150" rx="12" fill="{MONEY}" stroke="{INK}" stroke-width="4"/>' for k in range(4))
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{bid}">{st}'
            f'<rect x="-30" y="-64" width="60" height="200" fill="{PAPER}" stroke="{INK}" stroke-width="4"/></g></g>')

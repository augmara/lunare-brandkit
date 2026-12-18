import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
"""Design concepts for the swing tag back (55 x 100 mm): name and origin at the top, care symbols, a sample QR in the open space, social icons at the foot.
Usage: python3 -I tag_back_concepts.py      Writes ../tag-back-concepts/ (one sheet PNG plus a PNG per concept and colourway)."""
import subprocess, shutil
from kitlib import *
import items as I

DEST = os.path.normpath(f'{HERE}/../tag-back-concepts')
TMP = f'{OUT}/build'; os.makedirs(TMP, exist_ok=True)
W, H = 55, 100
HOLE = (W / 2, 7)        # punch hole, shown on the sheet only

def sample_qr(cx, cy, size, ink, n=25, seed=7):
    """A QR-like placeholder (finder squares, timing lines, seeded random modules), size mm square centred on (cx, cy).
    For layout only: it does not encode anything and will not scan."""
    import random
    rnd = random.Random(seed); m = size / n; x0, y0 = cx - size / 2, cy - size / 2
    grid = [[rnd.random() < 0.5 for _ in range(n)] for _ in range(n)]
    def finder(r0, c0):
        for r in range(-1, 8):
            for c in range(-1, 8):
                rr, cc = r0 + r, c0 + c
                if 0 <= rr < n and 0 <= cc < n:
                    ring = max(abs(r - 3), abs(c - 3))
                    grid[rr][cc] = ring in (0, 1, 3)
    finder(0, 0); finder(0, n - 7); finder(n - 7, 0)
    for i in range(8, n - 8):
        grid[6][i] = grid[i][6] = i % 2 == 0
    for r in range(n - 9, n - 4):                           # alignment square
        for c in range(n - 9, n - 4):
            grid[r][c] = max(abs(r - (n - 7)), abs(c - (n - 7))) in (0, 2)
    d = ''.join(f'M{x0 + c * m:.3f},{y0 + r * m:.3f}h{m:.3f}v{m:.3f}h-{m:.3f}z' for r in range(n) for c in range(n) if grid[r][c])
    return f'<path d="{d}" fill="{ink}" shape-rendering="crispEdges"/>'

def rule(x0, x1, y, ink, t=0.2):
    return f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="{t}" fill="{ink}"/>'

def a_centred(cw):
    """A. Centred stack: name, origin beneath, the care symbols under a short rule; social icons at the foot."""
    paper, ink, _ = CW[cw]
    b = mark(W / 2, 20, 30, ink) + text(W / 2, 30.2, 'MADE IN SRI LANKA', 1.9, ink, 600, 0.24, 'middle')
    b += rule(W / 2 - 4, W / 2 + 4, 35, ink) + I.care_row(W / 2, 40, 0.52, ink, 7.6)
    b += I._social_icons(W / 2, H - 15, 5.2, 5.2, ink)
    return b

def b_header(cw):
    """B. Header as on the care label: name left, origin right, a full rule; care symbols beneath; a rule over the social icons."""
    paper, ink, _ = CW[cw]
    b = mark(6 + 10, 20, 20, ink) + text(W - 6, 21.1, 'MADE IN SRI LANKA', 1.55, ink, 600, 0.18, 'end')
    b += rule(6, W - 6, 25.5, ink) + I.care_row(W / 2, 30, 0.52, ink, 7.6)
    b += rule(6, W - 6, H - 21, ink) + I._social_icons(W / 2, H - 15.5, 5.2, 5.2, ink)
    return b

def c_footer(cw):
    """C. Name large across the top with the origin under it; every symbol gathered at the foot, care over social."""
    paper, ink, _ = CW[cw]
    b = mark(W / 2, 21, 43, ink) + text(W / 2, 33, 'MADE IN SRI LANKA', 2.0, ink, 600, 0.3, 'middle')
    b += I.care_row(W / 2, H - 29, 0.52, ink, 7.6) + rule(W / 2 - 4, W / 2 + 4, H - 20.5, ink)
    b += I._social_icons(W / 2, H - 15, 5.2, 5.2, ink)
    return b

def d_framed(cw):
    """D. A fine inset frame; name and origin at the top, care symbols in a band, social icons at the foot inside the frame."""
    paper, ink, _ = CW[cw]
    m = 3.5
    b = f'<rect x="{m}" y="{m}" width="{W - 2 * m}" height="{H - 2 * m}" fill="none" stroke="{ink}" stroke-width="0.2"/>'
    b += mark(W / 2, 21, 26, ink) + text(W / 2, 30, 'MADE IN SRI LANKA', 1.7, ink, 600, 0.22, 'middle')
    b += rule(m, W - m, 34.5, ink) + I.care_row(W / 2, 37.6, 0.5, ink, 7.3) + rule(m, W - m, 45, ink)
    b += I._social_icons(W / 2, H - 15.5, 4.8, 5.4, ink)
    return b

CONCEPTS = [('a-centred', 'A  Centred', a_centred), ('b-header', 'B  Care-label header', b_header),
            ('c-footer', 'C  Large name, symbols at the foot', c_footer), ('d-framed', 'D  Framed', d_framed)]

QR_CY = {'a_centred': 64.5, 'b_header': 57, 'c_footer': 52, 'd_framed': 64.5}   # QR centre (mm from the top) in each layout's open space
QR_SIZE = 22

def tag(fn, cw, hole=True):
    paper, ink, _ = CW[cw]
    qr = sample_qr(W / 2, QR_CY[fn.__name__], QR_SIZE, ink)
    h = f'<circle cx="{HOLE[0]}" cy="{HOLE[1]}" r="1.6" fill="#ECE9E3" stroke="#D8D4CC" stroke-width="0.15"/>' if hole else ''
    return f'<rect width="{W}" height="{H}" fill="{paper}" stroke="#D8D4CC" stroke-width="0.15"/>' + clip(0, 0, W, H, fn(cw) + qr) + h

def main():
    shutil.rmtree(DEST, ignore_errors=True); os.makedirs(DEST)
    gap, top = 8, 10
    cws = ['white', 'black', 'cream']
    body = ''
    for c, (slug, title, fn) in enumerate(CONCEPTS):
        x = gap + c * (W + gap)
        body += text(x, top - 3.5, title, 2.6, '#55524D', 600, 0.04)
        for r, cw in enumerate(cws):
            body += f'<g transform="translate({x},{top + r * (H + gap)})">{tag(fn, cw)}</g>'
            p = f'{TMP}/_c.svg'; write(p, svg(W, H, tag(fn, cw, False)))
            subprocess.run(['rsvg-convert', '-w', '660', p, '-o', f'{DEST}/tag-back-{slug}-{cw}.png'], check=True)
    SW = gap + len(CONCEPTS) * (W + gap); SH = top + len(cws) * (H + gap)
    p = f'{TMP}/_sheet.svg'; write(p, svg(SW, SH, body, '#F4F2EE'))
    subprocess.run(['rsvg-convert', '-w', '2600', p, '-o', f'{DEST}/tag-back-concepts-sheet.png'], check=True)

if __name__ == '__main__':
    main()

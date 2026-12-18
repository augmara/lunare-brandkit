"""Lunare round 6 artwork: client-picked serif wordmark (Giardino master) + single-line magnolia (Linea vector).
Usage: python3 -I art6.py <outdir>. Reads wm_src.svg and pat_paths.json from this folder."""
import sys, os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
out = sys.argv[1] if len(sys.argv) > 1 else HERE
INK, WHT, OLV, CRM = '#111111', '#FFFFFF', '#525B2A', '#F1EADF'
# colourway: (paper, ink) for the positive side, and its inverse
CW = {'bw': (WHT, INK), 'olive': (CRM, OLV)}
FONT = 'Helvetica Neue, Helvetica, Arial, sans-serif'

CASE = sys.argv[2] if len(sys.argv) > 2 else 'upper'      # 'upper' = client's Giardino master, 'title' = Novantique Serif Display Bold "Lunare", tracking -30, outlined in Illustrator
SUF = '' if CASE == 'upper' else '_title'
if CASE == 'upper':
    WM = re.findall(r'\sd="([^"]+)"', open(f'{HERE}/wm_src.svg').read())
    WX0, WY0, WX1, WY1 = 100.108, 100.108, 1100.106, 300.324
    BAGW, TAGW, LIDW = 440, 230, 330
else:
    _t = json.load(open(f'{HERE}/tc_word.json'))['title_m30']
    WM = _t['d']; WX0, WY0, WX1, WY1 = _t['bbox']
    BAGW, TAGW, LIDW = 390, 200, 290
P = {o['i']: o for o in json.load(open(f'{HERE}/pat_paths.json'))}
# stems: paths, bbox (x0, y0, x1, y1), foot of the stem (x, y)
MOT = {'A': ([19, 22, 23, 24], (90, 271, 553, 827), (410, 827)),
       'B': ([20], (458, 67, 830, 542), (714, 542)),
       'C': ([21], (450, 648, 731, 1092), (468, 1092)),
       'D': ([6], (697, 436, 867, 745), (866, 745))}
TILE_W, TILE_H = 867.4, 1150.9
TILE = ''.join(f'<path d="{o["d"]}"/>' for o in P.values())

def mark(cx, cy, w, fill):
    s = w / (WX1 - WX0)
    tx = cx - (WX0 + WX1) / 2 * s; ty = cy - (WY0 + WY1) / 2 * s
    return f'<g transform="translate({tx:.2f},{ty:.2f}) scale({s:.5f})" fill="{fill}">' + ''.join(f'<path d="{d}"/>' for d in WM) + '</g>'

def stem(name, x, y, h, fill, flip=False, sw=0.0, rot=0):
    """Place a stem with its foot at (x, y), drawn h tall. sw thickens the line (tile units)."""
    ids, (x0, y0, x1, y1), (fx, fy) = MOT[name]
    s = h / (y1 - y0); sx = -s if flip else s
    st = f' stroke="{fill}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ''
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot}) scale({sx:.5f},{s:.5f}) translate({-fx},{-fy})" fill="{fill}"{st}>'
            + ''.join(f'<path d="{P[i]["d"]}"/>' for i in ids) + '</g>')

def tile(x, y, w, fill, sw=0.0):
    s = w / TILE_W
    st = f' stroke="{fill}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ''
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.5f})" fill="{fill}"{st}>{TILE}</g>'

def text(x, y, s, size, fill, ls=0.3, weight=400, anchor='middle'):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{size * ls:.2f}">{s}</text>'

cid = [0]
def clip(x, y, w, h, inner, rx=0):
    cid[0] += 1
    return f'<clipPath id="k{cid[0]}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath><g clip-path="url(#k{cid[0]})">{inner}</g>'

def save(name, w, h, bg, body):
    open(f'{out}/{name}{SUF}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')

def garden(w, base, fill, k=1.0, sw=1.1):
    """A row of stems rising from the line y = base, cut by it. k scales the whole row to the width w / 1500."""
    row = [('A', 290, 560, False, 0), ('C', 540, 470, False, 0), ('B', 1170, 600, False, 0), ('D', 1350, 380, True, 0)]
    u = w / 1500
    return ''.join(stem(n, x * u, base + 40 * u * k, h * u * k, fill, f, sw, r) for n, x, h, f, r in row)

for cw, (paper, ink) in CW.items():
    # ---- bag front, 1500 x 1860: small line at the top, small wordmark, stems rising from the bottom edge
    Wd, Hd = 1500, 1860
    body = text(Wd / 2, 175, 'OFFICE HOURS. AFTER HOURS.', 16, ink, 0.34)
    body += mark(Wd / 2, 800, BAGW, ink)
    body += clip(0, 0, Wd, Hd, garden(Wd, Hd, ink, 1.0, 1.2))
    save(f'bag_{cw}', Wd, Hd, paper, body)
    # ---- swing tag front, 600 x 1100
    tw, th = 600, 1100
    body = f'<circle cx="{tw / 2}" cy="70" r="13" fill="#9A9A96"/>'
    body += mark(tw / 2, 430, TAGW, ink) + text(tw / 2, 483, 'OFFICEWEAR', 10.5, ink, 0.42)
    body += clip(0, 0, tw, th, stem('A', 330, th + 20, 430, ink, False, 1.1))
    save(f'tag_{cw}', tw, th, paper, body)
    # ---- swing tag back (inverse): full pattern, size
    body = f'<circle cx="{tw / 2}" cy="70" r="13" fill="#9A9A96"/>'
    body += clip(0, 0, tw, th, tile(-150, 40, 900, paper, 1.0))
    save(f'tagback_{cw}', tw, th, ink, body)
    # ---- inverse bag and tag: same layout, paper-coloured print on the ink ground
    body = text(Wd / 2, 175, 'OFFICE HOURS. AFTER HOURS.', 16, paper, 0.34) + mark(Wd / 2, 800, BAGW, paper)
    body += clip(0, 0, Wd, Hd, garden(Wd, Hd, paper, 1.0, 1.2))
    save(f'bag_{cw}_inv', Wd, Hd, ink, body)
    body = f'<circle cx="{tw / 2}" cy="70" r="13" fill="#9A9A96"/>'
    body += mark(tw / 2, 430, TAGW, paper) + text(tw / 2, 483, 'OFFICEWEAR', 10.5, paper, 0.42)
    body += clip(0, 0, tw, th, stem('A', 330, th + 20, 430, paper, False, 1.1))
    save(f'tag_{cw}_inv', tw, th, ink, body)
    # ---- box lid (inverse ground, small wordmark) and tissue swatch
    save(f'lid_{cw}', 1400, 1000, ink, mark(700, 500, LIDW, paper))
    save(f'tissue_{cw}', 1000, 1000, paper, clip(0, 0, 1000, 1000, tile(-20, -150, 1040, ink, 0.6)))
    # ---- lockups
    for nm, fg in (('pos', ink), ('neg', paper)):
        open(f'{out}/lock_{cw}_{nm}{SUF}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 400" width="1200" height="400">{mark(600, 200, 1000 if CASE == "upper" else 800, fg)}</svg>')
    # ---- stems strip
    save(f'garden_{cw}', 1500, 640, paper, clip(0, 0, 1500, 640, garden(1500, 640, ink, 1.0, 1.2)))
print('ok')

"""Lunare brand kit: shared drawing helpers.
The wordmark is "Lunare" in Novantique Serif Display Bold, tracking -30, outlined in Illustrator (tc_make.jsx -> tc_word.json).
The magnolia is the Linea single-line drawing, as vector paths (pat_paths.json). Text is outlined from Aileron (CC0).
Run scripts with:  python3 -I <script>.py"""
import sys, os, re, json, site
sys.path.append(site.getusersitepackages())
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'out')

NERO, BIANCO, OLIVA, CREMA, BORDEAUX = '#0D0D0C', '#FFFFFF', '#525B2A', '#F1EADF', '#6B1F2E'
# colourway: (paper, ink, label)
CW = {'white': (BIANCO, NERO, 'White'), 'black': (NERO, BIANCO, 'Black'), 'cream': (CREMA, OLIVA, 'Olive on cream'), 'olive': (OLIVA, CREMA, 'Olive'),
      'wine': (CREMA, BORDEAUX, 'Burgundy on cream'), 'burgundy': (BORDEAUX, CREMA, 'Burgundy')}

_t = json.load(open(f'{HERE}/tc_word.json'))['title_m30']
WM = _t['d']
WX0, WY0, WX1, WY1 = _t['bbox']
WMW, WMH = WX1 - WX0, WY1 - WY0          # 562.4 x 140.2: the height is the cap height of the L
WM_D = ' '.join(WM)
P = {o['i']: o for o in json.load(open(f'{HERE}/pat_paths.json'))}
TILE_W, TILE_H = 867.4, 1150.9
TILE = ''.join(f'<path d="{o["d"]}"/>' for o in P.values())
STEMS = {'A': ([19, 22, 23, 24], (90, 271, 553, 827), (410, 827)), 'B': ([20], (458, 67, 830, 542), (714, 542)),
         'C': ([21], (450, 648, 731, 1092), (468, 1092)), 'D': ([6], (697, 436, 867, 745), (866, 745))}

def mark(cx, cy, w, fill, rot=0):
    """The wordmark, w wide, centred on (cx, cy). rot=-90 makes it read upward."""
    s = w / WMW
    return (f'<g transform="translate({cx:.3f},{cy:.3f}) rotate({rot}) scale({s:.5f}) translate({-(WX0 + WX1) / 2:.3f},{-(WY0 + WY1) / 2:.3f})" fill="{fill}">'
            + ''.join(f'<path d="{d}"/>' for d in WM) + '</g>')

def mark_bottom(x0, x1, bottom, fill, cut=0.065):
    """The wordmark spanning x0..x1 along a bottom edge, the foot of the letters cut by it (cut = share of the cap height)."""
    w = x1 - x0; h = w * WMH / WMW
    return mark((x0 + x1) / 2, bottom + h * cut - h / 2, w, fill)

def mark_side(right, y0, y1, fill, cut=0.07):
    """The wordmark reading upward along a right-hand edge, from y1 (bottom) to y0 (top), its foot cut by the edge."""
    L = y1 - y0; h = L * WMH / WMW
    return mark(right + h * cut - h / 2, (y0 + y1) / 2, L, fill, -90)

def letter_L(cx, cy, h, fill):
    """The capital L alone (browser icon only)."""
    import fontTools.svgLib.path as sp
    from fontTools.pens.boundsPen import BoundsPen
    bp = BoundsPen(None); sp.parse_path(WM[0], bp); x0, y0, x1, y1 = bp.bounds
    s = h / (y1 - y0)
    return f'<g transform="translate({cx:.3f},{cy:.3f}) scale({s:.5f}) translate({-(x0 + x1) / 2:.3f},{-(y0 + y1) / 2:.3f})" fill="{fill}"><path d="{WM[0]}"/></g>'

def tile(x, y, w, fill, sw=0.0):
    """One magnolia tile, w wide, top-left at (x, y). sw thickens the line (tile units)."""
    s = w / TILE_W
    st = f' stroke="{fill}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ''
    return f'<g transform="translate({x:.3f},{y:.3f}) scale({s:.5f})" fill="{fill}"{st}>{TILE}</g>'

def stem(name, x, y, h, fill, flip=False, sw=0.0, rot=0):
    ids, (x0, y0, x1, y1), (fx, fy) = STEMS[name]
    s = h / (y1 - y0); sx = -s if flip else s
    st = f' stroke="{fill}" stroke-width="{sw}" stroke-linejoin="round"' if sw else ''
    return (f'<g transform="translate({x:.3f},{y:.3f}) rotate({rot}) scale({sx:.5f},{s:.5f}) translate({-fx},{-fy})" fill="{fill}"{st}>'
            + ''.join(f'<path d="{P[i]["d"]}"/>' for i in ids) + '</g>')

_cid = [0]
def clip(x, y, w, h, inner, rx=0):
    _cid[0] += 1
    return f'<clipPath id="k{_cid[0]}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath><g clip-path="url(#k{_cid[0]})">{inner}</g>'
def clip_circle(cx, cy, r, inner):
    _cid[0] += 1
    return f'<clipPath id="k{_cid[0]}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath><g clip-path="url(#k{_cid[0]})">{inner}</g>'

# ---------- outlined text (Aileron) ----------
_fonts = {}
def _font(weight):
    if weight not in _fonts:
        f = TTFont(f'{HERE}/fonts/aileron-{weight}.woff2')
        _fonts[weight] = (f, f.getGlyphSet(), f.getBestCmap(), f['head'].unitsPerEm)
    return _fonts[weight]

def text_width(s, size, weight=400, ls=0.0):
    f, gs, cmap, upm = _font(weight)
    return sum(gs[cmap.get(ord(c), '.notdef')].width * size / upm + ls * size for c in s) - ls * size

def text(x, y, s, size, fill, weight=400, ls=0.0, anchor='start', rot=0):
    """Outlined text. (x, y) is the baseline start (or middle/end with anchor). ls = letter-spacing in em."""
    f, gs, cmap, upm = _font(weight)
    k = size / upm; w = text_width(s, size, weight, ls)
    cx = {'start': 0, 'middle': -w / 2, 'end': -w}[anchor]
    out = []
    for c in s:
        g = gs[cmap.get(ord(c), '.notdef')]
        pen = SVGPathPen(gs, ntos=lambda v: ('%.2f' % v).rstrip('0').rstrip('.'))
        g.draw(TransformPen(pen, (k, 0, 0, -k, cx, 0)))
        d = pen.getCommands()
        if d: out.append(f'<path d="{d}"/>')
        cx += g.width * k + ls * size
    return f'<g transform="translate({x:.3f},{y:.3f}) rotate({rot})" fill="{fill}">' + ''.join(out) + '</g>'

def svg(w, h, body, bg=None, unit=''):
    """SVG document. With unit='mm' the page is w x h millimetres and the drawing units are millimetres."""
    r = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}{unit}" height="{h}{unit}">{r}{body}</svg>'

def write(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w').write(s)

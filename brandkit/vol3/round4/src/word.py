"""Lunare Vol. 3 round 3 wordmark, built on a unit grid. 1u = stem width. x-height 8u, cap height 11u, round letters on one 8u circle,
arches 7u, L foot 5u, crescent a = 8u circle minus a 5.5u circle moved 0.5u right. Usage: word.py outdir"""
import sys, json, math
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kit import *
outdir = sys.argv[1]
U = 64; WT = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
W = round(U * WT); WH, X, H, OV = round(0.92 * W), 8 * U, 11 * U, 7
def disc(cx, cy, r):
    p = Path(); pen = p.getPen(); k = K * r
    pen.moveTo((cx + r, -cy)); pen.curveTo((cx + r, -(cy + k)), (cx + k, -(cy + r)), (cx, -(cy + r))); pen.curveTo((cx - k, -(cy + r)), (cx - r, -(cy + k)), (cx - r, -cy))
    pen.curveTo((cx - r, -(cy - k)), (cx - k, -(cy - r)), (cx, -(cy - r))); pen.curveTo((cx + k, -(cy - r)), (cx + r, -(cy - k)), (cx + r, -cy)); pen.closePath(); return p
RO = X / 2 + OV; CY = X / 2
RI_C, DX_C = RO - 1.25 * U, 0.5 * U          # crescent counter
r = 3 * U; a = W / 2                          # arch centre-line radius -> arch width 7u
G = {}
G['L'] = (merge(rect(0, 0, W, H), rect(0, 0, 5 * U, WH)), 5 * U)
lo = a - OV; hi = X - a + OV
G['u'] = (stroke([('M', a, X), ('L', a, lo + r), ('A', a, lo, a + r, lo), ('A', a + 2*r, lo, a + 2*r, lo + r), ('L', a + 2*r, X)], W), 2 * r + W)
G['n'] = (stroke([('M', a, 0), ('L', a, hi - r), ('A', a, hi, a + r, hi), ('A', a + 2*r, hi, a + 2*r, hi - r), ('L', a + 2*r, 0)], W), 2 * r + W)
cx = RO; wa = 2 * RO
G['a_plain'] = (merge(minus(disc(cx, CY, RO), disc(cx, CY, RO - W)), rect(wa - W, 0, wa, X)), wa)
G['a'] = (merge(minus(disc(cx, CY, RO), disc(cx + DX_C, CY, RI_C)), rect(wa - W, 0, wa, X)), wa)
# r: stem + a quarter of the arch, thinned slightly where it leaves the stem, cut square just past the top
arm = stroke([('M', a, 3 * U), ('L', a, hi - r), ('A', a, hi, a + r, hi), ('L', a + r + 0.35 * U, hi)], W)
G['r'] = (merge(rect(0, 0, W, X), arm), a + r + 0.35 * U)
def letter_e(fill=False):
    m = CY + 6; e = minus(disc(cx, CY, RO), disc(cx, CY, RO - W)); far = 3000; A1 = math.radians(-40)
    wedge = poly([(cx, CY), (cx + far, CY + far * 0.08), (cx + far, CY - far), (cx + far * math.cos(A1), CY + far * math.sin(A1))])
    e = minus(e, inter(wedge, rect(cx, -50, cx + far, m - WH / 2)))
    e = merge(e, inter(rect(0, m - WH / 2, 2 * RO, m + WH / 2), disc(cx, CY, RO - 4)))
    if fill: e = merge(e, inter(disc(cx, CY, RO - W + 3), rect(0, m, 2 * RO, X + 50)))
    return (e, 2 * RO)
G['e'] = letter_e(); G['e_moon'] = letter_e(True)
GAPS = [0.75 * U, 1.75 * U, 1.6 * U, 2 * U, 0.9 * U]
OUT = {'meta': dict(U=U, X=X, H=H, OV=OV, RO=RO, RI_C=RI_C, DX_C=DX_C, r=r, gaps=GAPS)}
def word(key, order):
    p, off, w = setword(G, order, GAPS); OUT[key] = dict(d=to_d(p), bbox=bounds(p), off=[off[k] for k in order], wid=[G[k][1] for k in order])
word('plain', ['L', 'u', 'n', 'a_plain', 'r', 'e'])
word('crescent', ['L', 'u', 'n', 'a', 'r', 'e'])
word('halfmoon', ['L', 'u', 'n', 'a_plain', 'r', 'e_moon'])
for k in ('L', 'a'): OUT['g_' + k] = dict(d=to_d(G[k][0]), bbox=bounds(G[k][0]))
json.dump(OUT, open(f'{outdir}/word.json', 'w'))
# ---- construction diagram ----
CK = sys.argv[3] if len(sys.argv) > 3 else 'crescent'
v = OUT[CK]; off = v['off']; s = 0.5; ox, oy = 150, 150 + H * s
def px(x): return ox + x * s
def py(y): return oy - y * s
GR, AC = '#B9B4AA', '#C2452D'
wd = v['bbox'][2]
o = [f'<g transform="translate({ox},{oy}) scale({s})"><path d="{v["d"]}" fill="#111" fill-opacity="0.9" fill-rule="evenodd"/></g>']
i = -2
while i * U <= wd + 2 * U:
    o.append(f'<line x1="{px(i*U)}" y1="{py(H + U)}" x2="{px(i*U)}" y2="{py(-U)}" stroke="{GR}" stroke-width="0.6" opacity="0.55"/>'); i += 1
for j in range(-1, 13): o.append(f'<line x1="{px(-2*U)}" y1="{py(j*U)}" x2="{px(wd + 2*U)}" y2="{py(j*U)}" stroke="{GR}" stroke-width="0.6" opacity="0.55"/>')
for yv, lab in [(0, 'baseline'), (X, 'x-height 8u'), (H, 'cap height 11u')]:
    o.append(f'<line x1="{px(-2*U)}" y1="{py(yv)}" x2="{px(wd + 2*U)}" y2="{py(yv)}" stroke="{AC}" stroke-width="1.2"/>')
    o.append(f'<text x="{px(wd + 2*U) + 12}" y="{py(yv) + 5}" font-family="Futura" font-size="15" fill="{AC}">{lab}</text>')
def circ(cxv, cyv, rr, col=AC, dash=''): o.append(f'<circle cx="{px(cxv)}" cy="{py(cyv)}" r="{rr*s}" fill="none" stroke="{col}" stroke-width="1.2" {dash}/>')
circ(off[1] + a + r, lo + r, r + a); circ(off[1] + a + r, lo + r, r - a)            # u
circ(off[2] + a + r, hi - r, r + a); circ(off[2] + a + r, hi - r, r - a)            # n
circ(off[3] + RO, CY, RO)
if CK == 'crescent': circ(off[3] + RO + DX_C, CY, RI_C, '#1F5FBF')
else: circ(off[3] + RO, CY, RO - W)
circ(off[4] + a + r, hi - r, r + a, AC, 'stroke-dasharray="5 5"')                    # r
circ(off[5] + RO, CY, RO); circ(off[5] + RO, CY, RO - W)                             # e
if CK == 'crescent':
    o.append(f'<line x1="{px(off[3]+RO)}" y1="{py(CY)}" x2="{px(off[3]+RO+DX_C)}" y2="{py(CY)}" stroke="#1F5FBF" stroke-width="1.4"/>')
    for cxv in (off[3] + RO, off[3] + RO + DX_C): o.append(f'<circle cx="{px(cxv)}" cy="{py(CY)}" r="3" fill="#1F5FBF"/>')
    o.append(f'<text x="{px(off[3]+RO)}" y="{py(-1.6*U)}" font-family="Futura" font-size="15" fill="#1F5FBF" text-anchor="middle">crescent: counter moved 0.5u</text>')
o.append(f'<rect x="{px(0)}" y="{py(-1.25*U)}" width="{U*s}" height="{U*0.3*s}" fill="{AC}"/><text x="{px(1.4*U)}" y="{py(-1.6*U)}" font-family="Futura" font-size="15" fill="{AC}">1u = stem</text>')
Wt, Ht = round(px(wd + 2*U) + 190), round(py(-U) + 120)
open(f'{outdir}/construct.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {Wt} {Ht}" width="{Wt}" height="{Ht}"><rect width="{Wt}" height="{Ht}" fill="#F6F4EF"/>{"".join(o)}</svg>')
rows = []; y = 50
for k in ('plain', 'crescent', 'halfmoon'):
    b = OUT[k]['bbox']; s2 = 0.36
    rows.append(f'<g transform="translate({60 - b[0]*s2:.1f},{y - b[1]*s2:.1f}) scale({s2})"><path d="{OUT[k]["d"]}" fill="#111" fill-rule="evenodd"/></g>')
    for sz, xx in ((0.07, 1250), (0.035, 1500)): rows.append(f'<g transform="translate({xx},{y + 180 - b[1]*sz:.1f}) scale({sz})"><path d="{OUT[k]["d"]}" fill="#111" fill-rule="evenodd"/></g>')
    y += 320
open(f'{outdir}/proof.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1700 {y}" width="1700" height="{y}"><rect width="1700" height="{y}" fill="#fff"/>{"".join(rows)}</svg>')
print(OUT['crescent']['bbox'], Wt, Ht)

"""Uppercase LUNARE on the same unit grid (1u = stem, cap height 10u). Crescent crossbar in the A. Usage: caps.py dir"""
import sys, json, math
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kit import *
d = sys.argv[1]
OUT = json.load(open(f'{d}/word.json'))
U = 64; WT = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0; W = round(U * WT); WH = round(0.92 * W); H = 10 * U; OV = 7; a = W / 2
def disc(cx, cy, r):
    p = Path(); pen = p.getPen(); k = K * r
    pen.moveTo((cx + r, -cy)); pen.curveTo((cx + r, -(cy + k)), (cx + k, -(cy + r)), (cx, -(cy + r))); pen.curveTo((cx - k, -(cy + r)), (cx - r, -(cy + k)), (cx - r, -cy))
    pen.curveTo((cx - r, -(cy - k)), (cx - k, -(cy - r)), (cx, -(cy - r))); pen.curveTo((cx + k, -(cy - r)), (cx + r, -(cy - k)), (cx + r, -cy)); pen.closePath(); return p
G = {}
G['L'] = (merge(rect(0, 0, W, H), rect(0, 0, 4.9 * U, WH)), 4.9 * U)
wu = 7.5 * U; r = (wu - W) / 2; lo = a - OV
G['U'] = (stroke([('M', a, H), ('L', a, lo + r), ('A', a, lo, a + r, lo), ('A', a + 2*r, lo, a + 2*r, lo + r), ('L', a + 2*r, H)], W), wu)
wn = 7.6 * U; D = W
for _ in range(5): D = 0.98 * W / math.cos(math.atan((wn - D) / H))
G['N'] = (merge(rect(0, 0, W * 0.96, H), rect(wn - W * 0.96, 0, wn, H), poly([(0, H), (D, H), (wn, 0), (wn - D, 0)])), wn)
wa = 8.9 * U; Da = W
for _ in range(5): Da = W / math.cos(math.atan((wa - Da) / (2 * H)))
left = poly([(0, 0), (Da, 0), (wa/2 + Da/2, H), (wa/2 - Da/2, H)]); right = poly([(wa - Da, 0), (wa, 0), (wa/2 + Da/2, H), (wa/2 - Da/2, H)])
tri = poly([(0, 0), (wa, 0), (wa/2 + Da/2, H), (wa/2 - Da/2, H)])
bar = inter(rect(0, 2.3 * U, wa, 2.3 * U + WH), tri)
G['A_plain'] = (merge(left, right, bar), wa)
y0 = 1.55 * U; R1 = 3.5 * U; R2 = 4.9 * U; T = 1.05 * U
cres = inter(minus(disc(wa/2, y0 + R1, R1), disc(wa/2, y0 + T + R2, R2)), inter(tri, rect(0, 0, wa, y0 + R1)))
G['A'] = (merge(left, right, cres), wa)
META_A = dict(y0=y0, R1=R1, R2=R2, T=T, wa=wa)
# R: bowl is a half circle, leg on the same slope family as N
wr = 6.2 * U; bh = 5.6 * U; rb = (bh - W) / 2; y1 = H - a; yb = H - bh + a; xr = wr - 0.35 * U - a - rb
bowl = stroke([('M', a, y1), ('L', xr, y1), ('A', xr + rb, y1, xr + rb, y1 - rb), ('A', xr + rb, yb, xr, yb), ('L', a, yb)], W)
Dr = W / math.cos(math.atan((wr - xr) / (yb)))
leg = poly([(xr - Dr * 0.2, yb + a), (xr + Dr * 0.8, yb + a), (wr, 0), (wr - Dr, 0)])
G['R'] = (merge(rect(0, 0, W, H), bowl, leg), wr)
we = 4.8 * U
G['E'] = (merge(rect(0, 0, W, H), rect(0, H - WH, we, H), rect(0, (H - WH) / 2 + 10, we * 0.9, (H + WH) / 2 + 10), rect(0, 0, we, WH)), we)
TR = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
GAPS = [(g + TR) * U for g in (1.25, 2.1, 1.35, 1.3, 1.9)]
def word(key, order):
    p, off, w = setword(G, order, GAPS); OUT[key] = dict(d=to_d(p), bbox=bounds(p), off=[off[k] for k in order], wid=[G[k][1] for k in order])
word('upper', ['L', 'U', 'N', 'A', 'R', 'E']); word('upper_plain', ['L', 'U', 'N', 'A_plain', 'R', 'E'])
OUT['g_A'] = dict(d=to_d(G['A'][0]), bbox=bounds(G['A'][0])); OUT['metaA'] = META_A
json.dump(OUT, open(f'{d}/word.json', 'w'))
rows = []; y = 50
for k in ('upper', 'upper_plain', 'crescent'):
    b = OUT[k]['bbox']; s2 = 0.3
    rows.append(f'<g transform="translate({60 - b[0]*s2:.1f},{y - b[1]*s2:.1f}) scale({s2})"><path d="{OUT[k]["d"]}" fill="#111" fill-rule="evenodd"/></g>')
    for sz, xx in ((0.06, 1250), (0.03, 1520)): rows.append(f'<g transform="translate({xx},{y + 150 - b[1]*sz:.1f}) scale({sz})"><path d="{OUT[k]["d"]}" fill="#111" fill-rule="evenodd"/></g>')
    y += 290
open(f'{d}/proofc.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1700 {y}" width="1700" height="{y}"><rect width="1700" height="{y}" fill="#fff"/>{"".join(rows)}</svg>')
print(OUT['upper']['bbox'])

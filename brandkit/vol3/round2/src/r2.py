"""Lunare Vol. 3, round 2: elegant contrast lettering in the language of Don's references. Usage: r2.py outdir"""
import sys, json, math
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kit import *
outdir = sys.argv[1]
OUT = {}
def put(key, p, **meta): OUT[key] = dict(d=to_d(p), bbox=bounds(p), **meta)
X, ASC = 500, 770

def lower(T, HR, PW=2.2, R=128, shared=True, tail=True, lead=None, g=(100, 86, 96, 72), x0=0):
    """u n a r e in contrast strokes (thick stems, hairline arcs). lead: None, 'l' or 'L'."""
    lo, hi, m = HR / 2, X - HR / 2, X / 2; ry = (X - HR) / 2
    def ring(cx, rx): return [('M', cx + rx, m), ('A', cx + rx, m + ry, cx, m + ry), ('A', cx - rx, m + ry, cx - rx, m), ('A', cx - rx, m - ry, cx, m - ry), ('A', cx + rx, m - ry, cx + rx, m)]
    parts = []; x = x0
    if lead == 'l': parts.append(rect(x, 0, x + T, ASC)); x += T + g[0]
    if lead == 'L':
        LW = 330
        parts.append(rect(x, 0, x + T, 720))
        parts.append(brush([('M', x + T * 0.5, lo), ('L', x + LW - 70, lo), ('A', x + LW, lo, x + LW, lo + 70), ('L', x + LW, lo + 175)], T * 0.62, HR, PW, taper=(0, 0.3)))
        x += LW + 46
    a = x + T / 2
    parts.append(brush([('M', a, X), ('L', a, lo + R), ('A', a, lo, a + R, lo), ('A', a + 2*R, lo, a + 2*R, lo + R), ('L', a + 2*R, lo + R + 30)], T, HR, PW))
    parts.append(rect(a + 2*R - T/2, 0, a + 2*R + T/2, X))
    b = a + 2*R if shared else a + 2*R + T + g[0] * 0.8
    if not shared: parts.append(rect(b - T/2, 0, b + T/2, X))
    parts.append(brush([('M', b, hi - R - 30), ('L', b, hi - R), ('A', b, hi, b + R, hi), ('A', b + 2*R, hi, b + 2*R, hi - R), ('L', b + 2*R, 0)], T, HR, PW))
    x = b + 2*R + T/2 + g[1]
    rx = R - 4; cx = x + rx + T/2
    parts.append(brush(ring(cx, rx), T, HR, PW)); parts.append(rect(cx + rx - T/2, 0, cx + rx + T/2, X))
    x = cx + rx + T/2 + g[2]
    xr = x + T/2; Rr = R - 10; rxe = R; cxe = xr + T/2 + g[3] + rxe + T/2
    parts.append(rect(x, 0, x + T, X))
    parts.append(brush([('M', xr, X * 0.5), ('L', xr, hi - Rr), ('A', xr, hi, xr + Rr, hi), ('L', cxe, hi)], T, HR, PW))
    head = [('M', cxe + rxe, m - HR), ('L', cxe + rxe, m), ('A', cxe + rxe, m + ry, cxe, m + ry), ('A', cxe - rxe, m + ry, cxe - rxe, m), ('A', cxe - rxe, m - ry, cxe, m - ry)]
    if tail:
        eb = brush(head + [('C', cxe + rxe * 0.9, m - ry, cxe + rxe * 1.5, m - ry + 22, cxe + rxe + 230, m - ry + 96)], T, HR, PW, taper=(0, 0.12))
    else:
        eb = brush(head + [('A', cxe + rxe, m - ry, cxe + rxe, m)], T, HR, PW)
        eb = minus(eb, rect(cxe + rxe * 0.08, m - ry * 0.5, cxe + rxe + T, m - HR))
    parts.append(eb); parts.append(rect(cxe - rxe, m - HR, cxe + rxe + T/2, m))
    return merge(*parts), a, R

# ---------- A: lowercase ribbon ----------
TA, HA = 68, 15
wA, a, R = lower(TA, HA, lead='l')
put('A', wA)
lo = HA / 2
monoA = merge(rect(0, 0, TA, ASC), brush([('M', TA/2, X), ('L', TA/2, lo + R), ('A', TA/2, lo, TA/2 + R, lo), ('A', TA/2 + 2*R, lo, TA/2 + 2*R, lo + R), ('L', TA/2 + 2*R, lo + R + 30)], TA, HA, 2.2), rect(2*R, 0, 2*R + TA, X))
put('A_mono', monoA)

# ---------- C: title case, sturdier, classical structure ----------
wC, _, _ = lower(84, 22, lead='L', shared=False, tail=False, g=(104, 84, 100, 74), R=124)
put('C', wC)

# ---------- B: spaced light capitals with a crescent bar in the A ----------
H, W = 700, 52
BOX = rect(-200, 0, 5000, H)
def cap_L(w=330): return stroke([('M', W/2, H), ('L', W/2, W/2), ('L', w, W/2)], W), w
def cap_U(w=480):
    Rr = (w - W) / 2
    return stroke([('M', W/2, H), ('L', W/2, Rr + W/2), ('A', W/2, W/2, w/2, W/2), ('A', w - W/2, W/2, w - W/2, Rr + W/2), ('L', w - W/2, H)], W), w
def cap_N(w=500): return inter(stroke([('M', W/2, -100), ('L', W/2, H - 2), ('L', w - W/2, 2), ('L', w - W/2, H + 100)], W), BOX), w
def arc_bar(x0, x1, y, sag, wt): return brush([('M', x0, y + sag), ('C', x0 + (x1 - x0) * 0.3, y - sag * 0.6, x0 + (x1 - x0) * 0.7, y - sag * 0.6, x1, y + sag)], wt, wt, 1)
def cap_A(w=590):
    legs = inter(stroke([('M', W * 0.55 - 60, -150), ('L', w / 2, H + 26), ('L', w - W * 0.55 + 60, -150)], W), BOX)
    tri = poly([(W * 0.3, 0), (w - W * 0.3, 0), (w / 2, H)])
    yb = 150; half = (w / 2) * (1 - yb / H)
    return merge(legs, inter(arc_bar(w/2 - half, w/2 + half, yb, 62, W * 0.82), tri)), w
def cap_R(w=430):
    y1 = H - W/2; y0 = H * 0.46; Rb = (y1 - y0) / 2; xr = w - 40
    bowl = stroke([('M', W/2, 0), ('L', W/2, y1), ('L', xr - Rb, y1), ('A', xr, y1, xr, y1 - Rb), ('A', xr, y0, xr - Rb, y0), ('L', W/2, y0)], W)
    leg = brush([('M', xr - Rb - 30, y0), ('C', xr - Rb + 120, y0, w - 34, y0 * 0.5, w + 2, -40)], W, W, 1)
    return merge(bowl, inter(leg, BOX)), w + 6
def cap_E(w=340):
    return merge(stroke([('M', w, H - W/2), ('L', W/2, H - W/2), ('L', W/2, W/2), ('L', w, W/2)], W), rect(W/2, H * 0.5 - W/2, w * 0.8, H * 0.5 + W/2)), w
x = 0; ps = []
TR = 170
for fn, gap in [(cap_L, TR - 60), (cap_U, TR), (cap_N, TR - 70), (cap_A, TR - 80), (cap_R, TR - 20), (cap_E, 0)]:
    p, w = fn(); ps.append(shift(p, x)); x += w + gap
put('B', merge(*ps))
put('B_mono', merge(stroke([('M', W/2, H), ('L', W/2, 60)], W), arc_bar(W/2 - 4, 380, 60, 74, W)))

# ---------- patterns and symbol ----------
def disc(cx, cy, r):
    p = Path(); pen = p.getPen(); k = K * r
    pen.moveTo((cx + r, -cy)); pen.curveTo((cx + r, -(cy + k)), (cx + k, -(cy + r)), (cx, -(cy + r))); pen.curveTo((cx - k, -(cy + r)), (cx - r, -(cy + k)), (cx - r, -cy))
    pen.curveTo((cx - r, -(cy - k)), (cx - k, -(cy - r)), (cx, -(cy - r))); pen.curveTo((cx + k, -(cy - r)), (cx + r, -(cy - k)), (cx + r, -cy)); pen.closePath(); return p
# phase band: new to full and back, read as a row of discs and part-discs
band = []; d = 100; gap = 22
for i, f in enumerate([0.25, 0.5, 0.75, 1.0, 0.75, 0.5, 0.25, 0.5, 0.75, 1.0, 0.75, 0.5, 0.25]):
    cx = i * (d + gap) + d / 2; full = disc(cx, d / 2, d / 2)
    if f == 1.0: band.append(full)
    elif f == 0.5: band.append(inter(full, rect(cx if i < 4 or 6 < i < 10 else cx - d, 0, cx + d if i < 4 or 6 < i < 10 else cx, d)))
    else:
        off = d * (0.42 if f == 0.25 else -0.42); sgn = 1 if (i < 4 or 6 <= i < 10) else -1
        cut = disc(cx - sgn * abs(off) , d / 2, d / 2 * 1.02)
        band.append(minus(full, cut) if f == 0.25 else merge(inter(full, rect(cx if sgn > 0 else cx - d, 0, cx + d if sgn > 0 else cx, d)), inter(full, disc(cx + sgn * d * 0.2, d / 2, d / 2))))
put('band', merge(*band))
# interlocking crescents, a tile that repeats
def crescent(cx, cy, r, ang, thick=0.34):
    dx, dy = math.cos(ang) * r * thick * 1.6, math.sin(ang) * r * thick * 1.6
    return minus(disc(cx, cy, r), disc(cx + dx, cy + dy, r * 0.94))
P = 300; tile = []
for i in range(-1, 3):
    for j in range(-1, 3):
        tile.append(crescent(i * P, j * P, P * 0.62, math.pi / 2 * ((i + j) % 4)))
put('lattice', inter(merge(*tile), rect(0, 0, P * 2, P * 2)), tile=P * 2)
sym = merge(crescent(0, 0, 100, 0), crescent(74, 0, 100, math.pi))
put('C_sym', sym)

json.dump(OUT, open(f'{outdir}/r2.json', 'w'))
svg = []; y = 0
for key, h, bg in [('A', 250, '#4A3B32'), ('B', 150, '#2B2927'), ('C', 240, '#6B7257'), ('A_mono', 200, '#4A3B32'), ('B_mono', 200, '#2B2927'), ('C_sym', 120, '#6B7257'), ('band', 60, '#2B2927'), ('lattice', 300, '#6B7257')]:
    v = OUT[key]; b = v['bbox']; s = h / (b[3] - b[1])
    svg.append(f'<rect x="0" y="{y}" width="1700" height="{h + 120}" fill="{bg}"/><g transform="translate({90 - b[0]*s:.1f},{y + 60 - b[1]*s:.1f}) scale({s:.4f})"><path d="{v["d"]}" fill="#F1EADF"/></g>')
    y += h + 120
open(f'{outdir}/proof2.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1700 {y}" width="1700" height="{y}">{"".join(svg)}</svg>')
for k, v in OUT.items(): print(k, v['bbox'])

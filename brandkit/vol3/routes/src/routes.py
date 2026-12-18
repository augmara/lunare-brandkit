"""Lunare Vol. 3: three wordmark routes. Usage: routes.py outdir"""
import sys, json, math
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kit import *
outdir = sys.argv[1]
H = 700
OUT = {}
def put(key, p, **meta): OUT[key] = dict(d=to_d(p), bbox=bounds(p), **meta)
def halfplane(x0, t, side=1):
    """Everything to the right (side=1) or left (-1) of the line x = x0 - t*y."""
    a, b = (x0 + t * 400, -400), (x0 - t * (H + 400), H + 400)
    far = BIG * side
    return poly([a, (far, -400), (far, H + 400), b])

# ---------- Route 1: Cut. Bold capitals in classical proportions, every diagonal on one angle, one cut ----------
W, Wh, GS = 122, 102, 24
wid = dict(L=352, U=486, N=452, A=700, R=452, E=352)
G, tN, tA, D = caps(W, Wh, wid, bar=0.2); wid['A'] = round(2 * tN * H + D)
G, tN, tA, D = caps(W, Wh, wid, bar=0.2, bowl=0.45, rin=10)
wA = wid['A']; left, right, cb = G['A_parts']
STEP = 0.76 * H
def cutA(step=True):
    lp = minus(merge(left, cb), halfplane(wA - D - GS, tN))
    if step: lp = inter(lp, rect(-50, -50, wA, STEP))
    return (merge(right, lp), wA)
def cutN():
    st, st2, dg = G['N_parts']
    # the slit runs along the lower-left edge of the diagonal; the left stem stops under it
    lp = inter(st, halfplane(wid['N'] - D - GS, tN, -1))
    return (merge(dg, st2, lp), wid['N'])
GAPS1 = [30, 58, 30, 26, 34]
for key, A_, N_ in [('cut', cutA(), G['N'])]:
    g = dict(G); g['A'] = A_; g['N'] = N_
    w_, o_, x_ = setword(g, 'LUNARE', GAPS1)
    put(key, w_, angle=round(math.degrees(math.atan(tN)), 1))
x0 = W + 84
mL = minus(merge(rect(0, 0, W, H), rect(0, 0, 440, Wh)), inter(halfplane(x0, tN, -1), halfplane(x0 - 40, tN, 1)))
put('cut_mono', mL)

# ---------- Route 3: Phase. Tall condensed capitals; the edge lives in the ground ----------
W3, Wh3 = 126, 110
wid3 = dict(L=270, U=326, N=340, A=404, R=330, E=268)
G3, tN3, tA3, D3 = caps(W3, Wh3, wid3, bar=0.17, bowl=0.44, barw=0.7, rin=8)
r3, off3, w3 = setword(G3, 'LUNARE', [30, 46, 22, 20, 30])
put('phase', r3, angle=round(math.degrees(math.atan(tN3)), 1), offN=off3['N'], wN=wid3['N'], D=round(D3, 1), t=tN3, offs=off3)
put('phase_L', G3['L'][0])
PAD = 150
def split(xe, t=tN3, pad=PAD, word=r3, x0=None, x1=None):
    """The word crossing the edge: black ground to the left of the line x = xe - t*y, letters swap colour where they cross."""
    ground = inter(halfplane(xe, t, -1), rect(-pad if x0 is None else x0, -pad, (w3 + pad) if x1 is None else x1, H + pad))
    return xor(word, ground)
r3b, off3b, w3b = setword(G3, 'LUNARE', [30, 46, 78, 20, 30])
XE = off3b['A'] - 40
def lock(pad=PAD, right=None):
    ground = inter(halfplane(XE, -tA3, -1), rect(-pad, -pad, BIG, H + pad))
    return xor(r3b, ground)
put('phase_b', r3b)
put('phase_lock', lock(), frame=[-PAD, -PAD, w3b + PAD, H + PAD], xe=XE, t=tA3, w=w3b, wplain=w3)
def circle(cx, cy, rr):
    p = Path(); pen = p.getPen(); k = K * rr
    pen.moveTo((cx + rr, -cy)); pen.curveTo((cx + rr, -(cy + k)), (cx + k, -(cy + rr)), (cx, -(cy + rr))); pen.curveTo((cx - k, -(cy + rr)), (cx - rr, -(cy + k)), (cx - rr, -cy))
    pen.curveTo((cx - rr, -(cy - k)), (cx - k, -(cy - rr)), (cx, -(cy - rr))); pen.curveTo((cx + k, -(cy - rr)), (cx + rr, -(cy - k)), (cx + rr, -cy)); pen.closePath(); return p
CR = 600; ccx, ccy = 175, 350
disc = circle(ccx, ccy, CR)
put('phase_av', xor(G3['L'][0], inter(disc, halfplane(W3 + 12, -tA3, -1))), frame=[ccx - CR, ccy - CR, ccx + CR, ccy + CR])

# ---------- Route 2: Turn. Lowercase with contrast; u and n are one stroke turned over ----------
X, ASC, W2, HR = 520, 740, 138, 70
PW = 2.3
def bowl(cx, rx):
    m = X / 2; ry = (X - HR) / 2
    return [('M', cx + rx, m), ('A', cx + rx, m + ry, cx, m + ry), ('A', cx - rx, m + ry, cx - rx, m), ('A', cx - rx, m - ry, cx, m - ry), ('A', cx + rx, m - ry, cx + rx, m)]
L2 = {}
L2['l'] = (rect(0, 0, W2, ASC), W2)
R = 146; a = W2 / 2; lo = HR / 2; hi = X - HR / 2
u_ = brush([('M', a, X), ('L', a, lo + R), ('A', a, lo, a + R, lo), ('A', a + 2*R, lo, a + 2*R, lo + R), ('L', a + 2*R, lo + R + 40)], W2, HR, PW)
n_ = brush([('M', a + 2*R, hi - R - 40), ('L', a + 2*R, hi - R), ('A', a + 2*R, hi, a + 3*R, hi), ('A', a + 4*R, hi, a + 4*R, hi - R), ('L', a + 4*R, 0)], W2, HR, PW)
wave = merge(u_, n_, rect(2*R, 0, 2*R + W2, X))
L2['un'] = (wave, 4 * R + W2)
rx = 160; cx = rx + W2 / 2
L2['a'] = (merge(brush(bowl(cx, rx), W2, HR, PW), rect(cx + rx - W2/2, 0, cx + rx + W2/2, X)), 2 * rx + W2)
Rr = 150
arm = brush([('M', a, X * 0.45), ('L', a, hi - Rr), ('A', a, hi, a + Rr, hi), ('A', a + 2*Rr, hi, a + 2*Rr, hi - Rr)], W2, HR, PW)
xcut = a + Rr * 1.5
L2['r'] = (merge(rect(0, 0, W2, X), inter(arm, rect(-50, 0, xcut, X + 50))), xcut)
rx = 160; cx = rx + W2 / 2; m = X / 2
eb = brush([('M', cx + rx, m - HR), ('L', cx + rx, m)] + bowl(cx, rx)[1:], W2, HR, PW)
eb = minus(eb, rect(cx + rx * 0.1, m - (X - HR) / 2 * 0.56, cx + rx + W2, m - HR))
L2['e'] = (merge(eb, rect(cx - rx, m - HR, cx + rx + W2/2, m)), 2 * rx + W2)
r2, off2, w2 = setword(L2, ['l', 'un', 'a', 'r', 'e'], [58, 40, 58, 18])
put('turn', r2, xheight=X)
put('turn_mono', L2['un'][0])

json.dump(OUT, open(f'{outdir}/routes.json', 'w'))
for k, v in OUT.items(): print(k, v['bbox'], 'contours', v['d'].count('M'))


"""Lunare Vol. 3 lettering kit. Letters are constructed from scratch (no font). Helpers take y-up units; paths are stored y-down."""
import sys, site, math
sys.path.append(site.getusersitepackages())
import pathops
from pathops import Path, PathOp, LineCap, LineJoin
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.transformPen import TransformPen

K = 0.5523
BIG = 20000

def poly(pts):
    p = Path(); pen = p.getPen(); pen.moveTo((pts[0][0], -pts[0][1]))
    for x, y in pts[1:]: pen.lineTo((x, -y))
    pen.closePath(); return p
def rect(x0, y0, x1, y1): return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
def merge(*ps):
    ps = [p for p in ps if p is not None]; out = ps[0]
    for q in ps[1:]: out = pathops.op(out, q, PathOp.UNION)
    return out
def minus(a, b): return pathops.op(a, b, PathOp.DIFFERENCE)
def inter(a, b): return pathops.op(a, b, PathOp.INTERSECTION)
def xor(a, b): return pathops.op(a, b, PathOp.XOR)
def shift(p, dx=0, dy=0, s=1.0):
    q = Path(); p.draw(TransformPen(q.getPen(), (s, 0, 0, s, dx, -dy))); return q
def to_d(p):
    sp = SVGPathPen(None, ntos=lambda v: ('%.1f' % v).rstrip('0').rstrip('.')); p.draw(sp); return sp.getCommands()
def bounds(p):
    bp = BoundsPen(None); p.draw(bp); return [round(v, 1) for v in bp.bounds]   # x0, -ytop, x1, -ybottom (y-down)

def stroke(cmds, w):
    """Monoline stroke with butt ends and sharp joins. cmds: ('M',x,y) ('L',x,y) ('A',cx,cy,x,y) = quarter turn round corner (cx,cy)."""
    p = Path(); pen = p.getPen(); cur = None
    for c in cmds:
        if c[0] == 'M': pen.moveTo((c[1], -c[2])); cur = (c[1], c[2])
        elif c[0] == 'L': pen.lineTo((c[1], -c[2])); cur = (c[1], c[2])
        else:
            cx, cy, x, y = c[1:]
            c1 = (cur[0] + K * (cx - cur[0]), cur[1] + K * (cy - cur[1])); c2 = (x + K * (cx - x), y + K * (cy - y))
            pen.curveTo((c1[0], -c1[1]), (c2[0], -c2[1]), (x, -y)); cur = (x, y)
    pen.endPath(); p.stroke(w, LineCap.BUTT_CAP, LineJoin.MITER_JOIN, 4); p.convertConicsToQuads(0.05)
    return pathops.op(p, p, PathOp.UNION)

def cubics(cmds):
    """Same commands as stroke(), returned as cubic segments for brush()."""
    out = []; cur = None
    for c in cmds:
        if c[0] == 'M': cur = (c[1], c[2])
        elif c[0] == 'L':
            a, d = cur, (c[1], c[2]); out.append((a, (a[0] + (d[0]-a[0])/3, a[1] + (d[1]-a[1])/3), (a[0] + 2*(d[0]-a[0])/3, a[1] + 2*(d[1]-a[1])/3), d)); cur = d
        elif c[0] == 'C':
            out.append((cur, (c[1], c[2]), (c[3], c[4]), (c[5], c[6]))); cur = (c[5], c[6])
        else:
            cx, cy, x, y = c[1:]
            out.append((cur, (cur[0] + K*(cx-cur[0]), cur[1] + K*(cy-cur[1])), (x + K*(cx-x), y + K*(cy-y)), (x, y))); cur = (x, y)
    return out

def brush(cmds, thick, thin, p=1.6, n=48, taper=(0.0, 0.0)):
    """Contrast stroke: full width where the line runs vertically, thin where it runs level. Butt ends."""
    pts = []
    segs = cubics(cmds)
    for i, (a, b, c, d) in enumerate(segs):
        for k in range(n + (1 if i == len(segs) - 1 else 0)):
            t = k / n; u = 1 - t
            x = u**3*a[0] + 3*u*u*t*b[0] + 3*u*t*t*c[0] + t**3*d[0]; y = u**3*a[1] + 3*u*u*t*b[1] + 3*u*t*t*c[1] + t**3*d[1]
            dx = 3*u*u*(b[0]-a[0]) + 6*u*t*(c[0]-b[0]) + 3*t*t*(d[0]-c[0]); dy = 3*u*u*(b[1]-a[1]) + 6*u*t*(c[1]-b[1]) + 3*t*t*(d[1]-c[1])
            pts.append((x, y, dx, dy))
    left = []; right = []
    acc = [0.0]
    for i in range(1, len(pts)): acc.append(acc[-1] + math.hypot(pts[i][0] - pts[i-1][0], pts[i][1] - pts[i-1][1]))
    tot = acc[-1] or 1.0
    for (x, y, dx, dy), s_ in zip(pts, acc):
        m = math.hypot(dx, dy) or 1.0
        w = thin + (thick - thin) * abs(dy / m) ** p
        f = s_ / tot
        if taper[0] and f < taper[0]: w = max(w * (f / taper[0]) ** 0.85, 1.5)
        if taper[1] and f > 1 - taper[1]: w = max(w * ((1 - f) / taper[1]) ** 0.85, 1.5)
        nx, ny = -dy / m, dx / m
        left.append((x + nx*w/2, y + ny*w/2)); right.append((x - nx*w/2, y - ny*w/2))
    out = None
    for i in range(len(pts) - 1):
        q = poly([left[i], left[i+1], right[i+1], right[i]])
        out = q if out is None else pathops.op(out, q, PathOp.UNION)
    return out

def caps(W, Wh, wid, H=700, bar=0.22, bowl=0.43, ns=0.94, dk=0.96, barw=0.86, rin=22):
    """Heavy sans capitals L U N A R E. wid: dict of letter widths. Returns {letter: (path, width)} plus the diagonal slope t and D."""
    G = {}
    G['L'] = (merge(rect(0, 0, W, H), rect(0, 0, wid['L'], Wh)), wid['L'])
    w = wid['U']; R = (w - W) / 2
    G['U'] = (stroke([('M', W/2, H), ('L', W/2, R + W/2), ('A', W/2, W/2, w/2, W/2), ('A', w - W/2, W/2, w - W/2, R + W/2), ('L', w - W/2, H)], W), w)
    w = wid['N']; D = W
    for _ in range(4): D = dk * W / math.cos(math.atan((w - D) / H))
    tN = (w - D) / H
    Wn = W * ns
    G['N'] = (merge(rect(0, 0, Wn, H), rect(w - Wn, 0, w, H), poly([(0, H), (D, H), (w, 0), (w - D, 0)])), w); G['N_parts'] = (rect(0, 0, Wn, H), rect(w - Wn, 0, w, H), poly([(0, H), (D, H), (w, 0), (w - D, 0)]))
    w = wid['A']; tA = (w - D) / (2 * H)
    left = poly([(0, 0), (D, 0), (w/2 + D/2, H), (w/2 - D/2, H)]); right = poly([(w - D, 0), (w, 0), (w/2 + D/2, H), (w/2 - D/2, H)])
    tri = poly([(0, 0), (w, 0), (w/2 + D/2, H), (w/2 - D/2, H)])
    cb = inter(rect(0, bar * H, w, bar * H + Wh * barw), tri)
    G['A'] = (merge(left, right, cb), w); G['A_parts'] = (left, right, cb)
    w = wid['R']; Wb = (W + Wh) / 2; yb = bowl * H; y1 = H - Wb/2; y0 = yb + Wb/2; Rb = (y1 - y0) / 2; xr = w - rin - Wb/2
    bw = stroke([('M', W/2, y1), ('L', xr - Rb, y1), ('A', xr, y1, xr, y1 - Rb), ('A', xr, y0, xr - Rb, y0), ('L', W/2, y0)], Wb)
    top = yb + Wb * 0.5; xl = w - D - tN * top
    leg = poly([(xl, top), (xl + D, top), (w, 0), (w - D, 0)])
    G['R'] = (merge(rect(0, 0, W, H), bw, leg), w)
    w = wid['E']
    G['E'] = (merge(rect(0, 0, W, H), rect(0, H - Wh, w, H), rect(0, (H - Wh*0.92)/2, w * 0.9, (H + Wh*0.92)/2), rect(0, 0, w, Wh)), w)
    return G, tN, tA, D

def setword(G, order, gaps):
    """Place letters left to right with the given gaps. Returns the merged word, the x offset of each letter and the total width."""
    x = 0; off = {}; parts = []
    for i, nm in enumerate(order):
        off[nm] = x; parts.append(shift(G[nm][0], x)); x += G[nm][1] + (gaps[i] if i < len(gaps) else 0)
    return merge(*parts), off, x

"""Vol. 3 routes sheet. Usage: sheet.py dir out.svg"""
import sys, json
d, dest = sys.argv[1:3]
V = json.load(open(f'{d}/routes.json'))
INK, PAPER, BG, MUTE = '#0D0D0C', '#FFFFFF', '#ECEAE5', '#6B6862'
FONT = 'Helvetica Neue, Helvetica, Arial, sans-serif'
W, RH, TOP = 2400, 690, 40
out = []; defs = []
def box(key):
    v = V[key]
    if 'frame' in v: x0, y0, x1, y1 = v['frame']; return [x0, -y1, x1, -y0]
    return v['bbox']
def art(key, x, y, w=None, h=None, fill=INK, ax=0.5, ay=0.5, bw=None, bh=None):
    """Fit the artwork into the box at x,y (size bw x bh), scaled to width w or height h, aligned by ax, ay."""
    b = box(key); gw, gh = b[2] - b[0], b[3] - b[1]
    s = (w / gw) if w else (h / gh)
    bw = bw if bw is not None else gw * s; bh = bh if bh is not None else gh * s
    tx = x + (bw - gw * s) * ax - b[0] * s; ty = y + (bh - gh * s) * ay - b[1] * s
    return f'<g transform="translate({tx:.2f},{ty:.2f}) scale({s:.5f})"><path d="{V[key]["d"]}" fill="{fill}" fill-rule="evenodd"/></g>', s, tx, ty
def text(x, y, s, size, fill=INK, weight=400, anchor='start', ls=0):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}">{s}</text>'
def rect(x, y, w, h, fill, extra=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'
cid = [0]
def clip(shape):
    cid[0] += 1; defs.append(f'<clipPath id="c{cid[0]}">{shape}</clipPath>'); return f'c{cid[0]}'

ROUTES = [('1', 'Cut', 'Bold capitals. Every diagonal sits on one angle, and one cut frees the A.', 'cut', 'cut', 'cut_mono'),
          ('2', 'Turn', 'Lowercase. The u and the n are one shape turned over, sharing a stem.', 'turn', 'turn', 'turn_mono'),
          ('3', 'Phase', 'Tall capitals. The edge lives in the ground: half the name lit, half dark.', 'phase_lock', 'phase', 'phase_L')]
TAGW, TAGH = 170, 309
for i, (num, name, note, main, plain, mono) in enumerate(ROUTES):
    y = TOP + i * RH
    out.append(text(60, y + 52, f'{num}', 34, MUTE, 500)); out.append(text(96, y + 52, name, 34, INK, 500)); out.append(text(60, y + 90, note, 22, MUTE))
    py = y + 122; ph = 500
    # primary, white and black
    out.append(rect(60, py, 900, ph, PAPER)); out.append(rect(980, py, 560, ph, INK))
    wmain = 640 if main != 'phase_lock' else 600
    out.append(art(main, 60, py, w=wmain, bw=900, bh=ph, fill=INK)[0])
    if main == 'phase_lock':
        cp = clip(f'<rect x="980" y="{py}" width="560" height="{ph}"/>')
        g, s, tx, ty = art(main, 980, py, w=430, bw=560, bh=ph, fill=PAPER)
        out.append(f'<g clip-path="url(#{cp})">{g}</g>')
    else:
        out.append(art(main, 980, py, w=400, bw=560, bh=ph, fill=PAPER)[0])
    # avatar
    ax_, ay_, ad = 1580, py, 190
    if num == '3':
        out.append(f'<circle cx="{ax_ + ad/2}" cy="{ay_ + ad/2}" r="{ad/2}" fill="{PAPER}"/>')
        out.append(art('phase_av', ax_, ay_, w=ad)[0])
    else:
        out.append(f'<circle cx="{ax_ + ad/2}" cy="{ay_ + ad/2}" r="{ad/2}" fill="{INK}"/>')
        out.append(art(mono, ax_, ay_, h=ad * (0.44 if num == '1' else 0.3), bw=ad, bh=ad, fill=PAPER)[0])
    out.append(text(ax_, ay_ + ad + 34, 'Avatar', 18, MUTE))
    # small sizes
    sx, sy = 1580, py + 290
    out.append(rect(sx, sy, 330, 210, PAPER))
    out.append(art(plain, sx + 26, sy + 30, w=200)[0]); out.append(art(plain, sx + 26, sy + 110, w=120)[0]); out.append(art(plain, sx + 26, sy + 162, w=72)[0])
    # size label 60 x 12 mm
    lx, ly, lw, lh = 1810, py, 530, 106
    if num == '3':
        out.append(rect(lx, ly, lw, lh, PAPER)); cp = clip(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}"/>')
        g, s, tx, ty = art('phase_lock', lx + 26, ly, h=lh * 0.88, bh=lh)
        v = V['phase_lock']; xe = tx + v['xe'] * s
        out.append(f'<g clip-path="url(#{cp})"><polygon points="{lx},{ly} {xe + v["t"] * s * 9000:.1f},{ty - 9000 * s:.1f} {xe - v["t"] * s * 3000:.1f},{ty + 3000 * s:.1f} {lx},{ly + lh}" fill="{INK}"/>'
                   f'<g transform="translate({tx:.2f},{ty:.2f}) scale({s:.5f})"><path d="{V["phase_b"]["d"]}" fill="{PAPER}"/></g></g>')
        # letters right of the edge go back to black
        cp2 = clip(f'<polygon points="{xe + v["t"] * s * 9000:.1f},{ty - 9000 * s:.1f} {lx + lw},{ly} {lx + lw},{ly + lh} {xe - v["t"] * s * 3000:.1f},{ty + 3000 * s:.1f}"/>')
        out.append(f'<g clip-path="url(#{cp2})">{rect(lx, ly, lw, lh, PAPER)}<g transform="translate({tx:.2f},{ty:.2f}) scale({s:.5f})"><path d="{V["phase_b"]["d"]}" fill="{INK}"/></g></g>')
        out.append(rect(lx + lw - 150, ly + 28, 2.5, lh - 56, INK)); out.append(text(lx + lw - 75, ly + lh / 2 + 12, 'UK 8', 34, INK, 500, 'middle', 1))
    else:
        out.append(rect(lx, ly, lw, lh, INK))
        g, s, tx, ty = art(plain, lx + 34, ly, h=lh * (0.36 if num == '1' else 0.44), bh=lh, fill=PAPER, ax=0)
        out.append(g)
        out.append(rect(lx + lw - 150, ly + 28, 2.5, lh - 56, PAPER)); out.append(text(lx + lw - 75, ly + lh / 2 + 12, 'UK 8', 34, PAPER, 500, 'middle', 1))
    out.append(text(lx, ly + lh + 34, 'Size label, 60 × 12 mm', 18, MUTE))
    # swing tags
    tx0, ty0 = 1960, py + 190
    for side in (0, 1):
        x = tx0 + side * (TAGW + 40)
        if num == '1':
            cx_, cy_ = 62, 62 / 0.457
            pts = f'{x},{ty0} {x + TAGW - cx_},{ty0} {x + TAGW},{ty0 + cy_} {x + TAGW},{ty0 + TAGH} {x},{ty0 + TAGH}' if side == 0 else f'{x + cx_},{ty0} {x + TAGW},{ty0} {x + TAGW},{ty0 + TAGH} {x},{ty0 + TAGH} {x},{ty0 + cy_}'
            out.append(f'<polygon points="{pts}" fill="{PAPER if side == 0 else INK}"/>')
        elif num == '3' and side == 0:
            out.append(rect(x, ty0, TAGW, TAGH, PAPER)); cp = clip(f'<rect x="{x}" y="{ty0}" width="{TAGW}" height="{TAGH}"/>')
            g, s, gx, gy = art('phase_lock', x + 14, ty0 + TAGH - 92, w=TAGW - 20)
            v = V['phase_lock']; xe = gx + v['xe'] * s
            out.append(f'<g clip-path="url(#{cp})"><polygon points="{x - 5},{ty0 - 5} {xe + v["t"] * s * 9000:.1f},{gy - 9000 * s:.1f} {xe - v["t"] * s * 3000:.1f},{gy + 3000 * s:.1f} {x - 5},{ty0 + TAGH + 5}" fill="{INK}"/>'
                       f'<g transform="translate({gx:.2f},{gy:.2f}) scale({s:.5f})"><path d="{V["phase_b"]["d"]}" fill="{PAPER}"/></g></g>')
            cp2 = clip(f'<polygon points="{xe + v["t"] * s * 9000:.1f},{gy - 9000 * s:.1f} {x + TAGW + 5},{ty0 - 5} {x + TAGW + 5},{ty0 + TAGH + 5} {xe - v["t"] * s * 3000:.1f},{gy + 3000 * s:.1f}"/>')
            out.append(f'<g clip-path="url(#{cp})"><g clip-path="url(#{cp2})">{rect(x, ty0, TAGW, TAGH, PAPER)}<g transform="translate({gx:.2f},{gy:.2f}) scale({s:.5f})"><path d="{V["phase_b"]["d"]}" fill="{INK}"/></g></g></g>')
        else:
            out.append(rect(x, ty0, TAGW, TAGH, PAPER if side == 0 else INK))
        fg = INK if side == 0 else PAPER
        hx = x + (34 if not (num == '1' and side == 1) else TAGW - 34)
        out.append(f'<circle cx="{hx}" cy="{ty0 + 30}" r="6.5" fill="{BG if not (num == "3" and side == 0) else PAPER}"/>')
        if side == 0 and num != '3':
            out.append(art(plain, x, ty0 + TAGH - 74, w=TAGW * 0.62, bw=TAGW, fill=fg)[0])
        if side == 1:
            out.append(text(x + 22, ty0 + TAGH - 96, 'UK 8', 44, fg, 500))
            for k, ln in enumerate(['Satin blouse', 'Style 0412 · Black', 'LKR 8,900']): out.append(text(x + 22, ty0 + TAGH - 62 + k * 20, ln, 13.5, fg))
    out.append(text(tx0, ty0 + TAGH + 34, 'Swing tag, front and back', 18, MUTE))
Hh = TOP + RH * len(ROUTES) + 20
open(dest, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="{W}" height="{Hh}"><defs>{"".join(defs)}</defs><rect width="{W}" height="{Hh}" fill="{BG}"/>{"".join(out)}</svg>')
print('sheet', W, Hh)

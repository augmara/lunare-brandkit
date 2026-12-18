"""Round 3 artwork: phase band, bag faces, tag, box lid, lockups. Usage: art.py dir"""
import sys, json, math
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from kit import *
d = sys.argv[1]
V = json.load(open(f'{d}/word.json'))
FONT = 'Futura, Avenir Next, Helvetica Neue, sans-serif'
PAL = {'bw': dict(paper='#FFFFFF', ink='#111111'), 'olive': dict(paper='#F1EADF', ink='#525B2A'),
       'wb': dict(paper='#111111', ink='#FFFFFF'), 'co': dict(paper='#525B2A', ink='#F1EADF'), 'cream': dict(paper='#F1EADF', ink='#151515', band='#525B2A')}
MARK = 'crescent'
def mark(x, y, w, fill, key=None, anchor='c'):
    v = V[key or MARK]; b = v['bbox']; s = w / (b[2] - b[0])
    x0 = x - w / 2 if anchor == 'c' else x
    return f'<g transform="translate({x0 - b[0]*s:.2f},{y - b[3]*s:.2f}) scale({s:.5f})"><path d="{v["d"]}" fill="{fill}" fill-rule="evenodd"/></g>'   # y = baseline (bottom of bbox)
def text(x, y, s, size, fill, ls=0.3, anchor='middle', weight=500):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{size*ls:.2f}">{s}</text>'
# ---- phase band: new (ring), waxing crescent, first quarter, full, last quarter, waning crescent ----
def phase(kind, cx, cy, r, fill):
    if kind == 'full': return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}"/>'
    if kind == 'new':
        sw = r * 0.2; return f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r - sw/2:.2f}" fill="none" stroke="{fill}" stroke-width="{sw:.2f}"/>'
    if kind in ('q1', 'q3'):
        sweep = 1 if kind == 'q1' else 0
        return f'<path d="M{cx:.2f},{cy - r:.2f} A{r:.2f},{r:.2f} 0 0 {sweep} {cx:.2f},{cy + r:.2f} Z" fill="{fill}"/>'
    # crescent: outer semicircle on the lit side, inner arc bulging the same way
    sweep = 1 if kind == 'c1' else 0
    ri = r * 1.32   # radius of the shadow edge
    return f'<path d="M{cx:.2f},{cy - r:.2f} A{r:.2f},{r:.2f} 0 0 {sweep} {cx:.2f},{cy + r:.2f} A{ri:.2f},{ri:.2f} 0 0 {1 - sweep} {cx:.2f},{cy - r:.2f} Z" fill="{fill}"/>'
SEQ = ['new', 'c1', 'q1', 'full', 'q3', 'c3']
def band(x0, y0, w, rows, cell, fill, shift=3, start=0, fillr=0.46):
    out = []; n = int(math.ceil(w / cell)) + 2
    for j in range(rows):
        for i in range(-1, n):
            k = SEQ[(i + start + j * shift) % 6]
            out.append(phase(k, x0 + (i + 0.5) * cell, y0 + (j + 0.5) * cell, cell * fillr, fill))
    return ''.join(out)
def svg(w, h, body, bg=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + (f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else '') + body + '</svg>'
def clip(i, x, y, w, h, body): return f'<defs><clipPath id="k{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#k{i})">{body}</g>'
def save(name, s): open(f'{d}/{name}.svg', 'w').write(s)
CASES = {'title': ('crescent', 560, 330, 520), 'upper': ('upper', 640, 380, 600)}
for k, p in PAL.items():
  for cname, (mk, bw_, tw_, lw_) in CASES.items():
    P, I = p['paper'], p['ink']; B = p.get('band', I)
    Wd = 1500; cell = Wd / 7.5
    body = text(Wd/2, 150, 'OFFICE HOURS. AFTER HOURS.', 22, I, 0.28)
    body += mark(Wd/2, 760, bw_, I, mk)
    body += clip(1, 0, 0, Wd, Wd, band(-cell * 0.25, Wd - 2 * cell - 40, Wd + cell, 2, cell, B))
    save(f'bag_{cname}_{k}', svg(Wd, Wd, body, P))
    tw, th = 600, 1100; c2 = tw / 3.5
    front = mark(tw/2, 560, tw_, I, mk) + text(tw/2, 640, 'OFFICEWEAR', 19, I, 0.42) + clip(2, 0, 0, tw, th, band(-c2*0.25, th - c2 - 30, tw + c2, 1, c2, B)) + f'<circle cx="{tw/2}" cy="80" r="17" fill="none" stroke="{I}" stroke-width="3"/>'
    save(f'tag_{cname}_{k}', svg(tw, th, front, P))
    # box: lid with wordmark beside an open sheet of pattern tissue (one reference sheet)
    lid = f'<rect x="0" y="0" width="1100" height="1100" fill="{P}"/>' + mark(550, 590, lw_ * 0.9, I, mk) + f'<g transform="translate(1100,0)"><rect width="1100" height="1100" fill="{P}"/>' + clip(3, 0, 0, 1100, 1100, band(-80, -80, 1300, 8, 170, B, fillr=0.44)) + '</g>'
    save(f'box_{cname}_{k}', svg(2200, 1100, lid))
  save(f'pattern_{k}', svg(1500, 1500, band(-100, -100, 1700, 9, 200, p.get('band', p['ink']), fillr=0.44), p['paper']))
for name, fill in [('black', '#111111'), ('white', '#FFFFFF'), ('olive', '#525B2A'), ('cream', '#F1EADF')]:
    for key in ('crescent', 'halfmoon', 'plain', 'upper', 'upper_plain'):
        b = V[key]['bbox']; w = 2400; s = w / (b[2] - b[0]); h = (b[3] - b[1]) * s
        save(f'lock_{key}_{name}', svg(w + 80, round(h) + 80, mark(40, 40 + h, w, fill, key, 'l')))
print('ok')

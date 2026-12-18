"""Round 2 artwork: lockups, bag-face artwork and identity pieces. Usage: art.py dir"""
import sys, json
d = sys.argv[1]
V = json.load(open(f'{d}/r2.json'))
ID = {
 'A': dict(ground='#4A3A31', ink='#EFE6D8', tone='#5A483D', deep='#2E2420', pale='#B9A795', desc='officewear', font='Didot', ls=0.46, dsz=0.058, mono='A_mono'),
 'B': dict(ground='#B5A999', ink='#2B2826', tone='#978B7C', deep='#2B2826', pale='#EDE6DB', desc='OFFICEWEAR', font='Optima', ls=0.52, dsz=0.034, mono='B_mono'),
 'C': dict(ground='#8B9373', ink='#F0EADD', tone='#97A07F', deep='#4E553D', pale='#E9E3D3', desc='officewear', font='Didot', ls=0.4, dsz=0.05, mono='C_sym'),
}
def path(key, x, y, w=None, h=None, fill='#000'):
    b = V[key]['bbox']; gw, gh = b[2] - b[0], b[3] - b[1]; s = (w / gw) if w else (h / gh)
    return f'<g transform="translate({x - b[0]*s:.2f},{y - b[1]*s:.2f}) scale({s:.5f})"><path d="{V[key]["d"]}" fill="{fill}"/></g>', gw * s, gh * s
def lockup(k, cx, y, w, fill, desc=True):
    """Wordmark centred on cx with its top at y; the descriptor sits below. Returns svg and total height."""
    c = ID[k]; g, gw, gh = path(k, cx - w / 2, y, w=w, fill=fill)
    # optical centre: ignore the e's tail on A
    if not desc: return g, gh
    fs = w * c['dsz']; gap = gh * 0.34
    t = f'<text x="{cx + fs * c["ls"] / 2:.1f}" y="{y + gh + gap + fs:.1f}" font-family="{c["font"]}" font-size="{fs:.1f}" letter-spacing="{fs * c["ls"]:.1f}" text-anchor="middle" fill="{fill}">{c["desc"]}</text>'
    return g + t, gh + gap + fs
def phase(cx, cy, r, kind):
    if kind == 'full': return f'<circle cx="{cx}" cy="{cy}" r="{r}"/>'
    if kind == 'hr': return f'<path d="M{cx},{cy - r} A{r},{r} 0 0 1 {cx},{cy + r} Z"/>'
    if kind == 'hl': return f'<path d="M{cx},{cy - r} A{r},{r} 0 0 0 {cx},{cy + r} Z"/>'
    R2 = r * 1.5
    if kind == 'cr': return f'<path d="M{cx},{cy - r} A{r},{r} 0 0 1 {cx},{cy + r} A{R2},{R2} 0 0 0 {cx},{cy - r} Z"/>'
    return f'<path d="M{cx},{cy - r} A{r},{r} 0 0 0 {cx},{cy + r} A{R2},{R2} 0 0 1 {cx},{cy - r} Z"/>'
def band(x0, x1, cy, r, fill):
    seq = ['cr', 'hr', 'full', 'hl', 'cl']; out = []; step = r * 2.5; n = int((x1 - x0) / step); x = (x0 + x1) / 2 - (n - 1) * step / 2
    for i in range(n): out.append(phase(x + i * step, cy, r, seq[i % 5]))
    return f'<g fill="{fill}">{"".join(out)}</g>'
def rings(w, h, r, sw, stroke, pitch):
    out = []; j = 0; y = -r
    while y < h + r:
        x = -r + (pitch / 2 if j % 2 else 0)
        while x < w + r: out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}"/>'); x += pitch
        y += pitch * 0.866; j += 1
    return f'<g fill="none" stroke="{stroke}" stroke-width="{sw}">{"".join(out)}</g>'
def svg(w, h, body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{body}</svg>'

W, H = 1600, 1200
# bag-face artwork
c = ID['A']; g, th = lockup('A', W / 2 - 14, 0, 640, c['ink']); g, th = lockup('A', W / 2 - 14, (H - th) / 2 - 20, 640, c['ink'])
open(f'{d}/bag_A.svg', 'w').write(svg(W, H, f'<rect width="{W}" height="{H}" fill="{c["ground"]}"/>{g}'))
c = ID['B']; g, th = lockup('B', W / 2, 0, 760, c['tone']); g, th = lockup('B', W / 2, (H - th) / 2 - 60, 760, c['tone'])
open(f'{d}/bag_B.svg', 'w').write(svg(W, H, f'<rect width="{W}" height="{H}" fill="{c["ground"]}"/>{g}{band(150, W - 150, H - 150, 26, c["tone"])}'))
c = ID['C']; g, th = lockup('C', W / 2, 0, 520, c['ink']); top = (H - th) / 2 + 40
g, th = lockup('C', W / 2, top, 520, c['ink']); sy, sw_, sh_ = path('C_sym', W / 2 - 46, top - 130, h=68, fill=c['ink'])
open(f'{d}/bag_C.svg', 'w').write(svg(W, H, f'<rect width="{W}" height="{H}" fill="{c["ground"]}"/>{rings(W, H, 170, 30, c["tone"], 250)}{sy}{g}'))
# transparent lockups for overlays, cream
for k in 'ABC':
    g, th = lockup(k, 800, 40, 1400, '#F1EADF')
    open(f'{d}/lock_{k}.svg', 'w').write(svg(1600, int(th + 80), g))
print('ok')

"""Identity cards for round 2. Usage: card.py dir"""
import sys, json
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import importlib.util
d = sys.argv[1]
spec = importlib.util.spec_from_file_location('art', f'{d}/art.py'); sys.argv = ['art.py', d]; art = importlib.util.module_from_spec(spec); spec.loader.exec_module(art)
ID, path, lockup, band, rings, svg = art.ID, art.path, art.lockup, art.band, art.rings, art.svg
NAMES = {'A': 'Ribbon', 'B': 'Crescent', 'C': 'Eclipse'}
W, H = 1000, 1250
for k in 'ABC':
    c = ID[k]; fg = c['ink'] if k != 'B' else c['deep']; body = [f'<rect width="{W}" height="{H}" fill="{c["ground"]}"/>']
    if k == 'C': body.append(rings(W, H, 150, 26, c['tone'], 220))
    g, th = lockup(k, W / 2 - (10 if k == 'A' else 0), 0, 600 if k != 'B' else 680, fg); g, th = lockup(k, W / 2 - (10 if k == 'A' else 0), 330 - th / 2 + 60, 600 if k != 'B' else 680, fg)
    body.append(g)
    if k == 'B': body.append(band(120, W - 120, 640, 15, c['tone']))
    m, mw, mh = path(c['mono'], 96, 850, h=190 if k != 'C' else 120, fill=fg)
    if k == 'C': m, mw, mh = path(c['mono'], 96, 900, h=120, fill=fg)
    body.append(m)
    chips = [c['deep'], c['ground'], c['pale'], c['ink'] if k != 'B' else c['tone']]
    for i, col in enumerate(chips):
        x = W - 96 - (4 - i) * 118 + 8
        body.append(f'<rect x="{x}" y="930" width="104" height="104" fill="{col}" stroke="{fg}" stroke-opacity="0.25" stroke-width="1"/>')
        body.append(f'<text x="{x}" y="1066" font-family="Helvetica Neue" font-size="15.5" fill="{fg}" fill-opacity="0.8" letter-spacing="0.6">{col.upper()}</text>')
    body.append(f'<text x="96" y="1166" font-family="Helvetica Neue" font-size="19" fill="{fg}" fill-opacity="0.8" letter-spacing="1">{k}   {NAMES[k]}</text>')
    open(f'{d}/card_{k}.svg', 'w').write(svg(W, H, ''.join(body)))
print('cards ok')

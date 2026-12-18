import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import subprocess, os
from kitlib import *
import items as I
os.makedirs(f'{OUT}/tmp', exist_ok=True)
tiles = []
for cw in ('white', 'olive'):
    for name, fn, label, note, pw, rnd in I.ITEMS:
        s, w, h = I.trim_svg(fn, cw)
        p = f'{OUT}/tmp/{name}-{cw}.svg'; write(p, s)
        png = p[:-4] + '.png'
        subprocess.run(['rsvg-convert', '-h', '520', p, '-o', png], check=True); tiles.append(png)
    s, w, h = I.trim_svg(I.size_label, cw, 'UK 10'); p = f'{OUT}/tmp/size-{cw}.svg'; write(p, s)
    subprocess.run(['rsvg-convert', '-w', '900', p, '-o', p[:-4] + '.png'], check=True); tiles.append(p[:-4] + '.png')
n = len(tiles) // 2
for k, part in enumerate((tiles[:n], tiles[n:])):
    subprocess.run(['magick'] + part + ['-background', '#888888', '-gravity', 'center', '+smush', '18', '-bordercolor', '#888888', '-border', '18', f'{OUT}/tmp/sheet{k}.png'], check=True)
print('ok')

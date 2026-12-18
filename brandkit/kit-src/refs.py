import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
"""Flat reference sheets for image generation: one PNG per shot, showing the artwork the photograph must carry."""
import subprocess
from kitlib import *
import items as I
R = f'{OUT}/refs'; os.makedirs(R, exist_ok=True)
def panel(fn, cw, x, y, hh, *a):
    w, h, body = fn(cw, *a); s = hh / h
    inner = f'<rect width="{w}" height="{h}" fill="{CW[cw][0]}"/>' + clip(0, 0, w, h, body)
    return f'<g transform="translate({x},{y}) scale({s})">{inner}</g>', w * s
def sheet(name, panels, hh=1200, gap=60, bg='#B9B7B2'):
    x = gap; out = ''
    for fn, cw, *a in panels:
        g, w = panel(fn, cw, x, gap, hh, *a); out += g; x += w + gap
    p = f'{R}/{name}.svg'; write(p, svg(x, hh + 2 * gap, out, bg))
    subprocess.run(['rsvg-convert', '-h', '1400', p, '-o', p[:-4] + '.png'], check=True)
sheet('bags-bw', [(I.bag_front, 'white'), (I.bag_front, 'black')])
sheet('bags-olive', [(I.bag_front, 'cream'), (I.bag_front, 'olive')])
sheet('tags-black', [(I.tag_front, 'black'), (I.tag_pattern, 'black')])
sheet('tags-white', [(I.tag_front, 'white'), (I.tag_pattern, 'white')])
sheet('tags-olive', [(I.tag_front, 'olive'), (I.tag_pattern, 'olive')])
sheet('tags-cream', [(I.tag_front, 'cream'), (I.tag_pattern, 'cream')])
sheet('box-bw', [(I.box_lid, 'black'), (I.tissue, 'white')])
sheet('box-olive', [(I.box_lid, 'olive'), (I.tissue, 'cream')])
sheet('bags-burgundy', [(I.bag_front, 'wine'), (I.bag_front, 'burgundy')])
sheet('tags-burgundy', [(I.tag_front, 'burgundy'), (I.tag_pattern, 'burgundy')])
sheet('box-burgundy', [(I.box_lid, 'burgundy'), (I.tissue, 'wine')])
sheet('stationery', [(I.card_front, 'white'), (I.card_back, 'white'), (I.card_front, 'black')], 700)
sheet('thank-you', [(I.thank_you, 'white'), (I.thank_you_back, 'white'), (I.thank_you, 'black')], 800)
sheet('label', [(I.woven_label, 'white'), (I.tag_pattern, 'white')], 500)
write(f'{R}/wordmark.svg', svg(1600, 620, mark(800, 310, 1300, NERO), BIANCO))
subprocess.run(['rsvg-convert', '-w', '1600', f'{R}/wordmark.svg', '-o', f'{R}/wordmark.png'], check=True)
print(sorted(f for f in os.listdir(R) if f.endswith('.png')))

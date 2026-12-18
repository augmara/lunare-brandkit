import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import subprocess
from kitlib import *
import items as I
W, H, G = 60, 40, 8
out = ''
for i, cw in enumerate(CW):
    x = G + (i % 2) * (W + G); y = G + (i // 2) * (H + G + 5)
    w, h, body = I.care_label(cw)
    out += f'<g transform="translate({x},{y})"><rect width="{w}" height="{h}" fill="{CW[cw][0]}"/>{clip(0, 0, w, h, body)}</g>'
    out += text(x, y + H + 3.4, CW[cw][2], 2.1, '#55524E', 400, 0.04)
tw, th = 2 * W + 3 * G, 3 * (H + G + 5) + G
write(f'{OUT}/care-sheet.svg', svg(tw, th, out, '#D9D6D0'))
subprocess.run(['rsvg-convert', '-w', '2400', f'{OUT}/care-sheet.svg', '-o', f'{OUT}/care-sheet.png'], check=True)
s, w, h = I.trim_svg(I.care_label, 'black'); write(f'{OUT}/care-black.svg', s)
subprocess.run(['rsvg-convert', '-w', '1800', f'{OUT}/care-black.svg', '-o', f'{OUT}/care-black.png'], check=True)

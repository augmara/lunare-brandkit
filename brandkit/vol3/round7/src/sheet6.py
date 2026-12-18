"""Round 6 identity sheet. Usage: python3 -I sheet6.py <dir>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import art6 as A
out = sys.argv[1]
INK, WHT, OLV, CRM = A.INK, A.WHT, A.OLV, A.CRM
W, M, G = 3000, 90, 30
BG, MUTE = '#E9E7E2', '#6B6862'
b = []
def lab(x, y, s, fill=MUTE, size=22): return A.text(x, y, s, size, fill, 0.06, 400, 'start')
# row 1: wordmark on four grounds
pw = (W - 2 * M - 3 * G) / 4; ph = 560; y = 150
b.append(lab(M, 100, 'Wordmark, positive and inverse', INK, 30))
for i, (bg, fg, nm) in enumerate([(WHT, INK, 'Black on white'), (INK, WHT, 'White on black'), (CRM, OLV, 'Olive on cream'), (OLV, CRM, 'Cream on olive')]):
    x = M + i * (pw + G)
    b.append(f'<rect x="{x}" y="{y}" width="{pw}" height="{ph}" fill="{bg}"/>' + A.mark(x + pw / 2, y + ph / 2, pw * (0.56 if A.CASE == 'upper' else 0.46), fg))
    b.append(lab(x, y + ph + 38, nm))
# row 2: colour
y2 = y + ph + 150
b.append(lab(M, y2 - 40, 'Colour', INK, 30))
sw = (W - 2 * M - 3 * G) / 4; sh = 230
for i, (c, nm, fg) in enumerate([(INK, 'Black  #111111', WHT), (WHT, 'White  #FFFFFF', INK), (OLV, 'Olive  #525B2A', CRM), (CRM, 'Cream  #F1EADF', OLV)]):
    x = M + i * (sw + G)
    b.append(f'<rect x="{x}" y="{y2}" width="{sw}" height="{sh}" fill="{c}"/>' + lab(x + 30, y2 + sh - 32, nm, fg, 24))
# row 3: the magnolia line, as a row of stems and as an all-over pattern
y3 = y2 + sh + 150
b.append(lab(M, y3 - 40, 'Magnolia line: a row of stems for outer packaging, the all-over pattern for tissue and linings', INK, 30))
gw = (W - 2 * M - G) / 2; gh = gw * 640 / 1500
for i, (bg, fg) in enumerate([(WHT, INK), (CRM, OLV)]):
    x = M + i * (gw + G)
    inner = f'<g transform="translate({x},{y3}) scale({gw / 1500})">' + A.garden(1500, 640, fg, 1.0, 1.2) + '</g>'
    b.append(f'<rect x="{x}" y="{y3}" width="{gw}" height="{gh}" fill="{bg}"/>' + A.clip(x, y3, gw, gh, inner))
y4 = y3 + gh + G
th = 560
for i, (bg, fg) in enumerate([(WHT, INK), (INK, WHT), (CRM, OLV), (OLV, CRM)]):
    x = M + i * (pw + G)
    b.append(f'<rect x="{x}" y="{y4}" width="{pw}" height="{th}" fill="{bg}"/>' + A.clip(x, y4, pw, th, A.tile(x - 30, y4 - 190, pw + 60, fg, 0.5)))
H = y4 + th + M
open(f'{out}/sheet6{A.SUF}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="{BG}"/>{"".join(b)}</svg>')
print('sheet', W, H)

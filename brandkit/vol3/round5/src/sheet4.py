import sys, json
D = __file__.rsplit('/', 1)[0]; sys.path.insert(0, D); sys.argv = ['x', D]
from art2 import *
MUTE = '#8A867E'
o = []; Wd = 3000; PW = 1500; PH = 760
def lab(x, y, t, fill=MUTE): return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="24" fill="{fill}" letter-spacing="2">{t}</text>'
y = 0
for key, w, nm in (('plain', 760, 'TITLE CASE'), ('upper_plain', 860, 'UPPERCASE')):
    for i, (bg, fg) in enumerate(((WHT, INK), (INK, WHT))):
        x = i * PW
        o.append(f'<rect x="{x}" y="{y}" width="{PW}" height="{PH}" fill="{bg}"/>' + mark(x + PW/2, y + PH/2 + 90, w, fg, key)); o.append(lab(x + 60, y + 70, nm, MUTE if i == 0 else '#777777'))
    y += PH
for i, (bg, fg, bd, key) in enumerate(((CRM, OLV, OLV, 'plain'), (WHT, INK, INK, 'upper_plain'))):
    x = i * PW
    o.append(f'<rect x="{x}" y="{y}" width="{PW}" height="{PH + 140}" fill="{bg}"/>' + mark(x + PW/2, y + 300, 430 if key == 'plain' else 500, fg, key))
    o.append(clip(x, y, PW, PH + 140, band(x, y + PH + 140 - 2.045 * 190 - 30, PW, 2, 190, bd)))
y += PH + 140
o.append(f'<rect x="0" y="{y}" width="{Wd}" height="860" fill="#F6F4EF"/>')
o.append(f'<image href="construct4.png" x="60" y="{y + 110}" width="1900" height="{1900*654/1885:.0f}"/>')
o.append(lab(60, y + 70, 'CONSTRUCTION: ONE STEM WIDTH, ONE CIRCLE, 8u x-HEIGHT, 11u CAP HEIGHT')); o.append(lab(2080, y + 70, 'SMALL SIZES'))
yy = y + 200
for w in (320, 190, 110, 64):
    o.append(mark(2080, yy, w, INK, 'plain', 'l')); o.append(mark(2080 + 420, yy, w * 1.12, INK, 'upper_plain', 'l')); yy += w * 0.2 + 70
y += 860
open(D + '/sheet4.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {Wd} {y}" width="{Wd}" height="{y}">{"".join(o)}</svg>')
# master for Illustrator
o = []; y = 200
def l2(t, yy): return f'<text x="200" y="{yy}" font-family="Helvetica" font-size="28" fill="#777777">{t}</text>'
for key, name in (('plain', 'Lunare wordmark, title case'), ('upper_plain', 'LUNARE wordmark, uppercase')):
    v = V[key]; b = v['bbox']; s = 0.5; h = (b[3] - b[1]) * s
    o.append(l2(name, y - 40)); o.append(f'<g id="{key}" transform="translate({200 - b[0]*s:.2f},{y - b[1]*s:.2f}) scale({s})"><path d="{v["d"]}" fill="#111111" fill-rule="evenodd"/></g>'); y += h + 160
o.append(l2('Band: full discs and half discs', y - 40)); o.append(f'<g id="band">{clip(200, y, 2400, 700, band(200, y, 2400, 2, 220, INK))}</g>'); y += 600
o.append(l2('Colour: black #111111, white #FFFFFF, olive #525B2A, cream #F1EADF', y - 40))
for i, c in enumerate((INK, WHT, OLV, CRM)): o.append(f'<rect x="{200 + i*260}" y="{y}" width="220" height="220" fill="{c}" stroke="#cccccc" stroke-width="1"/>')
y += 320
open(D + '/master4.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3400 {round(y)}" width="3400" height="{round(y)}">{"".join(o)}</svg>')

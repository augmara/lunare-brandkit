import sys, json
D = __file__.rsplit('/', 1)[0]; sys.path.insert(0, D); sys.argv = ['x', D]
src = open(D + '/art.py').read().split("CASES = {")[0].replace("sys.path.insert(0, __file__.rsplit('/', 1)[0])", "")
exec(src)
INK, WHT, OLV, CRM, MUTE = '#111111', '#FFFFFF', '#525B2A', '#F1EADF', '#8A867E'
o = []; Wd = 3000; PW = 1500; PH = 760
def lab(x, y, t, fill=MUTE): return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="24" fill="{fill}" letter-spacing="2">{t}</text>'
y = 0
for key, w, nm in (('crescent', 760, 'TITLE CASE'), ('upper', 860, 'UPPERCASE')):
    for i, (bg, fg) in enumerate(((WHT, INK), (INK, WHT))):
        x = i * PW
        o.append(f'<rect x="{x}" y="{y}" width="{PW}" height="{PH}" fill="{bg}"/>' + mark(x + PW/2, y + PH/2 + 90, w, fg, key))
        o.append(lab(x + 60, y + 70, nm, MUTE if i == 0 else '#777777'))
    y += PH
# olive / cream strip
for i, (bg, fg, bd) in enumerate(((CRM, INK, OLV), (OLV, CRM, CRM))):
    x = i * PW
    o.append(f'<rect x="{x}" y="{y}" width="{PW}" height="{PH}" fill="{bg}"/>' + mark(x + PW/2, y + 330, 620, fg, 'crescent' if i == 0 else 'upper'))
    o.append(f'<defs><clipPath id="s{i}"><rect x="{x}" y="{y}" width="{PW}" height="{PH}"/></clipPath></defs><g clip-path="url(#s{i})">{band(x - 60, y + PH - 300, PW + 300, 2, 150, bd)}</g>')
y += PH
# construction + small sizes
o.append(f'<rect x="0" y="{y}" width="{Wd}" height="900" fill="#F6F4EF"/>')
o.append(f'<image href="construct.png" x="60" y="{y + 110}" width="1900" height="{1900*654/1885:.0f}"/>')
o.append(lab(60, y + 70, 'CONSTRUCTION: 1u STEM, 8u CIRCLE, CRESCENT FROM TWO CIRCLES'))
o.append(lab(2080, y + 70, 'SMALL SIZES'))
yy = y + 190
for w in (320, 190, 110, 64):
    o.append(mark(2080, yy, w, INK, 'crescent', 'l')); o.append(mark(2080 + 420, yy, w * 1.12, INK, 'upper', 'l')); yy += w * 0.2 + 62
o.append(lab(2080, y + 640, 'ALTERNATIVE TOUCH: HALF-MOON e'))
o.append(mark(2080, y + 790, 380, INK, 'halfmoon', 'l'))
y += 900
open(D + '/sheet.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {Wd} {y}" width="{Wd}" height="{y}">{"".join(o)}</svg>')
print(y)

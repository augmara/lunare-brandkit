import sys, json
D = __file__.rsplit('/', 1)[0]; sys.path.insert(0, D); sys.argv = ['x', D]
src = open(D + '/art.py').read().split("CASES = {")[0].replace("sys.path.insert(0, __file__.rsplit('/', 1)[0])", "")
exec(src)
o = []; y = 200
def lab(t, yy): return f'<text x="200" y="{yy}" font-family="Helvetica" font-size="28" fill="#777777">{t}</text>'
for key, name in (('crescent', 'Lunare wordmark, title case'), ('upper', 'LUNARE wordmark, uppercase'), ('plain', 'Title case without the crescent (reference)'), ('halfmoon', 'Alternative touch: half-moon e')):
    v = V[key]; b = v['bbox']; s = 0.5; h = (b[3] - b[1]) * s
    o.append(lab(name, y - 40)); o.append(f'<g id="{key}" transform="translate({200 - b[0]*s:.2f},{y - b[1]*s:.2f}) scale({s})"><path d="{v["d"]}" fill="#111111" fill-rule="evenodd"/></g>'); y += h + 160
o.append(lab('Moon-phase band: new, waxing crescent, first quarter, full, last quarter, waning crescent', y - 40))
o.append(f'<g id="phase-band">{band(200, y, 2400, 2, 200, "#111111")}</g>'); y += 560
o.append(lab('Colour: black #111111, white #FFFFFF, olive #525B2A, cream #F1EADF', y - 40))
for i, c in enumerate(('#111111', '#FFFFFF', '#525B2A', '#F1EADF')): o.append(f'<rect x="{200 + i*260}" y="{y}" width="220" height="220" fill="{c}" stroke="#cccccc" stroke-width="1"/>')
y += 320
open(D + '/master.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 3400 {round(y)}" width="3400" height="{round(y)}">{"".join(o)}</svg>')

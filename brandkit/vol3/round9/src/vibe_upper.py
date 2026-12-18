"""References for the confirmed look in uppercase: the client's LUNARE master, and a tag front with the name set vertically."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DS = re.findall(r'\sd="([^"]+)"', open(f'{HERE}/wm_src.svg').read())
X0, Y0, X1, Y1 = 100.108, 100.108, 1100.106, 300.324; W, H = X1 - X0, Y1 - Y0
P = ''.join(f'<path d="{d}"/>' for d in DS)
def mark(cx, cy, w, fill, rot=0):
    s = w / W
    return f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s}) translate({-(X0 + X1) / 2},{-(Y0 + Y1) / 2})" fill="{fill}">{P}</g>'
def save(n, w, h, bg, body): open(f'{HERE}/{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')
save('u_wm', 1600, 560, '#FFFFFF', mark(800, 280, 1300, '#111111'))
tw, th = 600, 1100; L = 960; hh = L * H / W; CUT = 0.10
for n, bg, fg in (('u_tag_inv', '#111111', '#FFFFFF'), ('u_tag_pos', '#FFFFFF', '#111111')):
    body = f'<ellipse cx="{tw/2 - 60}" cy="72" rx="34" ry="11" fill="#8A8A86"/>'
    body += f'<clipPath id="c"><rect width="{tw}" height="{th}"/></clipPath><g clip-path="url(#c)">' + mark(tw + hh * CUT - hh / 2, th - 66 - L / 2, L, fg, -90) + '</g>'
    save(n, tw, th, bg, body)
print(round(hh))

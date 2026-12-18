"""References for the confirmed look: title-case Novantique wordmark, and a tag front with the name set vertically."""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
t = json.load(open(f'{HERE}/tc_word.json'))['title_m30']
X0, Y0, X1, Y1 = t['bbox']; W, H = X1 - X0, Y1 - Y0
P = ''.join(f'<path d="{d}"/>' for d in t['d'])
def mark(cx, cy, w, fill, rot=0):
    s = w / W
    return f'<g transform="translate({cx},{cy}) rotate({rot}) scale({s}) translate({-(X0 + X1) / 2},{-(Y0 + Y1) / 2})" fill="{fill}">{P}</g>'
def save(n, w, h, bg, body): open(f'{HERE}/{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>')
save('v_wm', 1600, 640, '#FFFFFF', mark(800, 320, 1250, '#111111'))
# tag front, 600 x 1100: name set vertically, reading upward, running the length of the tag and bleeding off the right edge
tw, th = 600, 1100; L = 950; hh = L * H / W; CUT = 0.07
for n, bg, fg in (('v_tag_inv', '#111111', '#FFFFFF'), ('v_tag_pos', '#FFFFFF', '#111111')):
    body = f'<ellipse cx="{tw/2}" cy="72" rx="34" ry="11" fill="#8A8A86"/>'
    body += f'<clipPath id="c"><rect width="{tw}" height="{th}"/></clipPath><g clip-path="url(#c)">' + mark(tw + hh * CUT - hh / 2, th - 70 - L / 2, L, fg, -90) + '</g>'
    save(n, tw, th, bg, body)
print(round(hh))

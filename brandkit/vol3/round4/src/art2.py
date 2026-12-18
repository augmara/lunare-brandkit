"""Round 4 artwork: plain bold wordmark, band of discs and half-discs. Usage: art2.py dir"""
import sys, json, math
d = sys.argv[1]
V = json.load(open(f'{d}/word.json'))
FONT = 'Futura, Avenir Next, Helvetica Neue, sans-serif'
INK, WHT, OLV, CRM = '#111111', '#FFFFFF', '#525B2A', '#F1EADF'
PAL = {'bw': (WHT, INK, INK), 'cream': (CRM, INK, OLV), 'wb': (INK, WHT, WHT), 'olive': (OLV, CRM, CRM)}
def mark(x, y, w, fill, key, anchor='c'):
    v = V[key]; b = v['bbox']; s = w / (b[2] - b[0]); x0 = x - w / 2 if anchor == 'c' else x
    return f'<g transform="translate({x0 - b[0]*s:.2f},{y - b[3]*s:.2f}) scale({s:.5f})"><path d="{v["d"]}" fill="{fill}" fill-rule="evenodd"/></g>'
def text(x, y, s, size, fill, ls=0.3, anchor='middle', weight=500):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{size*ls:.2f}">{s}</text>'
ROWS = ['FHFHFFH', 'HFFHFHF', 'FHFFHFH', 'FFHFHFH']
def band(x0, y0, w, rows, dia, fill, gap=None, offs=(0.45, 0.1, 0.7, 0.3)):
    """Rows of touching full discs (F) and half discs (H, flat side left), bleeding off both sides."""
    gap = dia * 0.045 if gap is None else gap; out = []; r = dia / 2
    for j in range(rows):
        seq = ROWS[j % len(ROWS)]; x = x0 - dia * offs[j % len(offs)]; i = 0; cy = y0 + j * (dia + gap) + r
        while x < x0 + w + dia:
            k = seq[i % len(seq)]; i += 1
            if k == 'F': out.append(f'<circle cx="{x + r:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{fill}"/>'); x += dia + gap
            else: out.append(f'<path d="M{x:.2f},{cy - r:.2f} A{r:.2f},{r:.2f} 0 0 1 {x:.2f},{cy + r:.2f} Z" fill="{fill}"/>'); x += r + gap
    return ''.join(out)
def svg(w, h, body, bg=None):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + (f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else '') + body + '</svg>'
nclip = [0]
def clip(x, y, w, h, body):
    nclip[0] += 1; return f'<defs><clipPath id="k{nclip[0]}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs><g clip-path="url(#k{nclip[0]})">{body}</g>'
def save(name, s): open(f'{d}/{name}.svg', 'w').write(s)
CASES = {'title': ('plain', 600, 340), 'upper': ('upper_plain', 680, 390)}
if __name__ == '__main__':
    for k, (P, I, B) in PAL.items():
        for cname, (mk, bw_, tw_) in CASES.items():
            Wd, Hd = 1500, 1740; dia = Wd / 5.6
            body = text(Wd/2, 190, 'OFFICE HOURS. AFTER HOURS.', 23, I, 0.28) + mark(Wd/2, 880, bw_, I, mk)
            body += clip(0, 0, Wd, Hd, band(0, Hd - 2.42 * dia, Wd, 3, dia, B))
            save(f'r4_bag_{cname}_{k}', svg(Wd, Hd, body, P))
            tw, th = 600, 1100; d2 = tw / 3.9
            front = mark(tw/2, 540, tw_, I, mk) + text(tw/2, 622, 'OFFICEWEAR', 19, I, 0.42) + clip(0, 0, tw, th, band(0, th - 1.45 * d2, tw, 2, d2, B)) + f'<circle cx="{tw/2}" cy="80" r="17" fill="none" stroke="{I}" stroke-width="3"/>'
            save(f'r4_tag_{cname}_{k}', svg(tw, th, front, P))
        save(f'r4_pattern_{k}', svg(1500, 1500, clip(0, 0, 1500, 1500, band(0, -60, 1500, 8, 210, B)), P))
    for name, fill in [('black', INK), ('white', WHT)]:
        for key in ('plain', 'upper_plain'):
            b = V[key]['bbox']; w = 2400; s = w / (b[2] - b[0]); h = (b[3] - b[1]) * s
            save(f'r4_lock_{key}_{name}', svg(w + 80, round(h) + 80, mark(40, 40 + h, w, fill, key, 'l')))
    print('ok')

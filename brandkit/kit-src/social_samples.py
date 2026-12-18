import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
"""Sample social posts for Lunare: seven Instagram posts (1080 x 1350) and one story (1080 x 1920), plus a contact sheet.
Usage: python3 -I social_samples.py      Writes ../web-brandkit/downloads/social-samples/. Photographs come from ../web-brandkit/assets/photo and out/photos."""
import subprocess, shutil
from kitlib import *
import items as I

DEST = os.path.normpath(f'{HERE}/../web-brandkit/downloads/social-samples')
PHOTO = os.path.normpath(f'{HERE}/../web-brandkit/assets/photo')
TMP = f'{OUT}/build'; os.makedirs(TMP, exist_ok=True)
W, H = 1080, 1350
SOFT_ON = {NERO: '#66635F', OLIVA: '#7C8355', BIANCO: '#D9D6D0', CREMA: '#DCD5C6'}

def sh(*a): subprocess.run(list(a), check=True)
def lines(x, y, ls, size, fill, weight=300, lh=1.12, track=-0.02, anchor='start'):
    return ''.join(text(x, y + i * size * lh, t, size, fill, weight, track, anchor) for i, t in enumerate(ls))
def eyebrow(x, y, s, fill, anchor='start'):
    return text(x, y, s, 24, fill, 600, 0.24, anchor)
def fade(y0, y1, dark=0.62, up=False):
    """A black gradient over the photo between y0 and y1 (darkest at y1, or at y0 when up)."""
    a, b = (dark, 0) if up else (0, dark)
    return (f'<defs><linearGradient id="g{y0}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="{a}"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity="{b}"/></linearGradient></defs><rect x="0" y="{y0}" width="{W}" height="{y1 - y0}" fill="url(#g{y0})"/>')

def compose(name, w, h, bg, photos, body):
    """Ground colour, photographs placed as (path, x, y, pw, ph, gravity), then the vector overlay; written as JPG."""
    ov = f'{TMP}/_ov.png'; p = f'{TMP}/_ov.svg'; write(p, svg(w, h, body)); sh('rsvg-convert', '-w', str(w), p, '-o', ov)
    a = ['magick', '-size', f'{w}x{h}', f'xc:{bg}']
    for src, x, y, pw, ph, g in photos:
        a += ['(', src, '-resize', f'{pw}x{ph}^', '-gravity', g, '-extent', f'{pw}x{ph}', ')', '-gravity', 'northwest', '-geometry', f'+{x}+{y}', '-composite']
    a += [ov, '-gravity', 'northwest', '-composite', '-quality', '90', f'{DEST}/{name}.jpg']
    sh(*a)

M = 72      # outer margin

def p1_new_in():
    """New in: the blouse full-bleed, the piece named low, the name across the foot."""
    b = fade(640, H, 0.78) + eyebrow(M, 104, 'NEW IN', BIANCO)
    b += text(M, 1000, 'The magnolia blouse', 66, BIANCO, 300, -0.02) + text(M, 1048, 'Silk satin, in ivory', 28, BIANCO, 400, 0)
    b += mark_bottom(48, W - 48, H, BIANCO)
    compose('01-new-in', W, H, NERO, [(f'{PHOTO}/blouse.jpg', 0, 0, W, H, 'north')], clip(0, 0, W, H, b))

def p2_product():
    """Product card: the still life above, the piece and its details on cream below."""
    ph = 800
    b = eyebrow(M, ph + 100, 'THE MAGNOLIA BLOUSE', OLIVA)
    b += lines(M, ph + 178, ['Silk satin, a soft collar', 'and a covered placket.'], 54, NERO)
    b += text(M, ph + 340, 'UK 6 to UK 16  ·  Ivory and black', 26, '#66635F', 400, 0.01)
    b += mark(W - M - 105, H - 86, 210, NERO)
    compose('02-product', W, H, CREMA, [(f'{PHOTO}/still.jpg', 0, 0, W, ph, 'center')], b)

def p3_care():
    """Care: the six symbols from the care label, with their wording."""
    ink = OLIVA; b = eyebrow(M, 132, 'CARE', ink) + text(M, 236, 'Caring for silk', 92, ink, 300, -0.015)
    k = 6.2; top = 340; pitch = 128
    for i, (n, ln) in enumerate(I.CARE):
        y = top + i * pitch
        b += I.care_glyph(n, M, y, k, ink, 3.2) + text(M + 104, y + 42, ln.capitalize(), 38, ink, 400, -0.01)
        if i: b += f'<rect x="{M}" y="{y - 30}" width="{W - 2 * M}" height="1.5" fill="{ink}" opacity=".25"/>'
    b += mark(W / 2, H - 92, 200, ink)
    compose('03-care', W, H, CREMA, [], b)

def p4_size_guide():
    """Size guide: UK, EU and letter size, as printed on every label."""
    ink = NERO; soft = '#66635F'
    b = eyebrow(M, 132, 'SIZE GUIDE', ink) + text(M, 236, 'Find your size', 92, ink, 300, -0.015)
    cols = (M, 430, 790); y = 372
    for x, t in zip(cols, ('UK', 'EU', 'SIZE')):
        b += text(x, y, t, 24, soft, 600, 0.24)
    for i, uk in enumerate(I.SIZES):
        yy = 470 + i * 104; eu, letter = I.SIZE_SET[uk]
        b += f'<rect x="{M}" y="{yy - 66}" width="{W - 2 * M}" height="1.5" fill="{ink}" opacity=".18"/>'
        for x, t in zip(cols, (uk.split()[1], eu.split()[1], letter)):
            b += text(x, yy, t, 52, ink, 300, -0.01)
    b += text(M, 1150, 'Every Lunare label carries all three.', 30, soft, 400, 0)
    b += mark(W - M - 100, H - 92, 200, ink)
    compose('04-size-guide', W, H, BIANCO, [], b)

def p5_made_in():
    """Origin: olive ground, magnolia stems up the right, the line set large, the name across the foot."""
    ink = CREMA
    b = stem('A', 790, 1120, 560, ink, False, 1.6) + stem('C', 1010, 1120, 360, ink, True, 1.6)
    b += eyebrow(M, 132, 'MADE IN SRI LANKA', ink) + lines(M, 262, ['Cut and', 'finished', 'in Sri Lanka.'], 104, ink, 300, 1.04, -0.015)
    b += mark_bottom(48, W - 48, H, ink)
    compose('05-made-in-sri-lanka', W, H, OLIVA, [], clip(0, 0, W, H, b))

def p6_label():
    """Label detail: the folded size label in the hand, a short line beneath."""
    ph = 1000
    b = text(M, ph + 112, 'One label, three sizes.', 58, NERO, 300, -0.02)
    b += text(M, ph + 166, 'UK, EU and letter, on every piece', 26, '#66635F', 400, 0.01)
    b += mark(W - M - 90, ph + 270, 180, NERO)
    compose('06-label-detail', W, H, BIANCO, [(f'{OUT}/photos/size-folded-hand.png', 0, 0, W, ph, 'center')], b)

def p7_carousel_cover():
    """Carousel cover: black ground, the magnolia drawn large, an invitation to swipe."""
    ink = BIANCO
    b = stem('A', 700, 1350, 760, ink, False, 1.4) + stem('C', 1020, 1160, 520, ink, True, 1.4)
    b += eyebrow(M, 132, 'STYLE NOTES', ink) + lines(M, 262, ['Three ways', 'to wear the', 'magnolia', 'blouse'], 96, ink, 300, 1.06, -0.015)
    b += eyebrow(M, H - 84, 'SWIPE', ink) + f'<path d="M{M + 128},{H - 92} h44 m-12,-11 l12,11 l-12,11" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    b += mark(W - M - 100, H - 92, 200, ink)
    compose('07-carousel-cover', W, H, NERO, [], clip(0, 0, W, H, b))

def s1_story():
    """Story: the rail against a plain wall, the line set on the wall, room left for a link sticker."""
    w, h = 1080, 1920
    b = eyebrow(560, 300, 'NEW IN', NERO) + lines(560, 404, ['Back in', 'ivory, black', 'and olive.'], 84, NERO, 300, 1.08, -0.015)
    b += f'<rect x="700" y="1000" width="300" height="88" rx="44" fill="none" stroke="{NERO}" stroke-width="2" stroke-dasharray="10 8" opacity=".55"/>'
    b += text(850, 1053, 'Link sticker', 26, '#66635F', 400, 0.02, 'middle')
    b += mark_bottom(48, w - 48, h, NERO)
    compose('08-story-new-in', w, h, CREMA, [(f'{PHOTO}/rail.jpg', 0, 0, w, h, 'west')], clip(0, 0, w, h, b))

def sheet():
    names = sorted(f for f in os.listdir(DEST) if f.endswith('.jpg'))
    rows = []
    for r in range(0, len(names), 4):
        row = f'{TMP}/_row{r}.png'; rows.append(row)
        a = ['magick', '-background', '#F4F2EE']
        for n in names[r:r + 4]:
            a += ['(', f'{DEST}/{n}', '-resize', 'x675', '-bordercolor', '#F4F2EE', '-border', '24', ')']
        sh(*a, '-gravity', 'center', '+append', row)
    sh('magick', '-background', '#F4F2EE', *rows, '-gravity', 'west', '-append', '-quality', '88', f'{DEST}/social-samples-sheet.jpg')

if __name__ == '__main__':
    shutil.rmtree(DEST, ignore_errors=True); os.makedirs(DEST)
    for fn in (p1_new_in, p2_product, p3_care, p4_size_guide, p5_made_in, p6_label, p7_carousel_cover, s1_story):
        fn(); print('made', fn.__name__)
    sheet(); print('sheet')

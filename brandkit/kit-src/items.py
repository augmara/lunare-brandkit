"""Lunare brand kit: every printed piece, drawn in millimetres. Each function returns (width, height, body) for one colourway;
the body may run past the trim box (bleed). Sizes are working sizes, not a supplier's dielines."""
from kitlib import *

BLEED = 3
SOFT = {'white': '#66635F', 'black': '#A9A7A2', 'cream': OLIVA, 'olive': CREMA, 'wine': BORDEAUX, 'burgundy': CREMA}

def _garden(w, h, ink, name_top):
    """Four magnolia stems placed across a tall face (drawn for 250 x 330, scaled to w), all ending above name_top."""
    k = w / 250.0
    sw = 0.9
    parts = [stem('D', 20 * k, 95 * k, 75 * k, ink, True, sw), stem('B', 178 * k, 152 * k, 132 * k, ink, False, sw),
             stem('A', 96 * k, name_top - 6 * k, 152 * k, ink, False, sw), stem('C', 162 * k, name_top - 6 * k, 104 * k, ink, False, sw)]
    return ''.join(parts)

def bag_front(cw):
    paper, ink, _ = CW[cw]; w, h = 250, 330
    cap = (w - 20) * WMH / WMW
    body = _garden(w, h, ink, h - cap * 1.02) + mark_bottom(10, w - 10, h, ink)
    return w, h, body

_TY = json.load(open(f'{HERE}/ty_word.json'))['thank_it']       # "thank you", Novantique Serif Display Bold Italic, outlined in Illustrator (ty_make.jsx)
def _ty(letters, x, baseline, scale, fill):
    """Letters of "thank you" (indexes into _TY) with their left edge at x and their baseline at the given y."""
    x0 = min(_TY[i]['b'][0] for i in letters)
    return (f'<g transform="translate({x:.3f},{baseline:.3f}) scale({scale:.5f}) translate({-x0},{-551.2})" fill="{fill}">'
            + ''.join(f'<path d="{_TY[i]["d"]}"/>' for i in letters) + '</g>')

def thank_you(cw):
    """Thank-you card, front: the two words set very large and cut by the edges, the name small and complete."""
    paper, ink, _ = CW[cw]; w, h = 148, 105
    S = 158 / 429.0                                   # "thank" runs 5 mm past each side
    body = _ty([0, 1, 2, 3, 4], -5, 56.5, S, ink) + _ty([5, 6, 7], 44, 94.2, S, ink)
    body += mark(8 + 11.5, 95.5, 23, ink)
    return w, h, body

def thank_you_back(cw):
    """Thank-you card, back: the words run off the top edge; a short note, a place for a QR code, the name."""
    paper, ink, _ = CW[cw]; w, h = 148, 105; soft = SOFT[cw]
    S = 150 / 740.8
    body = _ty([0, 1, 2, 3, 4, 5, 6, 7], -1, 19.5, S, ink)
    body += text(w / 2, 47, 'FOR CHOOSING LUNARE', 2.5, ink, 600, 0.22, 'middle')
    body += text(w / 2, 56.5, 'Your piece was cut and finished with care.', 4.0, ink, 300, -0.01, 'middle')
    body += text(w / 2, 62.6, 'We hope you wear it often.', 4.0, ink, 300, -0.01, 'middle')
    body += f'<rect x="{w / 2 - 0.11}" y="72" width="0.22" height="18" fill="{ink}"/>'
    body += f'<rect x="24" y="73" width="16" height="16" fill="none" stroke="{ink}" stroke-width="0.22"/>' + text(32, 81.9, 'QR', 2.4, soft, 600, 0.2, 'middle')
    body += text(44.5, 80, 'Scan for care', 2.5, soft, 400, 0.01) + text(44.5, 83.8, 'and new pieces', 2.5, soft, 400, 0.01)
    body += mark(w / 2 + 12 + 14, 79.6, 28, ink) + text(w / 2 + 12, 87.2, 'Web address', 2.5, soft, 400, 0.01)
    return w, h, body

def box_lid(cw):
    paper, ink, _ = CW[cw]; w, h = 330, 250
    return w, h, mark_bottom(14, w - 14, h, ink)

def tag_front(cw):
    paper, ink, _ = CW[cw]; w, h = 55, 100
    return w, h, mark_side(w, 8, h - 6, ink)

_SOCIAL = json.load(open(f'{HERE}/social_icons.json'))['icons']    # Simple Icons (CC0), 24 x 24
SOCIAL = ['instagram', 'facebook', 'tiktok', 'whatsapp']
def _social_icons(cx, y, size, gap, ink):
    """The four social icons in a row, each size mm square, centred on cx, top at y."""
    x0 = cx - (len(SOCIAL) * size + (len(SOCIAL) - 1) * gap) / 2; k = size / 24
    return ''.join(f'<g transform="translate({x0 + i * (size + gap):.3f},{y:.3f}) scale({k:.5f})" fill="{ink}"><path d="{_SOCIAL[n]}"/></g>'
                   for i, n in enumerate(SOCIAL))

def tag_back(cw):
    """Swing tag, back (concept C): the name large across the top with the origin beneath, the middle left open
    (room for a QR code once there is a link), the care symbols and social icons gathered at the foot."""
    paper, ink, _ = CW[cw]; w, h = 55, 100
    body = mark(w / 2, 21, 43, ink) + text(w / 2, 33, 'MADE IN SRI LANKA', 2.0, ink, 600, 0.3, 'middle')
    body += care_row(w / 2, h - 29, 0.52, ink, 7.6)            # the six care symbols, about 43 mm across
    body += f'<rect x="{w / 2 - 4}" y="{h - 20.5}" width="8" height="0.2" fill="{ink}"/>'
    body += _social_icons(w / 2, h - 15, 5.2, 5.2, ink)
    return w, h, body

def tag_pattern(cw):
    paper, ink, _ = CW[cw]; w, h = 55, 100
    return w, h, tile(-22, -6, 104, ink, 0.6)

def tissue(cw):
    paper, ink, _ = CW[cw]; w, h = 500, 700
    return w, h, tile(-16, -4, 534, ink, 0.4)

def pattern_tile(cw):
    paper, ink, _ = CW[cw]; w, h = 300, 400
    return w, h, tile(-1, -1, 302, ink, 0.4)

def card_front(cw):
    paper, ink, _ = CW[cw]; w, h = 85, 55
    return w, h, mark_bottom(4.5, w - 4.5, h, ink)

def card_back(cw):
    paper, ink, _ = CW[cw]; w, h = 85, 55; soft = SOFT[cw]
    body = mark(6 + 10, 9.2, 20, ink)
    body += text(6, 34.5, 'Full name', 3.3, ink, 400, 0)
    for i, ln in enumerate(['Role', 'Phone number', 'Email address', 'Web address']):
        body += text(6, 39 + i * 3.6, ln, 2.45, soft, 400, 0.01)
    return w, h, body

def sticker(cw):
    paper, ink, _ = CW[cw]; w = h = 40
    return w, h, mark(20, 20, 25, ink)

def woven_label(cw):
    paper, ink, _ = CW[cw]; w, h = 60, 20
    return w, h, mark(30, 10, 31, ink)

def _care_glyph(name, ink, sw):
    """One care symbol drawn in a 10 x 9 box; sw is the stroke width in box units."""
    st = f'fill="none" stroke="{ink}" stroke-width="{sw:.3f}" stroke-linecap="round" stroke-linejoin="round"'
    return {
        # turn inside out: a T-shirt
        'shirt': f'<path {st} d="M3.4,0.9 L0.6,2.5 L1.5,4.6 L2.5,4.2 L2.5,8.4 L7.5,8.4 L7.5,4.2 L8.5,4.6 L9.4,2.5 L6.6,0.9 Q5,2.3 3.4,0.9 Z"/>',
        # do not bleach: a crossed triangle
        'no-bleach': f'<path {st} d="M5,1 L9.3,8.2 L0.7,8.2 Z"/><path {st} d="M1.4,1.9 L8.6,8.9"/><path {st} d="M8.6,1.9 L1.4,8.9"/>',
        # machine wash cold: a tub with one dot
        'wash-cold': f'<path {st} d="M0.7,2.6 L2,8.2 L8,8.2 L9.3,2.6"/><path {st} d="M0.9,3.6 Q1.95,2.8 3,3.6 Q4,4.4 5,3.6 Q6,2.8 7,3.6 Q8.05,4.4 9.1,3.6"/>'
                     f'<circle cx="5" cy="6.1" r="0.55" fill="{ink}"/>',
        # tumble dry low: a square holding a circle with one dot
        'tumble-low': f'<rect {st} x="0.9" y="0.5" width="8.2" height="8.2"/><circle {st} cx="5" cy="4.6" r="3"/><circle cx="5" cy="4.6" r="0.55" fill="{ink}"/>',
        # do not dry clean: a crossed circle
        'no-dry-clean': f'<circle {st} cx="5" cy="4.6" r="3.7"/><path {st} d="M1.9,1.5 L8.1,7.7 M8.1,1.5 L1.9,7.7"/>',
        # iron at low heat: an iron with one dot
        'iron-low': f'<path {st} d="M0.6,8.2 L9.4,8.2 L9.4,4.7 L4,4.7 Q1.5,5 0.6,8.2 Z"/><path {st} d="M9.4,4.7 L9.4,1.7 L4.6,1.7"/><circle cx="5.7" cy="6.45" r="0.5" fill="{ink}"/>',
    }[name]

# (symbol, wording), in the order the client gave them
CARE = [('shirt', 'TURN ITEM INSIDE OUT'), ('no-bleach', 'DO NOT USE BLEACH'), ('wash-cold', 'MACHINE WASH COLD'),
        ('tumble-low', 'TUMBLE DRY ON LOW'), ('no-dry-clean', 'DO NOT DRY CLEAN'), ('iron-low', 'IRON ON LOW')]

def care_glyph(name, x, y, k, ink, sw_mm=0.3):
    """A care symbol at (x, y), its 10 x 9 box scaled by k, with a stroke of sw_mm millimetres."""
    return f'<g transform="translate({x:.3f},{y:.3f}) scale({k})">{_care_glyph(name, ink, sw_mm / k)}</g>'

def care_row(cx, y, k, ink, pitch):
    """All six care symbols in one row, centred on cx, top at y; pitch = distance between symbol origins (mm)."""
    x0 = cx - (pitch * (len(CARE) - 1) + 10 * k) / 2
    return ''.join(care_glyph(n, x0 + i * pitch, y, k, ink) for i, (n, _) in enumerate(CARE))

def care_label(cw):
    """Care label, 60 x 45 mm, sewn along the left edge (6 mm kept clear): the name and origin, then one line per instruction."""
    paper, ink, _ = CW[cw]; w, h = 60, 45
    body = mark(8 + 8.5, 8.2, 17, ink) + text(w - 6, 8.95, 'MADE IN SRI LANKA', 1.85, ink, 600, 0.2, 'end')
    body += f'<rect x="8" y="12.6" width="{w - 14}" height="0.2" fill="{ink}"/>'
    k = 0.4; top = 16.2; pitch = 4.3
    for i, (n, ln) in enumerate(CARE):
        y = top + i * pitch
        body += care_glyph(n, 8, y, k, ink, 0.22) + text(14, y + 2.5, ln, 1.95, ink, 400, 0.14)
    return w, h, body

SIZES = ['UK 6', 'UK 8', 'UK 10', 'UK 12', 'UK 14', 'UK 16']
# UK women's size -> (EU, letter), standard conversion
SIZE_SET = {'UK 6': ('EUR 34', 'XS'), 'UK 8': ('EUR 36', 'S'), 'UK 10': ('EUR 38', 'M'),
            'UK 12': ('EUR 40', 'L'), 'UK 14': ('EUR 42', 'XL'), 'UK 16': ('EUR 44', 'XXL')}
def size_label(cw, size='UK 8'):
    """Flat size label, 60 x 12 mm: the wordmark, a rule, then UK, EU and letter size stacked in one centred column."""
    paper, ink, _ = CW[cw]; w, h = 60, 12
    eu, letter = SIZE_SET[size]
    body = mark(5 + 10.5, 6, 21, ink) + f'<rect x="39.9" y="2.2" width="0.22" height="7.6" fill="{ink}"/>'
    for y, s in ((4.0, size), (6.9, eu), (9.8, letter)):
        body += text(50, y, s, 2.4, ink, 400, 0.03, 'middle')
    return w, h, body
FOLD = 8   # mm at the top kept clear for the fold and seam
def size_label_folded(cw, size='UK 8'):
    """Folded loop size label, 20 x 60 mm face, sewn into the side seam: the wordmark reads top to bottom,
    the sizes stack underneath, made-in line at the foot."""
    paper, ink, _ = CW[cw]; w, h = 20, 60
    eu, letter = SIZE_SET[size]
    body = mark(w / 2, FOLD + 16, 30, ink, 90)              # wordmark 30 mm long, y 9..39
    body += text(w / 2, 45.6, size, 2.9, ink, 400, 0.02, 'middle')
    body += text(w / 2, 49.4, eu, 2.9, ink, 400, 0.02, 'middle')
    body += text(w / 2, 53.2, letter, 2.9, ink, 400, 0.02, 'middle')
    body += text(w / 2, 57.0, 'MADE IN SRI LANKA', 1.35, ink, 600, 0.12, 'middle')
    return w, h, body

# name, function, label, note, preview width on the proof mat (percent), round
ITEMS = [
    ('tag-front', tag_front, 'Swing tag, front', '55 × 100 mm', 34, False),
    ('tag-back', tag_back, 'Swing tag, back', '55 × 100 mm', 34, False),
    ('tag-pattern', tag_pattern, 'Swing tag, magnolia', '55 × 100 mm', 34, False),
    ('bag-front', bag_front, 'Shopping bag, front and back', '250 × 330 mm', 52, False),
    ('box-lid', box_lid, 'Box lid', '330 × 250 mm', 78, False),
    ('tissue', tissue, 'Tissue sheet', '500 × 700 mm', 52, False),
    ('pattern-tile', pattern_tile, 'Pattern tile', '300 × 400 mm', 52, False),
    ('card-front', card_front, 'Business card, front', '85 × 55 mm', 64, False),
    ('card-back', card_back, 'Business card, back', '85 × 55 mm', 64, False),
    ('thank-you-card', thank_you, 'Thank-you card, front', '148 × 105 mm', 70, False),
    ('thank-you-back', thank_you_back, 'Thank-you card, back', '148 × 105 mm', 70, False),
    ('sticker', sticker, 'Seal sticker', '40 mm round', 38, True),
    ('woven-label', woven_label, 'Woven neck label', '60 × 20 mm', 68, False),
    ('care-label', care_label, 'Care label', '60 × 45 mm', 62, False),
]

def trim_svg(fn, cw, *a):
    """The piece at its trim size, drawing units = millimetres."""
    w, h, body = fn(cw, *a)
    return svg(w, h, clip(0, 0, w, h, body), CW[cw][0], 'mm'), w, h

def bleed_svg(fn, cw, *a):
    """The piece with 3 mm bleed on every side (page = trim + 6 mm)."""
    w, h, body = fn(cw, *a); B = BLEED
    inner = f'<rect x="{-B}" y="{-B}" width="{w + 2 * B}" height="{h + 2 * B}" fill="{CW[cw][0]}"/>' + clip(-B, -B, w + 2 * B, h + 2 * B, body)
    return svg(w + 2 * B, h + 2 * B, f'<g transform="translate({B},{B})">{inner}</g>', None, 'mm'), w, h

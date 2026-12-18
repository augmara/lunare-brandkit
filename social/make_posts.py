"""Lunare social posts: render a campaign file into finished JPGs.

    python3 -I social/make_posts.py social/campaigns/<name>.json

Writes social/out/<name>/<NN>-<file>.jpg and social/out/<name>/_sheet.jpg (all posts side by side).
Feed posts are 1080 x 1350 (4:5); stories are 1080 x 1920 (9:16).
Every line of copy is checked: too long for its space, or using a character the brand font lacks, stops the
render with a message saying which post and line to fix. See social/README.md for the layouts and their fields.
"""
import sys, os, json, re, subprocess, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_venv = os.path.join(ROOT, '.venv', 'bin', 'python')      # made by social/setup.sh
if os.path.exists(_venv) and os.path.realpath(sys.prefix) != os.path.realpath(os.path.join(ROOT, '.venv')):
    os.execv(_venv, [_venv, '-I', os.path.abspath(__file__)] + sys.argv[1:])
sys.path.insert(0, os.path.join(ROOT, 'brandkit', 'kit-src'))
from kitlib import NERO, BIANCO, OLIVA, CREMA, BORDEAUX, CW, mark, mark_bottom, stem, clip, text, text_width, svg, write, _font
import items as I

PHOTO_DIRS = [os.path.join(ROOT, 'social', 'photos'), os.path.join(ROOT, 'brandkit', 'web-brandkit', 'assets', 'photo'),
              os.path.join(ROOT, 'brandkit', 'kit-src', 'out', 'photos'), os.path.join(ROOT, 'brandkit', 'web-brandkit', 'assets', 'use')]
W, M = 1080, 72
LAYOUTS = {}

class CopyError(Exception): pass

def layout(name, default_pair):
    def reg(fn):
        LAYOUTS[name] = (fn, default_pair); return fn
    return reg

# ------------------------------------------------------------------ helpers
def mix(a, b, t):
    """a blended toward b by t (0..1), as hex."""
    pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]; pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x + (y - x) * t):02X}' for x, y in zip(pa, pb))

def check(post, s, size, weight, ls, maxw, what):
    """Stop with a clear message if s uses a character the font lacks or runs wider than maxw."""
    cmap = _font(weight)[2]
    bad = sorted({c for c in s if ord(c) not in cmap})
    if bad:
        raise CopyError(f'{post["_id"]}: {what} "{s}" uses {"".join(bad)!r}, which the brand font does not have. '
                        'Use plain Latin letters, digits and basic punctuation.')
    w = text_width(s, size, weight, ls)
    if w > maxw + 0.5:
        raise CopyError(f'{post["_id"]}: {what} "{s}" is too long for its space ({w:.0f}px of {maxw:.0f}px). '
                        'Shorten it or split it across more lines.')

def eyebrow(post, x, y, s, fill, maxw, anchor='start'):
    s = s.upper(); check(post, s, 24, 600, 0.24, maxw, 'eyebrow')
    return text(x, y, s, 24, fill, 600, 0.24, anchor)

def lines(post, x, y, ls, size, fill, maxw, weight=300, lh=1.08, track=-0.015, what='line', most=None):
    if isinstance(ls, str): ls = [ls]
    if most and len(ls) > most:
        raise CopyError(f'{post["_id"]}: {what} has {len(ls)} lines; this layout takes at most {most}.')
    out = ''
    for i, t in enumerate(ls):
        check(post, t, size, weight, track, maxw, what)
        out += text(x, y + i * size * lh, t, size, fill, weight, track)
    return out

def need(post, *keys):
    for k in keys:
        if not post.get(k):
            raise CopyError(f'{post["_id"]}: layout "{post["layout"]}" needs "{k}".')

def photo(post, key='photo'):
    p = post.get(key)
    if not p: raise CopyError(f'{post["_id"]}: layout "{post["layout"]}" needs "{key}".')
    cands = [p if os.path.isabs(p) else os.path.join(ROOT, p)] + [os.path.join(d, p) for d in PHOTO_DIRS]
    for c in cands:
        if os.path.isfile(c): return c
    raise CopyError(f'{post["_id"]}: photo "{p}" not found. Put it in social/photos/ or give a path from the repo root.')

def fade(y0, y1, w, dark):
    return (f'<defs><linearGradient id="f{y0}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="#000" stop-opacity="{dark}"/></linearGradient></defs><rect x="0" y="{y0}" width="{w}" height="{y1 - y0}" fill="url(#f{y0})"/>')

def name_mark(post, w, h, ink, default):
    """The name: 'large' runs across the foot, cut by the edge; 'small' sits bottom right; 'none' leaves it off."""
    n = post.get('name', default)
    if n == 'large': return mark_bottom(48, w - 48, h, ink)
    if n == 'small': return mark(w - M - 100, h - 92, 200, ink)
    if n == 'none': return ''
    raise CopyError(f'{post["_id"]}: "name" must be large, small or none.')

# ------------------------------------------------------------------ layouts
@layout('photo-full', 'black')
def photo_full(post, paper, ink, soft):
    """Photograph full-bleed, darkened toward the foot; headline and detail low; the name large across the foot."""
    h = 1350; on = BIANCO
    b = fade(560, h, W, 0.78)
    if post.get('eyebrow'):
        b += ('<defs><linearGradient id="ftop" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".38"/>'
              f'<stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient></defs><rect x="0" y="0" width="{W}" height="300" fill="url(#ftop)"/>')
        b += eyebrow(post, M, 104, post['eyebrow'], on, W - 2 * M)
    hl = post.get('lines') or []
    hl = [hl] if isinstance(hl, str) else hl
    y = 1048 - (len(hl) - 1) * 66 * 1.08 if post.get('detail') else 1090 - (len(hl) - 1) * 66 * 1.08
    b += lines(post, M, y, hl, 66, on, W - 2 * M, most=2, what='headline')
    if post.get('detail'):
        check(post, post['detail'], 28, 400, 0, W - 2 * M, 'detail'); b += text(M, 1096, post['detail'], 28, on, 400, 0)
    b += name_mark(post, W, h, on, 'large')
    return h, NERO, [(photo(post), 0, 0, W, h, post.get('focus', 'north'))], clip(0, 0, W, h, b)

@layout('photo-card', 'cream')
def photo_card(post, paper, ink, soft):
    """Photograph above, a plain panel below with eyebrow, two lines and a detail; the name small."""
    h = 1350; ph = 800
    b = ''
    if post.get('eyebrow'): b += eyebrow(post, M, ph + 100, post['eyebrow'], ink, W - 2 * M)
    b += lines(post, M, ph + 178, post.get('lines') or [], 54, ink, W - 2 * M, most=2, what='headline')
    if post.get('detail'):
        check(post, post['detail'], 26, 400, 0.01, W - 2 * M - 260, 'detail'); b += text(M, ph + 340, post['detail'], 26, soft, 400, 0.01)
    b += name_mark(post, W, h, ink, 'small')
    return h, paper, [(photo(post), 0, 0, W, ph, post.get('focus', 'center'))], b

@layout('photo-caption', 'white')
def photo_caption(post, paper, ink, soft):
    """Photograph over most of the frame, one line and a detail beneath; the name small."""
    h = 1350; ph = 1000
    b = lines(post, M, ph + 112, post.get('lines') or [], 58, ink, W - 2 * M, most=1, what='headline')
    if post.get('detail'):
        check(post, post['detail'], 26, 400, 0.01, W - 2 * M - 260, 'detail'); b += text(M, ph + 166, post['detail'], 26, soft, 400, 0.01)
    b += mark(W - M - 90, ph + 270, 180, ink) if post.get('name', 'small') == 'small' else name_mark(post, W, h, ink, 'none')
    return h, paper, [(photo(post), 0, 0, W, ph, post.get('focus', 'center'))], b

@layout('statement', 'olive')
def statement(post, paper, ink, soft):
    """Plain ground, a statement set large, the magnolia drawn up the right. swipe: true adds a swipe cue (carousel cover)."""
    h = 1350; flower = post.get('magnolia', True)
    maxw = 600 if flower else W - 2 * M
    b = ''
    if flower: b += stem('A', 790, 1120, 560, ink, False, 1.6) + stem('C', 1010, 1120, 360, ink, True, 1.6)
    if post.get('eyebrow'): b += eyebrow(post, M, 132, post['eyebrow'], ink, W - 2 * M)
    b += lines(post, M, 262, post.get('lines') or [], 100, ink, maxw, lh=1.04, most=4, what='statement')
    swipe = post.get('swipe')
    if swipe:
        b += eyebrow(post, M, h - 84, 'Swipe', ink, 300)
        b += f'<path d="M{M + 128},{h - 92} h44 m-12,-11 l12,11 l-12,11" fill="none" stroke="{ink}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
    b += name_mark(post, W, h, ink, 'small' if swipe else 'large')
    return h, paper, [], clip(0, 0, W, h, b)

@layout('list', 'white')
def list_post(post, paper, ink, soft):
    """A title and up to six short rows between hairlines (tips, fabric facts, what's inside). The name small."""
    h = 1350; need(post, 'title', 'rows')
    rows = post['rows']
    if len(rows) > 6: raise CopyError(f'{post["_id"]}: "rows" has {len(rows)} rows; this layout takes at most 6.')
    b = eyebrow(post, M, 132, post['eyebrow'], ink, W - 2 * M) if post.get('eyebrow') else ''
    b += lines(post, M, 236, post['title'], 92, ink, W - 2 * M, most=1, what='title')
    for i, r in enumerate(rows):
        y = 400 + i * 128
        if i: b += f'<rect x="{M}" y="{y - 74}" width="{W - 2 * M}" height="1.5" fill="{ink}" opacity=".25"/>'
        b += lines(post, M, y, r, 40, ink, W - 2 * M, weight=400, track=-0.01, most=1, what=f'row {i + 1}')
    b += name_mark(post, W, h, ink, 'small')
    return h, paper, [], b

@layout('care', 'cream')
def care(post, paper, ink, soft):
    """The six care symbols and their wording, exactly as on the care label. Optional: eyebrow, title."""
    h = 1350
    b = eyebrow(post, M, 132, post.get('eyebrow', 'Care'), ink, W - 2 * M)
    b += lines(post, M, 236, post.get('title', 'Caring for silk'), 92, ink, W - 2 * M, most=1, what='title')
    for i, (n, ln) in enumerate(I.CARE):
        y = 340 + i * 128
        b += I.care_glyph(n, M, y, 6.2, ink, 3.2) + text(M + 104, y + 42, ln.capitalize(), 38, ink, 400, -0.01)
        if i: b += f'<rect x="{M}" y="{y - 30}" width="{W - 2 * M}" height="1.5" fill="{ink}" opacity=".25"/>'
    b += mark(W / 2, h - 92, 200, ink)
    return h, paper, [], b

@layout('size-guide', 'white')
def size_guide(post, paper, ink, soft):
    """UK, EU and letter size for every size, as on the size labels. Optional: eyebrow, title, detail."""
    h = 1350
    b = eyebrow(post, M, 132, post.get('eyebrow', 'Size guide'), ink, W - 2 * M)
    b += lines(post, M, 236, post.get('title', 'Find your size'), 92, ink, W - 2 * M, most=1, what='title')
    cols = (M, 430, 790)
    for x, t in zip(cols, ('UK', 'EU', 'SIZE')): b += text(x, 372, t, 24, soft, 600, 0.24)
    for i, uk in enumerate(I.SIZES):
        yy = 470 + i * 104; eu, letter = I.SIZE_SET[uk]
        b += f'<rect x="{M}" y="{yy - 66}" width="{W - 2 * M}" height="1.5" fill="{ink}" opacity=".18"/>'
        for x, t in zip(cols, (uk.split()[1], eu.split()[1], letter)): b += text(x, yy, t, 52, ink, 300, -0.01)
    d = post.get('detail', 'Every Lunare label carries all three.')
    check(post, d, 30, 400, 0, W - 2 * M - 260, 'detail'); b += text(M, 1150, d, 30, soft, 400, 0)
    b += name_mark(post, W, h, ink, 'small')
    return h, paper, [], b

@layout('story', 'cream')
def story(post, paper, ink, soft):
    """Story (9:16): photograph full-bleed, a short line set on a plain part of it, the name large across the foot.
    text_at: [x, y] for the eyebrow (default [560, 300], the right half). link_sticker: true marks where the link sticker goes.
    The top 250px and bottom 300px sit under Instagram's own buttons: keep copy out of them."""
    h = 1920; x, y = post.get('text_at', [560, 300])
    on = BIANCO if post.get('ink') == 'light' else NERO
    b = eyebrow(post, x, y, post['eyebrow'], on, W - x - M) if post.get('eyebrow') else ''
    b += lines(post, x, y + 104, post.get('lines') or [], 84, on, W - x - M, most=4, what='headline')
    if post.get('link_sticker'):
        b += f'<rect x="{x + 140}" y="1000" width="300" height="88" rx="44" fill="none" stroke="{on}" stroke-width="2" stroke-dasharray="10 8" opacity=".55"/>'
        b += text(x + 290, 1053, 'Link sticker', 26, on, 400, 0.02, 'middle')
    b += name_mark(post, W, h, on, 'large')
    return h, paper, [(photo(post), 0, 0, W, h, post.get('focus', 'center'))], clip(0, 0, W, h, b)

# ------------------------------------------------------------------ render
def sh(*a): subprocess.run(list(a), check=True)

def render(post, dest, tmp):
    fn, default_pair = LAYOUTS[post['layout']]
    pair = post.get('pair', default_pair)
    if pair not in CW: raise CopyError(f'{post["_id"]}: "pair" must be one of {", ".join(CW)}.')
    paper, ink, _ = CW[pair]
    h, bg, photos, body = fn(post, paper, ink, mix(ink, paper, 0.42))
    ov, s = f'{tmp}/ov.png', f'{tmp}/ov.svg'
    write(s, svg(W, h, body)); sh('rsvg-convert', '-w', str(W), s, '-o', ov)
    a = ['magick', '-size', f'{W}x{h}', f'xc:{bg}']
    for src, x, y, pw, ph, g in photos:
        a += ['(', src, '-auto-orient', '-resize', f'{pw}x{ph}^', '-gravity', g, '-extent', f'{pw}x{ph}', ')', '-gravity', 'northwest', '-geometry', f'+{x}+{y}', '-composite']
    a += [ov, '-gravity', 'northwest', '-composite', '-colorspace', 'sRGB', '-quality', '90', dest]
    sh(*a)

def sheet(files, dest, tmp):
    rows = []
    for r in range(0, len(files), 4):
        row = f'{tmp}/row{r}.png'; rows.append(row)
        a = ['magick', '-background', '#F4F2EE']
        for f in files[r:r + 4]: a += ['(', f, '-resize', 'x675', '-bordercolor', '#F4F2EE', '-border', '24', ')']
        sh(*a, '-gravity', 'center', '+append', row)
    sh('magick', '-background', '#F4F2EE', *rows, '-gravity', 'west', '-append', '-quality', '88', dest)

def main(path):
    camp = json.load(open(path))
    name = os.path.splitext(os.path.basename(path))[0]
    posts = camp['posts'] if isinstance(camp, dict) else camp
    out = os.path.join(ROOT, 'social', 'out', name); tmp = os.path.join(out, '.tmp')
    errors = []
    for i, p in enumerate(posts, 1):           # check every post before drawing any
        p['_id'] = f'post {i} ({p.get("file", p.get("layout", "?"))})'
        if p.get('layout') not in LAYOUTS: errors.append(f'{p["_id"]}: unknown layout "{p.get("layout")}". Layouts: {", ".join(LAYOUTS)}.')
    if errors: sys.exit('\n'.join(errors))
    shutil.rmtree(out, ignore_errors=True); os.makedirs(tmp)
    made = []
    for i, p in enumerate(posts, 1):
        slug = re.sub(r'[^a-z0-9]+', '-', p.get('file', p['layout']).lower()).strip('-')
        dest = os.path.join(out, f'{i:02d}-{slug}.jpg')
        try: render(p, dest, tmp)
        except CopyError as e: errors.append(str(e)); continue
        made.append(dest); print('made', os.path.relpath(dest, ROOT))
    if made: sheet(made, os.path.join(out, '_sheet.jpg'), tmp)
    shutil.rmtree(tmp, ignore_errors=True)
    if errors: sys.exit('Not made:\n' + '\n'.join(errors))
    print(f'{len(made)} posts in {os.path.relpath(out, ROOT)}/ (overview: _sheet.jpg)')

if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    main(sys.argv[1])

import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
"""Build every flat file of the Lunare brand kit into ../web-brandkit (logos, pattern, print PDFs and previews, social, digital, zips).
Usage: python3 -I build.py            Photographs are added separately by photos.py."""
import subprocess, shutil, glob
from kitlib import *
import items as I

KIT = os.path.normpath(f'{HERE}/../web-brandkit')
TMP = f'{OUT}/build'; os.makedirs(TMP, exist_ok=True)
def sh(*a): subprocess.run(list(a), check=True)
def png(svg_s, dest, w=None, h=None, bg=None):
    p = f'{TMP}/_r.svg'; write(p, svg_s); os.makedirs(os.path.dirname(dest), exist_ok=True)
    a = ['rsvg-convert']
    if w: a += ['-w', str(w)]
    if h: a += ['-h', str(h)]
    if bg: a += ['-b', bg]
    sh(*a, p, '-o', dest)
def jpg(svg_s, dest, w=None, h=None, q=88):
    t = f'{TMP}/_j.png'; png(svg_s, t, w, h); os.makedirs(os.path.dirname(dest), exist_ok=True)
    sh('magick', t, '-background', 'white', '-alpha', 'remove', '-quality', str(q), dest)
def clean(pattern):
    for f in glob.glob(pattern): os.remove(f)
NAMES = {'white': 'black', 'black': 'white', 'cream': 'olive', 'olive': 'cream'}     # ink name for each ground

# ---------------------------------------------------------------- logos
def logos():
    d = f'{KIT}/downloads/logos'; clean(f'{d}/*'); os.makedirs(d, exist_ok=True)
    pad = WMH / 2                       # clear space: half the height of the L
    vb = f'{WX0 - pad:.2f} {WY0 - pad:.2f} {WMW + 2 * pad:.2f} {WMH + 2 * pad:.2f}'
    for ink, col in (('black', NERO), ('white', BIANCO), ('olive', OLIVA), ('cream', CREMA), ('burgundy', BORDEAUX)):
        s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" aria-label="Lunare"><title>Lunare</title><path fill="{col}" d="{WM_D}"/></svg>'
        write(f'{d}/lunare-wordmark-{ink}.svg', s)
        sh('rsvg-convert', '-w', '2400', f'{d}/lunare-wordmark-{ink}.svg', '-o', f'{d}/lunare-wordmark-{ink}.png')
    for ink in ('black', 'olive', 'burgundy'):
        sh('rsvg-convert', '-f', 'pdf', f'{d}/lunare-wordmark-{ink}.svg', '-o', f'{d}/lunare-wordmark-{ink}.pdf')

# ---------------------------------------------------------------- pattern
def pattern():
    for ink, col in (('black', NERO), ('white', BIANCO), ('olive', OLIVA), ('cream', CREMA), ('burgundy', BORDEAUX)):
        s = svg(TILE_W, TILE_H, tile(0, 0, TILE_W, col, 0.5))
        png(s, f'{KIT}/assets/magnolia-{ink}.png', 1500)
    png(svg(TILE_W, TILE_H, tile(0, 0, TILE_W, NERO, 0.5), BIANCO), f'{KIT}/downloads/lunare-magnolia-pattern.png', 2400)

# ---------------------------------------------------------------- print
def pdf_boxes(path, w, h, title):
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import RectangleObject
    r = PdfReader(path); wr = PdfWriter(); mm = 72 / 25.4; B = I.BLEED * mm
    for pg in r.pages:
        W, H = float(pg.mediabox.width), float(pg.mediabox.height)
        pg.bleedbox = RectangleObject([0, 0, W, H]); pg.trimbox = RectangleObject([B, B, W - B, H - B]); pg.artbox = RectangleObject([B, B, W - B, H - B])
        wr.add_page(pg)
    wr.add_metadata({'/Title': title, '/Author': 'Lunare', '/Subject': f'Trim {w} x {h} mm, 3 mm bleed'})
    with open(path, 'wb') as f: wr.write(f)

def print_files():
    d = f'{KIT}/downloads/print-ready'; shutil.rmtree(d, ignore_errors=True); os.makedirs(f'{d}/size-labels')
    clean(f'{KIT}/assets/print/*')
    manifest = []
    n = 0
    for name, fn, label, note, pw, rnd in I.ITEMS:
        for cw in CW:
            n += 1
            s, w, h = I.bleed_svg(fn, cw); p = f'{TMP}/_p.svg'; write(p, s)
            dest = f'{d}/Lunare-{name}-{cw}.pdf'
            sh('rsvg-convert', '-f', 'pdf', p, '-o', dest); pdf_boxes(dest, w, h, f'Lunare {label.lower()}, {CW[cw][2].lower()}')
            s2, w, h = I.trim_svg(fn, cw)
            jpg(s2, f'{KIT}/assets/print/{name}-{cw}.jpg', **({'w': 900} if w >= h else {'h': 900}))
            manifest.append(dict(name=name, cw=cw, label=label, note=note, pw=pw, round=rnd, pdf=f'downloads/print-ready/Lunare-{name}-{cw}.pdf', img=[f'assets/print/{name}-{cw}.jpg']))
    for cw in CW:
        pages = []; imgs = []
        for sz in I.SIZES:
            slug = sz.lower().replace(' ', '')
            s, w, h = I.bleed_svg(I.size_label, cw, sz); p = f'{TMP}/_p.svg'; write(p, s)
            one = f'{d}/size-labels/Lunare-size-label-{slug}-{cw}.pdf'
            sh('rsvg-convert', '-f', 'pdf', p, '-o', one); pdf_boxes(one, w, h, f'Lunare size label {sz}, {CW[cw][2].lower()}'); pages.append(one)
            s2, w, h = I.trim_svg(I.size_label, cw, sz)
            jpg(s2, f'{KIT}/assets/print/size-label-{slug}-{cw}.jpg', w=900); imgs.append(f'assets/print/size-label-{slug}-{cw}.jpg')
        allp = f'{d}/Lunare-size-labels-{cw}.pdf'; sh('pdfunite', *pages, allp)
        manifest.append(dict(name='size-labels', cw=cw, label='Size labels, UK 6 to UK 16', note='60 × 12 mm · six pages', pw=62, round=False, pdf=f'downloads/print-ready/Lunare-size-labels-{cw}.pdf', img=imgs))
    os.makedirs(f'{d}/size-labels-folded')
    for cw in CW:
        pages = []; imgs = []
        for sz in I.SIZES:
            slug = sz.lower().replace(' ', '')
            s, w, h = I.bleed_svg(I.size_label_folded, cw, sz); p = f'{TMP}/_p.svg'; write(p, s)
            one = f'{d}/size-labels-folded/Lunare-size-label-folded-{slug}-{cw}.pdf'
            sh('rsvg-convert', '-f', 'pdf', p, '-o', one); pdf_boxes(one, w, h, f'Lunare folded size label {sz}, {CW[cw][2].lower()}'); pages.append(one)
            s2, w, h = I.trim_svg(I.size_label_folded, cw, sz)
            jpg(s2, f'{KIT}/assets/print/size-label-folded-{slug}-{cw}.jpg', h=600); imgs.append(f'assets/print/size-label-folded-{slug}-{cw}.jpg')
        allp = f'{d}/Lunare-size-labels-folded-{cw}.pdf'; sh('pdfunite', *pages, allp)
        manifest.append(dict(name='size-labels-folded', cw=cw, label='Folded size labels, UK 6 to UK 16', note='20 × 60 mm face, 8 mm fold · six pages', pw=78, round=False, row=True,
                             pdf=f'downloads/print-ready/Lunare-size-labels-folded-{cw}.pdf', img=imgs))
    json.dump(manifest, open(f'{OUT}/print-manifest.json', 'w'), indent=1)

# ---------------------------------------------------------------- social
LABELS = ['New', 'Blouses', 'Care', 'Stores', 'Press']
def lines(x, y, ls, size, fill, weight=300, lh=1.08, track=-0.03):
    return ''.join(text(x, y + i * size * lh, t, size, fill, weight, track) for i, t in enumerate(ls))

def social():
    d = f'{KIT}/downloads/social'; a = f'{KIT}/assets/social'; clean(f'{d}/*'); clean(f'{a}/*')
    def both(name, s, w, h, ext='png'):
        png(s, f'{d}/{name}.png', w)
        sh('magick', f'{d}/{name}.png', '-resize', f'{w // 2}x', '-quality', '88', f'{a}/{name}.jpg')
    for cw, (paper, ink, _) in CW.items():
        both(f'profile-{cw}', svg(1080, 1080, mark(540, 548, 640, ink), paper), 1080, 1080)
        for lb in LABELS:
            both(f'highlight-{lb.lower()}-{cw}', svg(1080, 1920, text(540, 988, lb, 84, ink, 400, -0.02, 'middle'), paper), 1080, 1920)
        body = lines(84, 250, ['Silk satin,', 'cut to be', 'worn often.'], 118, ink) + mark_bottom(60, 1020, 1350, ink)
        both(f'post-text-{cw}', svg(1080, 1350, clip(0, 0, 1080, 1350, body), paper), 1080, 1350)
        body = lines(84, 520, ['Back in ivory', 'and black', 'on Friday.'], 126, ink) + mark_bottom(60, 1020, 1920, ink)
        both(f'story-text-{cw}', svg(1080, 1920, clip(0, 0, 1080, 1920, body), paper), 1080, 1920)
    for name, w, h, cw, nw in (('cover-facebook', 1640, 624, 'white', 900), ('cover-linkedin', 1584, 396, 'cream', 640), ('cover-x', 1500, 500, 'black', 760)):
        paper, ink, _ = CW[cw]
        body = mark_bottom(64, 64 + nw, h, ink) + stem('B', w - 210, h + 30, h * 1.02, ink, False, 1.1) + stem('D', w - 520, h + 20, h * 0.62, ink, True, 1.1)
        both(name, svg(w, h, clip(0, 0, w, h, body), paper), w, h)

def photo_card(src, dest_png, dest_jpg, w, h, x0=60, x1=None, gravity='center', mono=False, ink=NERO):
    """A photograph cropped to w x h with the name across the bottom edge."""
    x1 = x1 or w - 60
    ov = f'{TMP}/_ov.png'; png(svg(w, h, clip(0, 0, w, h, mark_bottom(x0, x1, h, ink))), ov, w)
    a = ['magick', src, '-resize', f'{w}x{h}^', '-gravity', gravity, '-extent', f'{w}x{h}']
    if mono: a += ['-colorspace', 'Gray', '-colorspace', 'sRGB']
    sh(*a, ov, '-gravity', 'center', '-composite', '-quality', '90', dest_png)
    if dest_jpg: sh('magick', dest_png, '-resize', f'{w // 2}x', '-quality', '88', dest_jpg)

def social_photos():
    d = f'{KIT}/downloads/social'; a = f'{KIT}/assets/social'; ph = f'{KIT}/assets/photo'
    photo_card(f'{ph}/magnolia.jpg', f'{d}/post-photo-colour.jpg', f'{a}/post-photo-colour.jpg', 1080, 1350, gravity='east')
    photo_card(f'{ph}/blouse.jpg', f'{d}/post-photo-mono.jpg', f'{a}/post-photo-mono.jpg', 1080, 1350, mono=True)
    photo_card(f'{ph}/wall-rail.jpg', f'{d}/story-photo.jpg', f'{a}/story-photo.jpg', 1080, 1920)

# ---------------------------------------------------------------- digital
def digital():
    d = f'{KIT}/downloads/digital'; clean(f'{d}/*'); os.makedirs(d, exist_ok=True)
    icon = svg(512, 512, letter_L(256, 256, 300, BIANCO), NERO)
    write(f'{d}/favicon.svg', icon)
    for n, sz in (('icon-16', 16), ('icon-32', 32), ('icon-192', 192), ('icon-512', 512), ('apple-touch-icon', 180)):
        sh('rsvg-convert', '-w', str(sz), f'{d}/favicon.svg', '-o', f'{d}/{n}.png')
    sh('magick', f'{d}/icon-16.png', f'{d}/icon-32.png', f'{d}/favicon.ico')
    shutil.copy(f'{KIT}/downloads/logos/lunare-wordmark-black.png', f'{d}/lunare-wordmark-black.png')
    png(svg(1200, 630, clip(0, 0, 1200, 630, mark_bottom(64, 1136, 630, NERO)), BIANCO), f'{d}/share-image-plain.png', 1200)
    photo_card(f'{KIT}/assets/photo/magnolia.jpg', f'{d}/share-image.jpg', None, 1200, 630, 60, 700, gravity='center')
    shutil.copy(f'{d}/share-image.jpg', f'{KIT}/og.jpg')
    write(f'{d}/email-signature.html', '''<!-- Lunare email signature. Replace the image address with the hosted wordmark PNG, then paste into the mail client's signature editor. -->
<table cellpadding="0" cellspacing="0" border="0" style="font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; color: #0D0D0C;">
  <tr><td style="font-size: 15px; line-height: 22px; padding-bottom: 2px;">Full name</td></tr>
  <tr><td style="font-size: 13px; line-height: 20px; color: #6F6D69; padding-bottom: 12px;">Role</td></tr>
  <tr><td style="padding-bottom: 10px;"><img src="lunare-wordmark-black.png" alt="Lunare" width="112" style="display: block; border: 0;"></td></tr>
  <tr><td style="font-size: 12px; line-height: 19px; color: #6F6D69;">Phone number<br>Web address</td></tr>
</table>
''')

# ---------------------------------------------------------------- fonts
FONT_LICENCE = """Aileron, by Sora Sagano (dot-colon.com), is released into the public domain under CC0 1.0:
https://creativecommons.org/publicdomain/zero/1.0/
It is the typeface used for all text in the Lunare print files and on the brand kit page.

Not included: Neue Haas Grotesk (licensed through Adobe Fonts) and Novantique Serif Display
(the face the name is drawn from). Both are licensed fonts and cannot be shared. For the name,
always use the logo files; typing it will not match.
"""
def fonts():
    """Aileron (CC0), Light, Regular and SemiBold, as desktop TTF and web WOFF2, plus lunare-fonts.zip."""
    from fontTools.ttLib import TTFont
    d = f'{KIT}/downloads/fonts'; shutil.rmtree(d, ignore_errors=True); os.makedirs(f'{d}/web')
    for wt, name in ((300, 'Light'), (400, 'Regular'), (600, 'SemiBold')):
        src = f'{HERE}/fonts/aileron-{wt}.woff2'
        f = TTFont(src); f.flavor = None; f.save(f'{d}/Aileron-{name}.ttf')
        shutil.copy(src, f'{d}/web/Aileron-{name}.woff2')
        print(f'  Aileron {name}: {len(f.getBestCmap())} characters')
    write(f'{d}/LICENCE.txt', FONT_LICENCE)
    z = f'{KIT}/downloads/lunare-fonts.zip'
    if os.path.exists(z): os.remove(z)
    subprocess.run(['zip', '-q', '-r', '-X', 'lunare-fonts.zip', 'fonts', '-x', '*.DS_Store'], cwd=f'{KIT}/downloads', check=True)

def zips():
    d = f'{KIT}/downloads'
    for name, folder in (('lunare-logos', 'logos'), ('lunare-social', 'social'), ('lunare-digital', 'digital'), ('lunare-print-ready', 'print-ready')):
        z = f'{d}/{name}.zip'
        if os.path.exists(z): os.remove(z)
        subprocess.run(['zip', '-q', '-r', '-X', f'{name}.zip', folder, '-x', '*.DS_Store'], cwd=d, check=True)

if __name__ == '__main__':
    steps = sys.argv[1:] or ['logos', 'pattern', 'print', 'social', 'social_photos', 'digital', 'fonts', 'zips']
    for s in steps:
        {'logos': logos, 'pattern': pattern, 'print': print_files, 'social': social, 'social_photos': social_photos, 'digital': digital, 'fonts': fonts, 'zips': zips}[s]()
        print('built', s)

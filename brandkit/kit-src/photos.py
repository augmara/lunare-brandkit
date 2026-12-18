import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
"""Install the generated photographs (out/photos/*.png) into the kit at the sizes the page expects, and set the name on the campaign image.
Usage: python3 -I photos.py"""
import subprocess
from kitlib import *
KIT = os.path.normpath(f'{HERE}/../web-brandkit'); PH = f'{OUT}/photos'
def sh(*a): subprocess.run(list(a), check=True)
MAP = [('bags-bw', 'assets/photo/bag.jpg', 1400, 1875), ('carried-bag', 'assets/photo/carried-bag.jpg', 1400, 1875), ('tags-white', 'assets/photo/tag.jpg', 1400, 1875),
       ('box-bw', 'assets/photo/boxes.jpg', 1400, 1875), ('rail', 'assets/photo/rail.jpg', 1400, 1875), ('tags-black', 'assets/use/tag-inverse.jpg', 900, 1200),
       ('woven-label', 'assets/use/woven-label.jpg', 900, 1200), ('stationery', 'assets/use/stationery.jpg', 900, 1200), ('bags-olive', 'assets/use/bags-olive.jpg', 900, 1200),
       ('tags-olive', 'assets/use/tags-olive.jpg', 900, 1200), ('box-olive', 'assets/use/box-olive.jpg', 900, 1200),
       ('bags-burgundy', 'assets/use/bags-burgundy.jpg', 900, 1200), ('tags-burgundy', 'assets/use/tags-burgundy.jpg', 900, 1200), ('box-burgundy', 'assets/use/box-burgundy.jpg', 900, 1200),
       ('thank-you', 'assets/photo/thank-you.jpg', 1400, 1875),
       ('size-folded-seam', 'assets/use/size-folded-seam.jpg', 1400, 1750), ('size-folded-hand', 'assets/use/size-folded-hand.jpg', 1400, 1750),
       ('size-neck', 'assets/use/size-neck.jpg', 1400, 1750), ('size-flatlay', 'assets/use/size-flatlay.jpg', 1400, 1750), ('hero', 'assets/photo/hero.jpg', 2400, 1340), ('hero', 'assets/photo/hero-1200.jpg', 1200, 670)]
missing = []
for name, dest, w, h in MAP:
    src = f'{PH}/{name}.png'
    if not os.path.exists(src): missing.append(name); continue
    sh('magick', src, '-alpha', 'off', '-resize', f'{w}x{h}^', '-gravity', 'center', '-extent', f'{w}x{h}', '-quality', '86', f'{KIT}/{dest}')
src = f'{PH}/poster-base.png'
if os.path.exists(src):
    w, h = 900, 1200
    ov = f'{OUT}/build/_ov.png'; os.makedirs(f'{OUT}/build', exist_ok=True)
    write(f'{OUT}/build/_ov.svg', svg(w, h, clip(0, 0, w, h, mark_bottom(44, w - 44, h, BIANCO))))
    sh('rsvg-convert', '-w', str(w), f'{OUT}/build/_ov.svg', '-o', ov)
    sh('magick', src, '-alpha', 'off', '-colorspace', 'Gray', '-colorspace', 'sRGB', '-resize', f'{w}x{h}^', '-gravity', 'center', '-extent', f'{w}x{h}',
       '(', '-size', f'{w}x{h}', 'gradient:none-#00000099', ')', '-composite', ov, '-composite', '-quality', '88', f'{KIT}/assets/use/poster.jpg')
else: missing.append('poster-base')
for old in ('bags.jpg', 'carried-bag.jpg', 'packaging.jpg', 'packaging-inverse.jpg', 'shopfront.jpg', 'tag.jpg'):
    p = f'{KIT}/assets/use/{old}'
    if os.path.exists(p): os.remove(p)
print('installed; missing:', missing)

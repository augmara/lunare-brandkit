import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
"""Rewrite the brand kit page for the final identity. Reads the Linea page (../web-brandkit-backup-linea/index.html), writes ../web-brandkit/index.html.
Usage: python3 -I page.py   (run build.py first: the print section is generated from out/print-manifest.json)"""
import re, html
from kitlib import *

SRC = os.path.normpath(f'{HERE}/../web-brandkit-backup-linea/index.html')
DST = os.path.normpath(f'{HERE}/../web-brandkit/index.html')
s = open(SRC).read()
done = []
def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < 1 or (count and n != count): raise SystemExit(f'expected {count} of: {old[:90]!r} (found {n})')
    s = s.replace(old, new); done.append(old[:40])
def resub(pat, new, count=None, flags=re.S):
    global s
    s, n = re.subn(pat, lambda m: new, s, flags=flags)
    if n < 1 or (count and n != count): raise SystemExit(f'expected {count} of pattern: {pat[:80]!r} (found {n})')

# ------------------------------------------------------------------ wordmark
WMSVG = f'<svg class="wm" viewBox="{WX0} {WY0} {WMW:.2f} {WMH:.2f}" aria-hidden="true" focusable="false"><path d="{WM_D}"/></svg>'
resub(r'<svg class="wm" viewBox="-2\.0 -4255\.0 15476\.0 4308\.0"[^>]*>.*?</svg>', WMSVG, 10)

# ------------------------------------------------------------------ head
rep('<html lang="en" data-mode="light" data-accent="champagne">', '<html lang="en" data-mode="light" data-pair="mono">')
rep('a magnolia-print silk blouse with the Lunare name set low', 'a magnolia-print silk blouse with the Lunare name across the foot')

# ------------------------------------------------------------------ colours
resub(r'\[data-accent="champagne"\].*?\n\[data-mode="dark"\] \{.*?\n\}\n', '''[data-pair="mono"] {
  --Lp: #FFFFFF; --Li: #0D0D0C; --Ls: #66635F; --Ll: rgba(13,13,12,.14); --Lt: #F4F2ED; --Lg: url(assets/magnolia-black.png); --La: #66635F; --Lk: #ECE9E3;
  --Dp: #0D0D0C; --Di: #FFFFFF; --Ds: #A9A7A2; --Dl: rgba(255,255,255,.2); --Dt: #1A1A19; --Dg: url(assets/magnolia-white.png); --Da: #A9A7A2; --Dk: #242423;
}
[data-pair="olive"] {
  --Lp: #F1EADF; --Li: #525B2A; --Ls: #5F6736; --Ll: rgba(82,91,42,.24); --Lt: #E8DFD0; --Lg: url(assets/magnolia-olive.png); --La: #525B2A; --Lk: #E5DCCB;
  --Dp: #525B2A; --Di: #F1EADF; --Ds: #D6D2B9; --Dl: rgba(241,234,223,.28); --Dt: #4A5326; --Dg: url(assets/magnolia-cream.png); --Da: #F1EADF; --Dk: #475024;
}
[data-pair="burgundy"] {
  --Lp: #F1EADF; --Li: #6B1F2E; --Ls: #7A3442; --Ll: rgba(107,31,46,.22); --Lt: #E8DFD0; --Lg: url(assets/magnolia-burgundy.png); --La: #6B1F2E; --Lk: #E5DCCB;
  --Dp: #6B1F2E; --Di: #F1EADF; --Ds: #DEC9C6; --Dl: rgba(241,234,223,.28); --Dt: #611B29; --Dg: url(assets/magnolia-cream.png); --Da: #F1EADF; --Dk: #5E1A27;
}
[data-mode="light"] {
  --p1: var(--Lp); --i1: var(--Li); --s1: var(--Ls); --l1: var(--Ll); --t1: var(--Lt); --g1: var(--Lg); --a1: var(--La); --k1: var(--Lk);
  --p2: var(--Dp); --i2: var(--Di); --s2: var(--Ds); --l2: var(--Dl); --t2: var(--Dt); --g2: var(--Dg); --a2: var(--Da); --k2: var(--Dk);
}
[data-mode="dark"] {
  --p1: var(--Dp); --i1: var(--Di); --s1: var(--Ds); --l1: var(--Dl); --t1: var(--Dt); --g1: var(--Dg); --a1: var(--Da); --k1: var(--Dk);
  --p2: var(--Lp); --i2: var(--Li); --s2: var(--Ls); --l2: var(--Ll); --t2: var(--Lt); --g2: var(--Lg); --a2: var(--La); --k2: var(--Lk);
}
''', 1)
rep('::selection { background: var(--accent); color: #fff; }', '::selection { background: var(--ink); color: var(--paper); }')
rep('overflow: hidden; background: #fff; color: #0D0D0C; box-shadow: inset 0 0 0 1px var(--line); transition: background-color .5s var(--ease), color .5s var(--ease); }',
    'overflow: hidden; background: var(--Lp); color: var(--Li); box-shadow: inset 0 0 0 1px var(--line); transition: background-color .5s var(--ease), color .5s var(--ease); }')
rep('.stage[data-ground="black"] { background: #0D0D0C; color: #fff; }', '.stage[data-ground="black"] { background: var(--Dp); color: var(--Di); }\n.stage[data-ground="photo"] { color: #0D0D0C; }')
rep('.stage[data-place="low"] .stage__mark { width: min(20%, 250px); transform: translateY(calc(var(--drop) * 1px)); }',
    '.stage[data-place="cut"] .stage__mark { width: 86%; transform: translateY(calc(var(--drop) * 1px)); }')
rep('.stage[data-ground="photo"] .stage__mark { left: 13%; }', '.stage[data-ground="photo"][data-place="centre"] .stage__mark { left: 13%; }')
rep('.stage { aspect-ratio: 4 / 3; } .stage__mark { width: 62%; } .stage[data-place="low"] .stage__mark { width: 34%; }',
    '.stage { aspect-ratio: 4 / 3; } .stage__mark { width: 62%; } .stage[data-place="cut"] .stage__mark { width: 88%; }')
rep('.swatches { display: grid; grid-template-columns: 2fr 2fr 1fr 1fr; }', '.swatches { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); }')
rep('.accent-set { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--gap); }',
    '.accent-set { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--gap); }\n.accent-opt i { box-shadow: inset 0 0 0 1px var(--line); }\n'
    '.sheet__bar { grid-column: 1 / -1; display: flex; flex-wrap: wrap; gap: 12px 20px; align-items: center; }\n'
    + ', '.join(f'.sheet[data-cw="{c}"] .proof:not([data-cw="{c}"])' for c in CW) + ' { display: none; }\n'
    '.duo { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: var(--gap); margin-top: clamp(70px, 12vh, 150px); align-items: start; } .duo .shot { aspect-ratio: 3 / 4; }\n'
    '.tycard { aspect-ratio: 3 / 4; display: grid; align-content: center; gap: 6%; padding: 10%; background: var(--mat); } .tycard img { display: block; width: 100%; height: auto; box-shadow: 0 0 0 1px rgba(128,128,128,.28), 0 22px 44px -20px rgba(0,0,0,.6); }\n'
    '@media (max-width: 700px) { .duo { grid-template-columns: 1fr; } }\n'
    '.pack__label { margin-top: clamp(56px, 9vh, 110px); }\n@media (max-width: 620px) { .stage__bar .seg, .sheet__bar .seg { flex-wrap: wrap; border-radius: 24px; } .dock { gap: 5px; } .dock .seg button { padding: 0 9px; letter-spacing: .08em; } }\n@media (max-width: 900px) { .swatches { grid-template-columns: repeat(2, minmax(0, 1fr)); } }')

# ------------------------------------------------------------------ hero: a wide photograph, the name across its foot and cut by it
rep('.hero__media img { width: 100%; height: 100%; object-fit: cover; object-position: 80% 26%; }', '.hero__media img { width: 100%; height: 100%; object-fit: cover; object-position: 100% 40%; }')
rep('.hero__copy { position: absolute; left: var(--m); right: var(--m); bottom: clamp(84px, 13vh, 150px); color: #fff; mix-blend-mode: difference; will-change: transform; }',
    '.hero__copy { position: absolute; left: var(--m); right: var(--m); bottom: 0; color: #0D0D0C; will-change: transform; }')
rep('.hero__word { width: min(58vw, 900px); overflow: hidden; padding-bottom: 1%; }', '.hero__word { width: 45%; overflow: hidden; margin-bottom: -0.73%; }')
rep('  .hero__word { width: 78vw; } .hero__cue { display: none; }', '  .hero__word { width: 100%; margin-bottom: 0; } .hero__copy { color: #fff; mix-blend-mode: difference; } .hero__cue { display: none; }')
rep('.hero__cue { position: absolute; right: var(--m); bottom: clamp(84px, 13vh, 150px);', '.hero__cue { position: absolute; right: var(--m); top: clamp(110px, 18vh, 190px);')
rep('alt="A magnolia-print ivory silk blouse worn with black trousers against a white wall" width="2400" height="1340"', 'alt="A woman in an ivory satin blouse and black trousers beside a limestone wall, carrying the white Lunare shopping bag" width="2400" height="1340"')

# ------------------------------------------------------------------ dock
resub(r'<div class="dock">.*?</div>\n</div>\n<div class="toast"', '''<div class="dock">
  <div class="seg" role="group" aria-label="Colour pair">
    <button type="button" data-pair-set="mono" aria-pressed="true">Black</button>
    <button type="button" data-pair-set="olive" aria-pressed="false">Olive</button>
    <button type="button" data-pair-set="burgundy" aria-pressed="false">Burgundy</button>
  </div>
  <div class="seg" role="group" aria-label="Ground">
    <button type="button" data-mode-set="light" aria-pressed="true">Light</button>
    <button type="button" data-mode-set="dark" aria-pressed="false">Dark</button>
  </div>
</div>
<div class="toast"''', 1)
rep('gap: 14px; padding: 6px 14px 6px 6px; border-radius: 999px;', 'gap: 8px; padding: 6px; border-radius: 999px;')

# ------------------------------------------------------------------ manifesto
rep('Lunare makes blouses.<br>The identity stays quiet,<br>so the cloth is what you see.', 'Lunare makes blouses.<br>One name, set large.<br>One line, drawn fine.')
rep('One name, one drawn line, black and white. Everything here can be seen on white or on black, and with each accent, using the control at the foot of the screen.',
    'One name, one drawn line, and three pairs of colour: black with white, olive with cream, burgundy with cream. Every part of this page can be seen in each pair, light or dark, using the control at the foot of the screen.')
rep('<b>The cloth leads</b><span>Silk, satin and print are the luxury. Graphics stay small and plain so nothing competes with the garment.</span>',
    '<b>The cloth leads</b><span>Silk, satin and print are the luxury. Photographs show the garment and nothing else.</span>')
rep('<b>Quiet, not empty</b><span>Few elements, each finished well: the name, the magnolia line, generous white.</span>',
    '<b>Few elements</b><span>The name, the magnolia line and three pairs of colour, each finished well. Nothing else is added.</span>')

# ------------------------------------------------------------------ logo
rep('Always the supplied artwork, never retyped. The bowl of the a is cut free of its stem and stands as a crescent. There is no symbol and no monogram. Try it on each ground.',
    'Always the supplied artwork, never retyped: a capital L, then lowercase, in a bold serif with hairline joins. There is no symbol and no monogram. Try it on each ground, complete and cut by the edge.')
rep('<button type="button" data-ground-set="white" aria-pressed="true">White</button><button type="button" data-ground-set="black" aria-pressed="false">Black</button>',
    '<button type="button" data-ground-set="white" aria-pressed="true">Light</button><button type="button" data-ground-set="black" aria-pressed="false">Dark</button>')
rep('<button type="button" data-place-set="centre" aria-pressed="true">Centred</button><button type="button" data-place-set="low" aria-pressed="false">Set low</button>',
    '<button type="button" data-place-set="centre" aria-pressed="true">Complete</button><button type="button" data-place-set="cut" aria-pressed="false">Cut by the edge</button>')
resub(r'<ul class="rules">\s*<li data-reveal><b>Set it low</b>.*?</ul>', '''<ul class="rules">
      <li data-reveal><b>Set it large</b><span>On bags, boxes, cards and tags the name runs almost from edge to edge.</span></li>
      <li data-reveal style="--d:1"><b>Let one edge cut it</b><span>Along the foot of a bag, box or card, or reading upward along the right side of a tag. The edge takes the feet of the letters: about a fifteenth of the height of the L, never more than a tenth.</span></li>
      <li data-reveal style="--d:2"><b>Keep every letter</b><span>Never cut at the start or the end, and never over a fold. All six letters stay readable.</span></li>
      <li data-reveal style="--d:3"><b>Complete when small</b><span>On labels, the website and signatures the name is shown whole. Clear space is half the height of the L. Recommended minimum width: 25 mm in print, 120 px on screen.</span></li>
    </ul>''', 1)
rep('Do not stretch it, crop it, place it over the pattern, or add a symbol.', 'Do not stretch it, cut letters off the end, place it over the pattern, or add a symbol.')
resub(r'<a class="link" href="downloads/logos/lunare-wordmark-black\.svg" download>SVG, black</a>.*?<a class="link" href="downloads/logos/lunare-wordmark-black\.pdf" download>PDF</a>',
      '<a class="link" href="downloads/logos/lunare-wordmark-black.svg" download>SVG, black</a>\n      <a class="link" href="downloads/logos/lunare-wordmark-white.svg" download>SVG, white</a>\n'
      '      <a class="link" href="downloads/logos/lunare-wordmark-olive.svg" download>SVG, olive</a>\n      <a class="link" href="downloads/logos/lunare-wordmark-burgundy.svg" download>SVG, burgundy</a>\n      <a class="link" href="downloads/logos/lunare-wordmark-cream.svg" download>SVG, cream</a>\n'
      '      <a class="link" href="downloads/logos/lunare-wordmark-black.png" download>PNG, black</a>\n      <a class="link" href="downloads/logos/lunare-wordmark-black.pdf" download>PDF</a>', 1)

# ------------------------------------------------------------------ colour
rep('Black, white,<br>and one accent.', 'Three pairs,<br>never mixed.')
rep('White leads and black is the inverse. Colour otherwise comes from the photographs. Select a swatch to copy its value.',
    'Black with white is the main pair. Olive with cream and burgundy with cream are the alternates, for seasons, collections and campaigns. A piece uses one pair only, and either colour of the pair can be the ground. Select a swatch to copy its value.')
resub(r'<div class="swatches" data-reveal>.*?</div>\n    <div class="accents">.*?</div>\n    </div>\n  </section>', '''<div class="swatches" data-reveal>
      <button class="swatch" type="button" data-copy="#FFFFFF" style="--c:#FFFFFF;--on:#0D0D0C"><em>Copy</em><b>Bianco</b><span>#FFFFFF</span></button>
      <button class="swatch" type="button" data-copy="#0D0D0C" style="--c:#0D0D0C;--on:#FFFFFF"><em>Copy</em><b>Nero</b><span>#0D0D0C · single black in print</span></button>
      <button class="swatch" type="button" data-copy="#F1EADF" style="--c:#F1EADF;--on:#525B2A"><em>Copy</em><b>Crema</b><span>#F1EADF</span></button>
      <button class="swatch" type="button" data-copy="#525B2A" style="--c:#525B2A;--on:#F1EADF"><em>Copy</em><b>Oliva</b><span>#525B2A</span></button>
      <button class="swatch" type="button" data-copy="#6B1F2E" style="--c:#6B1F2E;--on:#F1EADF"><em>Copy</em><b>Bordeaux</b><span>#6B1F2E</span></button>
    </div>
    <div class="accents">
      <div data-reveal><p class="eyebrow">See it in use</p><p class="lede" style="margin-top:16px">Choosing a pair recolours this whole page, so each can be judged on real pieces. Light and Dark, at the foot of the screen, swap ground and ink.</p></div>
      <div class="accent-set" role="group" aria-label="Colour pair" data-reveal>
        <button class="accent-opt" type="button" data-pair-set="mono" aria-pressed="true" style="--sw:linear-gradient(90deg,#FFFFFF 50%,#0D0D0C 50%)"><i></i><b>Black and white</b><span>The main pair: everyday packaging, labels and the website.</span></button>
        <button class="accent-opt" type="button" data-pair-set="olive" aria-pressed="false" style="--sw:linear-gradient(90deg,#F1EADF 50%,#525B2A 50%)"><i></i><b>Olive and cream</b><span>Soft and botanical, close to the magnolia.</span></button>
        <button class="accent-opt" type="button" data-pair-set="burgundy" aria-pressed="false" style="--sw:linear-gradient(90deg,#F1EADF 50%,#6B1F2E 50%)"><i></i><b>Burgundy and cream</b><span>Deep and tailored, for evening and gifting.</span></button>
      </div>
    </div>
  </section>''', 1)

# ------------------------------------------------------------------ type
rep('The name is the only serif. Everything else is set in one clean grotesk, light and large for statements, regular and small for detail.',
    'The name is the only serif. Everything else is set in one clean grotesk, light and large for statements, regular and small for detail.')
rep('Drawn from Oleragie, then redrawn: heavier hairlines, wider spacing and a crescent in the a. Use the files; the font alone will not match.',
    'Set in Novantique Serif Display Bold, tightened, then converted to outlines. Use the files; typing the name will not match.')

# ------------------------------------------------------------------ pattern
rep('One line,<br>kept inside.', 'One line,<br>drawn large.')
rep('A magnolia drawn in a single fine line. It is found on opening: tissue, bag linings, tag backs, envelope and collar linings.',
    'A magnolia drawn in a single fine line. It runs across the face of a bag, the second swing tag, tissue and linings: above or beside the name, never behind it.')
rep('<b>Inside, not outside</b><span>The outside of a bag or box is plain. The pattern is found on opening.</span>',
    '<b>Large and loose</b><span>A few stems, drawn big, with air between them. It is never shrunk into a small repeat.</span>')
rep('<b>One colour</b><span>Line and ground are black and white only. The accent is never used here.</span>',
    '<b>One pair</b><span>Line and ground come from one pair: black and white, olive and cream, or burgundy and cream.</span>')

rep('href="downloads/print-ready/Lunare-11-pattern-tile.pdf" download>Pattern, vector PDF</a>', 'href="downloads/print-ready/Lunare-pattern-tile-white.pdf" download>Pattern, vector PDF</a>')

# ------------------------------------------------------------------ photography
rep('Natural, warm colour: ivory, champagne, stone, black. Plain walls, light from one side, and only the garment in the frame.',
    'Natural, warm colour: ivory, olive, burgundy, black. Plain walls, light from one side, and only the garment in the frame.')
rep('alt="Blouses on white hangers with brass hooks, the first hanger marked Lunare"', 'alt="Blouses on white hangers with brass hooks on a wall rail"')
rep('alt="Black-and-white campaign image with the Lunare name set low" loading="lazy"></div><figcaption class="cap">Campaign: black and white, name set low</figcaption>',
    'alt="Black-and-white campaign image with the Lunare name across the foot" loading="lazy"></div><figcaption class="cap">Campaign: black and white, the name across the foot</figcaption>')

# ------------------------------------------------------------------ packaging
rep('Plain outside.<br>Magnolia within.', 'The name, large.<br>The line, fine.')
rep('Thick matte board, crisp edges, black cotton ribbon. The name is small and low; the drawing appears when the box or bag is opened.',
    'Thick matte board, crisp edges, grosgrain ribbon. The name runs along one edge and is cut by it; the magnolia takes the space above.')
rep('alt="White boutique shopping bag with black ribbon handles and a magnolia-lined interior" loading="lazy"></div><figcaption class="cap">Shopping bag, about 320 × 250 × 110 mm, lined with the magnolia</figcaption>',
    'alt="White and black shopping bags with ribbon handles, the magnolia drawn across the face and the Lunare name along the foot" loading="lazy"></div><figcaption class="cap">Shopping bags, about 250 × 330 × 110 mm: the name along the foot, the magnolia above</figcaption>')
rep('alt="Swing tags on a champagne blouse, the name set low on the front tag" loading="lazy"></div><figcaption class="cap">Swing tags: name low on the front, magnolia on the reverse</figcaption>',
    'alt="White swing tags on a ribbon, the Lunare name reading upward along the edge of the front tag" loading="lazy"></div><figcaption class="cap">Swing tags: the name reads upward along the edge, the magnolia on the tag behind</figcaption>')
rep('alt="White and black rigid boxes, one open with a blouse wrapped in magnolia tissue" loading="lazy"></div><figcaption class="cap">Rigid boxes in white and black; tissue carries the drawing</figcaption>',
    'alt="A rigid box, open, with a blouse wrapped in magnolia tissue and the Lunare name along the lower edge of the lid" loading="lazy"></div><figcaption class="cap">Rigid box: the name along the lower edge of the lid; tissue carries the drawing</figcaption>')
rep('alt="Black swing tags with the name in white" loading="lazy"></div><figcaption class="cap">Inverse swing tags</figcaption>',
    'alt="Black swing tags with the name in white, reading upward" loading="lazy"></div><figcaption class="cap">Swing tags in black</figcaption>')
rep('alt="Business cards, a magnolia thank-you card and a lined envelope" loading="lazy"></div><figcaption class="cap">Cards and lined envelope</figcaption>',
    'alt="Business cards with the name across the foot and a magnolia thank-you card" loading="lazy"></div><figcaption class="cap">Cards: the name across the foot</figcaption>')
rep('''    <p class="cap" style="margin-top:28px">Images are illustrative mock-ups, not photographs of finished goods.</p>''',
    '''    <div class="duo">
      <figure><div class="shot" data-reveal><img data-drift src="assets/photo/thank-you.jpg" alt="Thank-you cards on stone: the words thank you set very large and running off the card, the Lunare name small" loading="lazy"></div><figcaption class="cap">Thank-you card: the words run off the edges, the name stays small and whole</figcaption></figure>
      <figure><div class="tycard" data-reveal style="--d:1"><img src="assets/print/thank-you-card-white.jpg" data-cw-src="assets/print/thank-you-card-CWKEY.jpg?v=4" alt="Thank-you card, front, artwork" loading="lazy"><img src="assets/print/thank-you-back-white.jpg" data-cw-src="assets/print/thank-you-back-CWKEY.jpg?v=4" alt="Thank-you card, back, artwork" loading="lazy"></div><figcaption class="cap">Front and back, 148 × 105 mm, set in the italic of the name's typeface. It follows the colour chosen at the foot of the screen. The QR code and web address are placeholders.</figcaption></figure>
    </div>
    <p class="eyebrow pack__label" data-reveal>In olive and cream</p>
    <div class="trio" style="margin-top:22px">
      <figure><div class="shot" data-reveal><img src="assets/use/bags-olive.jpg" alt="Cream and olive shopping bags with the magnolia line and the Lunare name along the foot" loading="lazy"></div><figcaption class="cap">Shopping bags in cream and olive</figcaption></figure>
      <figure><div class="shot" data-reveal style="--d:1"><img src="assets/use/tags-olive.jpg" alt="Olive swing tags with the name in cream, reading upward" loading="lazy"></div><figcaption class="cap">Swing tags in olive</figcaption></figure>
      <figure><div class="shot" data-reveal style="--d:2"><img src="assets/use/box-olive.jpg" alt="An olive rigid box with cream lettering and magnolia tissue" loading="lazy"></div><figcaption class="cap">Rigid box in olive</figcaption></figure>
    </div>
    <p class="eyebrow pack__label" data-reveal>In burgundy and cream</p>
    <div class="trio" style="margin-top:22px">
      <figure><div class="shot" data-reveal><img src="assets/use/bags-burgundy.jpg" alt="Cream and burgundy shopping bags with the magnolia line and the Lunare name along the foot" loading="lazy"></div><figcaption class="cap">Shopping bags in cream and burgundy</figcaption></figure>
      <figure><div class="shot" data-reveal style="--d:1"><img src="assets/use/tags-burgundy.jpg" alt="Burgundy swing tags with the name in cream, reading upward" loading="lazy"></div><figcaption class="cap">Swing tags in burgundy</figcaption></figure>
      <figure><div class="shot" data-reveal style="--d:2"><img src="assets/use/box-burgundy.jpg" alt="A burgundy rigid box with cream lettering and magnolia tissue" loading="lazy"></div><figcaption class="cap">Rigid box in burgundy</figcaption></figure>
    </div>
    <p class="eyebrow pack__label" data-reveal>Size labels</p>
    <div class="pack" style="margin-top:22px">
      <figure><div class="shot" data-reveal><img data-drift src="assets/use/size-folded-seam.jpg" alt="Folded size label sewn into the side seam of an ivory silk blouse: the name reading downward, UK 10, EUR 38, M" loading="lazy"></div><figcaption class="cap">Folded size label, sewn into the side seam</figcaption></figure>
      <figure><div class="shot" data-reveal><img data-drift src="assets/use/size-folded-hand.jpg" alt="The folded size label held between two fingers" loading="lazy"></div><figcaption class="cap">The name reads downward; UK, EU and letter size beneath</figcaption></figure>
      <figure><div class="shot" data-reveal><img data-drift src="assets/use/size-neck.jpg" alt="Flat size label in the back neck of a black silk blouse: the name, a rule, and UK 10, EUR 38, M stacked" loading="lazy"></div><figcaption class="cap">Flat size label in the back neck</figcaption></figure>
      <figure><div class="shot" data-reveal><img data-drift src="assets/use/size-flatlay.jpg" alt="The flat and folded size labels side by side on linen with gold scissors and a spool of thread" loading="lazy"></div><figcaption class="cap">Flat and folded size labels together</figcaption></figure>
    </div>
    <p class="cap" style="margin-top:28px">Images are illustrative mock-ups, not photographs of finished goods. The lettering in them is approximate; the print files carry the exact artwork.</p>''')

# ------------------------------------------------------------------ social, digital
rep('<li><b>Profile image</b><span>1080 × 1080 · white, black</span></li>', '<li><b>Profile image</b><span>1080 × 1080 · six colours</span></li>')
rep('<li><b>Highlight covers</b><span>1080 × 1920 · five, in white and black</span></li>', '<li><b>Highlight covers</b><span>1080 × 1920 · five, in six colours</span></li>')
rep('<li><b>Post templates</b><span>1080 × 1350 · photograph, plain card</span></li>', '<li><b>Post templates</b><span>1080 × 1350 · photograph, plain card in six colours</span></li>')
rep('alt="Share image: the magnolia blouse with the Lunare name set low on the left"', 'alt="Share image: the magnolia blouse with the Lunare name across the foot"')

# ------------------------------------------------------------------ print
man = json.load(open(f'{OUT}/print-manifest.json'))
GROUPS = [('Swing tags', ['tag-front', 'tag-back', 'tag-pattern']), ('Bag and box', ['bag-front', 'box-lid']), ('Tissue and pattern', ['tissue', 'pattern-tile']),
          ('Stationery', ['card-front', 'card-back', 'thank-you-card', 'thank-you-back']), ('Seal and labels', ['sticker', 'woven-label', 'care-label', 'size-labels', 'size-labels-folded'])]
out = ['<div class="sheet" data-cw="white"><div class="sheet__bar"><div class="seg" role="group" aria-label="Print colour">'
       + ''.join(f'<button type="button" data-print-set="{cw}" aria-pressed="{"true" if cw == "white" else "false"}">{CW[cw][2]}</button>' for cw in CW) + '</div></div>']
for title, names in GROUPS:
    out.append(f'<p class="sheet__group eyebrow">{title}</p>')
    for k, nm in enumerate(names):
        for m in [m for m in man if m['name'] == nm]:
            lab = CW[m['cw']][2]; alt = html.escape(f"{m['label']}, {lab.lower()} version, artwork")
            if len(m['img']) == 1:
                pic = f'<img src="{m["img"][0]}" alt="{alt}" loading="lazy" style="--w:{m["pw"]}%">'
            elif m.get('row'):    # tall labels: side by side instead of stacked
                pic = (f'<span class="proof__stack" style="--w:{m["pw"]}%;display:flex;gap:3%;align-items:flex-start">'
                       + ''.join(f'<img src="{i}" alt="{alt if j == 0 else ""}" loading="lazy" style="flex:1;min-width:0;margin:0">' for j, i in enumerate(m['img'])) + '</span>')
            else:
                pic = f'<span class="proof__stack" style="--w:{m["pw"]}%">' + ''.join(f'<img src="{i}" alt="{alt if j == 0 else ""}" loading="lazy">' for j, i in enumerate(m['img'])) + '</span>'
            out.append(f'<a class="proof{" proof--round" if m["round"] else ""}" data-cw="{m["cw"]}" href="{m["pdf"]}" download data-reveal style="--d:{k}"><span class="proof__mat">{pic}</span>'
                       f'<span class="proof__meta"><b>{html.escape(m["label"])}</b><i>PDF</i><span>{m["note"]} · {lab}</span></span></a>')
out.append('</div>')
resub(r'<div class="sheet">.*?</div>\n    <div class="files"><a class="btn btn--solid" href="downloads/lunare-print-ready\.zip"', ''.join(out) + '\n    <div class="files"><a class="btn btn--solid" href="downloads/lunare-print-ready.zip"', 1)
rep("Every piece as it will be printed. Select one to download its PDF: vector PDF/X-4, single black, 3 mm bleed, guides on a non-printing layer. Sizes are working sizes; match them to the printer's dielines.",
    "Every piece as it will be printed, in each of the six colours. Select one to download its PDF: vector artwork with 3 mm bleed and the trim box set. Colours are screen values for the printer to convert, with black printed as a single black. Sizes are working sizes; match them to the printer's dielines.")
rep('<span>Linea identity, version 1</span>', '<span>Lunare identity, version 2</span>')

# ------------------------------------------------------------------ type: font downloads
rep('    <div class="tester" data-reveal>',
    '''    <div class="type__fonts" data-reveal style="margin-top:clamp(36px,6vh,64px);max-width:62ch">
      <p class="eyebrow">Fonts</p>
      <p class="small" style="margin-top:10px">Aileron, in Light, Regular and SemiBold, is the typeface every print file and this page are set in. It is free to use (CC0) and is here to download as desktop TTF and web WOFF2. Neue Haas Grotesk is licensed through Adobe Fonts and Novantique, the face behind the name, is licensed too; neither can be shared here. For the name, always use the logo files.</p>
      <div class="files" style="margin-top:18px"><a class="btn btn--solid" href="downloads/lunare-fonts.zip" download>Download the fonts</a><a class="link" href="downloads/fonts/Aileron-Light.ttf" download>Aileron Light, TTF</a><a class="link" href="downloads/fonts/Aileron-Regular.ttf" download>Aileron Regular, TTF</a><a class="link" href="downloads/fonts/Aileron-SemiBold.ttf" download>Aileron SemiBold, TTF</a><a class="link" href="https://fonts.adobe.com/fonts/neue-haas-grotesk" target="_blank" rel="noopener">Neue Haas Grotesk on Adobe Fonts</a></div>
    </div>
    <div class="tester" data-reveal>''')

# ------------------------------------------------------------------ script
rep("function setMode(v) { root.dataset.mode = v; press('data-mode-set', v); store('lunare-mode', v); }\n  function setAccent(v) { root.dataset.accent = v; press('data-accent-set', v); store('lunare-accent', v); }",
    "var PRINT = { mono: ['white', 'black'], olive: ['cream', 'olive'], burgundy: ['wine', 'burgundy'] }, sheet = $('.sheet');\n"
    "  function setPrint(v) { if (sheet) { sheet.dataset.cw = v; press('data-print-set', v); } }\n"
    "  function sync() { var p = PRINT[root.dataset.pair] || PRINT.mono, v = p[root.dataset.mode === 'dark' ? 1 : 0]; setPrint(v); $$('[data-cw-src]').forEach(function (el) { el.src = el.dataset.cwSrc.replace('CWKEY', v); }); }\n"
    "  function setMode(v) { root.dataset.mode = v; press('data-mode-set', v); store('lunare-mode', v); sync(); }\n"
    "  function setPair(v) { root.dataset.pair = v; press('data-pair-set', v); store('lunare-pair', v); sync(); }")
rep("var q = new URLSearchParams(location.search), m0 = q.get('mode') || read('lunare-mode'), a0 = q.get('accent') || read('lunare-accent');\n  if (m0 === 'light' || m0 === 'dark') setMode(m0);\n  if (a0 === 'champagne' || a0 === 'bordeaux' || a0 === 'sage') setAccent(a0);",
    "var q = new URLSearchParams(location.search), m0 = q.get('mode') || read('lunare-mode'), a0 = q.get('pair') || read('lunare-pair');\n  if (m0 === 'light' || m0 === 'dark') setMode(m0);\n  if (PRINT[a0]) setPair(a0);")
rep("if ((b = t.closest('[data-accent-set]'))) return setAccent(b.dataset.accentSet);", "if ((b = t.closest('[data-pair-set]'))) return setPair(b.dataset.pairSet);\n    if ((b = t.closest('[data-print-set]'))) return setPrint(b.dataset.printSet);")
rep("if ((b = t.closest('[data-place-set]'))) { stage.dataset.place = b.dataset.placeSet; return press('data-place-set', b.dataset.placeSet); }",
    "if ((b = t.closest('[data-place-set]'))) { stage.dataset.place = b.dataset.placeSet; drop(); return press('data-place-set', b.dataset.placeSet); }")
rep("function drop() { stage.style.setProperty('--drop', Math.round(stage.clientHeight * 0.34)); }",
    "function drop() { var w = stage.clientWidth * (innerWidth <= 900 ? 0.88 : 0.86), h = w * %.5f; stage.style.setProperty('--drop', Math.round(stage.clientHeight / 2 - h / 2 + h * 0.065)); }" % (WMH / WMW))

# the old kit used the same file names and the site caches images for a week: version every image address
V = '9'
s = re.sub(r'((?:assets|downloads/digital)/[A-Za-z0-9_\-/]+\.(?:jpg|png|ico|svg))(?!\?)', lambda m: m.group(1) + '?v=' + V, s)
s = s.replace('https://lunare-brand-kit.pages.dev/og.jpg', 'https://lunare-brand-kit.pages.dev/og.jpg?v=' + V)
open(DST, 'w').write(s)
print('page written', len(s), 'bytes;', len(done), 'replacements')

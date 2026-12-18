import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
"""Folded loop size labels (20 x 60 mm face, UK 6 to UK 16) in every colourway.
Usage: python3 -I folded_size.py      Writes to ../size-label-folded (PDFs with 3 mm bleed, JPG previews, one sheet PNG)."""
import subprocess, shutil
from kitlib import *
import items as I
from build import pdf_boxes, jpg, sh

DEST = os.path.normpath(f'{HERE}/../size-label-folded')
TMP = f'{OUT}/build'; os.makedirs(TMP, exist_ok=True)

def main():
    shutil.rmtree(DEST, ignore_errors=True); os.makedirs(f'{DEST}/pdf'); os.makedirs(f'{DEST}/preview')
    for cw in CW:
        pages = []
        for sz in I.SIZES:
            slug = sz.lower().replace(' ', '')
            s, w, h = I.bleed_svg(I.size_label_folded, cw, sz); p = f'{TMP}/_f.svg'; write(p, s)
            one = f'{TMP}/Lunare-size-label-folded-{slug}-{cw}.pdf'
            sh('rsvg-convert', '-f', 'pdf', p, '-o', one)
            pdf_boxes(one, w, h, f'Lunare folded size label {sz}, {CW[cw][2].lower()}'); pages.append(one)
            s2, w, h = I.trim_svg(I.size_label_folded, cw, sz)
            jpg(s2, f'{DEST}/preview/size-label-folded-{slug}-{cw}.jpg', h=900)
        sh('pdfunite', *pages, f'{DEST}/pdf/Lunare-size-labels-folded-{cw}.pdf')
    # overview sheet: one row per colourway, UK 6..16 across
    cell_w, cell_h, gap = 20, 60, 6
    rows = ''
    for r, cw in enumerate(CW):
        for c, sz in enumerate(I.SIZES):
            w, h, body = I.size_label_folded(cw, sz)
            x, y = gap + c * (cell_w + gap), gap + r * (cell_h + gap)
            rows += f'<g transform="translate({x},{y})"><rect width="{w}" height="{h}" fill="{CW[cw][0]}" stroke="#D8D4CC" stroke-width="0.15"/>{clip(0, 0, w, h, body)}</g>'
    W = gap + len(I.SIZES) * (cell_w + gap); H = gap + len(CW) * (cell_h + gap)
    p = f'{TMP}/_sheet.svg'; write(p, svg(W, H, rows, '#ECE9E3'))
    sh('rsvg-convert', '-w', '2400', p, '-o', f'{DEST}/Lunare-size-labels-folded-sheet.png')

if __name__ == '__main__':
    main()

"""Bag face for the confirmed look: magnolia across the face, LUNARE across the bottom, base of the letters cut by the bottom edge."""
import sys, os
sys.argv = [sys.argv[0], os.path.dirname(os.path.abspath(__file__))]
sys.path.insert(0, sys.argv[1]); import art6 as A
HERE = sys.argv[1]
FW, FH = 1200, 1560
WMW = 1090; CAP = WMW * (A.WY1 - A.WY0) / (A.WX1 - A.WX0); CUT = 0.11
for n, bg, fg in (('u_bagface_pos', A.WHT, A.INK), ('u_bagface_inv', A.INK, A.WHT)):
    body = A.clip(0, 0, FW, FH - CAP * 1.25, A.tile(-90, -40, 1380, fg, 0.9))
    body += A.clip(0, 0, FW, FH, A.mark(FW / 2, FH + CAP * CUT - CAP / 2, WMW, fg))
    open(f'{HERE}/{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {FW} {FH}" width="{FW}" height="{FH}"><rect width="{FW}" height="{FH}" fill="{bg}"/>{body}</svg>')
print(round(CAP))

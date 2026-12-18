"""One-off edit of page.py: the thank-you card artwork follows the page's colour selection."""
p = '/Users/don/Work/Lunare/brandkit/kit-src/page.py'
s = open(p).read()

def rp(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:70])
    s = s.replace(old, new)

rp('<img src="assets/print/thank-you-card-white.jpg" alt="Thank-you card, front, artwork" loading="lazy"><img src="assets/print/thank-you-back-white.jpg" alt="Thank-you card, back, artwork" loading="lazy">',
   '<img src="assets/print/thank-you-card-white.jpg" data-cw-src="assets/print/thank-you-card-CWKEY.jpg?v=4" alt="Thank-you card, front, artwork" loading="lazy"><img src="assets/print/thank-you-back-white.jpg" data-cw-src="assets/print/thank-you-back-CWKEY.jpg?v=4" alt="Thank-you card, back, artwork" loading="lazy">')
rp("function sync() { var p = PRINT[root.dataset.pair] || PRINT.mono; setPrint(p[root.dataset.mode === 'dark' ? 1 : 0]); }",
   "function sync() { var p = PRINT[root.dataset.pair] || PRINT.mono, v = p[root.dataset.mode === 'dark' ? 1 : 0]; setPrint(v); $$('[data-cw-src]').forEach(function (el) { el.src = el.dataset.cwSrc.replace('CWKEY', v); }); }")
rp("The QR code and web address are placeholders.</figcaption>", "It follows the colour chosen at the foot of the screen. The QR code and web address are placeholders.</figcaption>")
rp("V = '3'", "V = '4'")
open(p, 'w').write(s)
print('patched')

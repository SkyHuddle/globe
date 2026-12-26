"""Booklet page 1, You: the data page.  python3 /home/user/v2/screens9/p4_01_you.py [out.png]
Grid: five equal columns with 12 pt gutters. Poster on columns 1 to 3, fields on 4 and 5, one chip a column."""
from p4_booklet_common import *

OUT = '/home/user/v2/out/v9/v3/booklet/02-page-you.png'
FIELDS = [(a.replace('Travelling', 'Traveling'), b) for a, b in FIELDS]           # US spelling
GUT = 12; COLW = (R - L - 4 * GUT) / 5; col = lambda i: L + i * (COLW + GUT)
LABEL, VALUE = lambda: font(12.5, 100, 550), lambda: font(17, 105, 750)

def poster(s, x, y, w, h):
    """Where a passport has your photo: the belts are the 19 countries by continent, true shares."""
    c = s.c; c.save(); c.clipPath(rrect(x, y, w, h, 12), True); yy = y; cuts = []
    for q, n in SHARE: c.drawRect(skia.Rect.MakeLTRB(x, yy, x + w, yy + h * n / 19 + 1), paint(COL[q])); yy += h * n / 19; cuts.append(yy)
    c.restore(); pad = 13; f = size_to('19', w - 2 * pad, 89, 800); b = ink_bounds('19', f); f2 = size_to('countries', w - 2 * pad, 105, 750); b2 = ink_bounds('countries', f2)
    top = y + pad; put(s, '19', x + pad, top - b.top(), f, INK)
    base = cuts[2] - 9; put(s, 'countries', x + pad, base, f2, INK); print('19 h', b.height(), 'gap to word', base + b2.top() - top - b.height(), 'sizes', f.getSize(), f2.getSize())
    for q, _ in SHARE: ratio('ink on ' + q, INK, COL[q])

def fields(s, x, y, big=25, gap=17.2, step=37.8):
    """Label, value, air. Returns the last baseline."""
    base = y + 12.5 * CAP
    for i, (a, b) in enumerate(FIELDS):
        put(s, a, x, base, LABEL(), SOFT); v = base + (gap + 5.6 if i == 0 else gap); put(s, b, x, v, font(big, 108, 800) if i == 0 else VALUE(), INK); base = v + step - gap
    ratio('label', SOFT, CREAM); ratio('value', INK, CREAM); return v

def chips(s, y, h=30):
    for i, (q, n) in enumerate(SHARE):
        s.c.drawPath(rrect(col(i), y, COLW, h, 8), paint(COL[q])); cx = col(i) + COLW / 2; put(s, str(n), cx, y + h / 2 + 19 * CAP / 2, font(19, 105, 800), INK, 'c')
        for k, t in enumerate(CN[q]): put(s, t, cx, y + h + 15 + 13.5 * k, font(12.5, 92, 600), INK, 'c')

def machine(s, y1, lines, n=38, lead=18):
    """Both lines n characters, first and last glyph on the text column, last baseline on the bottom margin."""
    f = mono(12, 100, 600); q = lambda t: ink_bounds(t, f)
    for _ in range(4): b = q('P' + '<' * (n - 1)); f.setSize(f.getSize() * (R - L) / b.width())
    b = q('P' + '<' * (n - 1)); print('mrz pt', f.getSize(), 'width', b.width())
    for i, t in enumerate(lines): assert len(t) <= n; s.c.drawString(t.ljust(n, '<'), L - b.left(), y1 - (len(lines) - 1 - i) * lead, f, paint(INK))

def main(out=OUT):
    s = new_screen(); x0, y0, x1, y1 = page_frame(s, 1, 'United States')
    last = fields(s, col(3), y0); h = last - y0; poster(s, x0, y0, col(2) + COLW - x0, h); chips(s, last + 13)
    e = last + 13 + 30 + 15 + 13.5; print('entries from', e, 'to', y1 - 18 - 9)
    entry_stamp(s, 201, e + 51, 'Chicago', when('USA'), 'blue', 'ring', 8); entry_stamp(s, 305, e + 26, 'Lisbon', when('PRT', 2), 'green', tilt=-3)
    entry_stamp(s, 187, e + 147, 'Mexico City', when('MEX'), 'red', tilt=-4, w=114)
    country_sticker(s, 'Japan', 101, e + 73, 116, -6); country_sticker(s, 'Peru', 299, e + 106, 126, 5)
    machine(s, y1, ('P<SKYLER', '19COUNTRIES<23STATES<164CITIES')); finish(s, out)

if __name__ == '__main__': main(*sys.argv[1:])

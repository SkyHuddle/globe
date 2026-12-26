"""Shared frame of the open Passport booklet (pages 1 to 8). Points, canvas 402 x 874 at 3x.

PAGE rectangle     (18, 119, 380, 702)   the warm white page; the fold takes x 18..28
CONTENT rectangle  (42, 175, 364, 686)   what page_frame returns: below the header rule (y 161..163), 16 pt margin right and below
Cover rim          (10, 114, 393, 707)   dots at y 727, caption baseline y 753, "Cover" capsule 16, 65, h 40

new_screen()                                                          -> s (dark ground; status bar)
page_frame(s, page_no, next_label=None, total=TOTAL, header='PASSPORT')   -> (x0, y0, x1, y1)
entry_stamp(s, cx, cy, city, date_text, colour, shape='box'|'ring', tilt=-6, w=None, h=46, r=44)
        flat ink stamp, one family on every page: rings 2.6 and 1 pt, box 2.6 pt, dates 13.5 (box) and 14 (ring). Never scale it.
        date_text '20 DEC 2025'. colour: ARGB int or a key of INKS: 'blue' 'green' 'red' 'black'
country_sticker(s, country, cx, cy, width, tilt=None)                 country: 'JPN' or 'Japan'. width: die-cut edge to edge, pt
        (natural widths 108 to 122 pt print the dated marks at 11.5 pt; 113 to 127 pt, by shape, print them at 12)
city_sticker(s, key, cx, cy, size, tilt=0)                            illustrated sticker, with the same shadow as the country stickers
chip(s, x, y, colour_key, words), note(s, x, y, words)                the count chip under a title, and the quiet words beside it
title_line(s, words)                                                  the page title, one size and one baseline; returns the baseline
top_bar(s)                                                            the glass "Cover" capsule; finish() draws it
finish(s, out_path)                                                   top bar, tab bar, add button, status bar, home indicator, save, check()
check()                                                               every word, sticker and stamp drawn is recorded; says if anything covers a word

Also exported: mono(size, wdth, wght) (Martian Mono), when(iso, k) ('20 DEC 2025' of visit k), and everything p3_booklet_open.py exports:
put, font, fit_font, size_to, ratio, ink_bounds, paint, rrect, COL (continent colours), CAP, INK, CREAM, COVER, SOFT, T, stickers.
"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
from p3_booklet_open import *
from p3_booklet_open import mono, when
from kit.nav import dark_glass
import p1_02_collection as C, p3_booklet_open as O
from p4_00_cover import globe4, silhouette, cast

TOTAL = 8

PAGE = (X, Y, X + W, Y + H); CONTENT = (L, Y + 56, R, Y + H - 16)
INKS = dict(blue=COVER, green=0xFF0B6B43, red=0xFFA3123A, black=INK)
DOT_OFF, CAPTION = 0xFF6E6E78, 0xFFC4C4CC

def pattern(c, cx, cy):
    """Security print, flat: a rosette whose twelve waves open up as the rings grow, down to its centre."""
    t = np.linspace(0, 2 * math.pi, 721); col = paint(T.mix(CREAM, COVER, .095), stroke=.8)
    for k in range(2, 62):
        r = k * 6.4; q = r + 7 * min(1, r / 58) ** 1.3 * np.sin(12 * t + k * .16); p = skia.Path()
        p.addPoly([skia.Point(float(cx + a * math.cos(b)), float(cy + a * math.sin(b))) for a, b in zip(q, t)], True); c.drawPath(p, col)

def ink_ring(s, cx, cy, rot, city, day, col, r=44):
    """Two rings, 2.6 and 1 pt; the date bar is cut to the inner ring."""
    c = s.c; c.save(); c.translate(cx, cy); c.rotate(rot); c.drawCircle(0, 0, r, paint(col, stroke=2.6)); c.drawCircle(0, 0, r - 5, paint(col, stroke=1))
    *d, y = day.split(); d = ' '.join(d); f = font(14, 105, 800); g = skia.Path(); g.addCircle(0, 0, r - 4.5)
    put(s, city, 0, -13, fit_font(city, 2 * r - 31, 13, wght=800, lo=75, hi=115), col, 'c'); c.save(); c.clipPath(g, True)
    c.drawRect(skia.Rect.MakeLTRB(-r, -9, r, 9), paint(col)); c.restore(); put(s, d, 0, 14 * CAP / 2, f, CREAM, 'c'); put(s, y, 0, 13 + 14 * CAP - .5, f, col, 'c'); c.restore()

def new_screen():
    return Screen(bg=GROUND)                                 # finish() draws the status bar, once, as on the cover

def page_frame(s, page_no, next_label=None, total=TOTAL, header='PASSPORT'):
    c = s.c; cov = rrect(X - 8, Y - 5, W + 21, H + 10, 17); shadow(s, cov, dy=14, blur=20, alpha=.75); c.drawPath(cov, paint(COVER))
    for k in range(4): o = 8 - k * 2; c.drawPath(rrect(X, Y, W + o, H, (4, 14, 14, 4)), paint(CREAM if k % 2 else T.mix(CREAM, INK, .3)))
    page = rrect(X, Y, W, H, (4, 14, 14, 4)); c.drawPath(page, paint(CREAM)); c.save(); c.clipPath(page, True); pattern(c, X + W * .56, Y + 440)
    hd = 42; c.drawRect(skia.Rect.MakeLTRB(L, Y + hd, R, Y + hd + 2), paint(COVER))
    c.drawRect(skia.Rect.MakeXYWH(X, Y, 9, H), paint(INK, .07)); c.drawRect(skia.Rect.MakeXYWH(X + 9, Y, 1, H), paint(INK, .16)); c.restore()
    mid = Y + hd / 2 + 2; put(s, header, L, mid + 18 * CAP / 2, font(18, 122.5, 800), COVER); c.drawCircle(R - 15, mid, 15, paint(COVER)); globe4(s, R - 15, mid, 13, COVER, .85)      # the cover's own drawing
    ratio('header', COVER, CREAM)
    py = Y + H + 25; wd = [6] * total; wd[page_no - 1] = 18; x = 201 - (sum(wd) + (total - 1) * 6) / 2
    for i, q in enumerate(wd): c.drawPath(rrect(x, py - 3, q, 6, 3), paint(WHITE if i == page_no - 1 else DOT_OFF)); x += q + 6
    a, b = f'{page_no} of {total}', f'Next: {next_label}' if next_label else ''; f, g = font(14, 100, 750), font(14, 100, 600)
    wa, wb = ink_bounds(a, f).width(), ink_bounds(b, g).width() + 14 if b else 0; x = 201 - (wa + wb) / 2
    put(s, a, x, py + 26, f, WHITE)
    if b: put(s, b, x + wa + 14, py + 26, g, CAPTION)
    ratio('caption', CAPTION, GROUND); ratio('dots', DOT_OFF, GROUND); s.changed(); WORDS.clear(); COVERS.clear(); INKED.clear(); return CONTENT

def top_bar(s):
    h, y, x = 40, 65, 16; f = font(15, 100, 650); w = 13 + 8 + 8 + ink_bounds('Cover', f).width() + 17; dark_glass(s, x, y, w, h, shadow=0); s.changed()   # no shadow: the ground is black and the cover must stay clean
    p = paint(WHITE, stroke=2.3); m = y + h / 2; k = skia.Path(); k.moveTo(x + 20, m - 5.6); k.lineTo(x + 14.4, m); k.lineTo(x + 20, m + 5.6); s.c.drawPath(k, p)
    put(s, 'Cover', x + 29, m + 15 * CAP / 2, f, WHITE)

def finish(s, out_path):
    s.changed(); top_bar(s); s.changed(); nav3.tab_bar3(s, 2); add_button4(s); status_bar(s); home_indicator(s)
    print('contrast:', ', '.join(dict.fromkeys(P.RATIO))); print(s.save(out_path)); check(); return out_path

def entry_stamp(s, cx, cy, city, date_text, colour, shape='box', tilt=-6, w=None, h=46, r=44):
    n = len(WORDS); col = INKS[colour] if isinstance(colour, str) else colour; ratio('stamp ink %06X' % (col & 0xFFFFFF), col, CREAM)
    if shape == 'ring': ink_ring(s, cx, cy, tilt, city.upper(), date_text.upper(), col, r)
    else: ink_box(s, cx, cy, tilt, city.upper(), date_text.upper(), col, w or 116, h)
    INKED.append((f'{city} {shape}', range(n, len(WORDS)), masked(lambda c: (c.translate(cx, cy), c.rotate(tilt), c.drawCircle(0, 0, r, paint(INK, stroke=2.6)) if shape == 'ring' else c.drawPath(rrect(-(w or 116) / 2, -h / 2, w or 116, h, 7), paint(INK, stroke=2.6))))))

ISO3 = {v: k for k, v in NAMES.items()}
SHADE = dict(dy=2.8, blur=3.4, alpha=.58)                 # every sticker on a page: light from above, one height off the paper
def country_sticker(s, country, cx, cy, width, tilt=None):
    iso = country if country in NAMES else ISO3[country]; out = C.SHAPES[C.shape_of(iso, C.outline(iso)[2])][0](); k = width / out.getBounds().width()
    C.shadow = lambda s_, p, **_: shadow(s_, p, dy=SHADE['dy'] / k, blur=SHADE['blur'] / k, alpha=SHADE['alpha'])
    COVERS.append((len(WORDS), iso, masked(lambda c: (c.translate(cx, cy), c.rotate(tilt or 0), c.scale(k, k), c.drawPath(out, paint(INK))))))
    C.country_sticker(s, cx, cy, iso, tilt=tilt, k=k)

def city_sticker(s, key, cx, cy, size, tilt=0):
    im = silhouette(key, cx, cy, size, tilt); p = skia.Paint(AntiAlias=True, ImageFilter=skia.ImageFilters.Blur(SHADE['blur'], SHADE['blur']), ColorFilter=skia.ColorFilters.Blend(T.rgba(T.BLACK, SHADE['alpha']), skia.BlendMode.kSrcIn))
    s.c.drawImageRect(im[0], skia.Rect.MakeXYWH(im[1], im[2] + SHADE['dy'], im[3], im[3]), skia.SamplingOptions(skia.FilterMode.kLinear), p)
    COVERS.append((len(WORDS), key, masked(lambda c: stickers.draw(c, key, cx, cy, size, tilt_deg=tilt, shadow=False)))); stickers.draw(s.c, key, cx, cy, size, tilt_deg=tilt, shadow=False)

def title_line(s, words):
    base = CONTENT[1] + 30 * CAP; put(s, words, L, base, font(30, 112.5, 800), INK, hang=0 if words[0] in 'BDEFHIKLMNPRU' else .5); ratio('title', INK, CREAM); return base

def chip(s, x, y, q, words):
    """Continent color, one per continent on the page; it carries the count."""
    f, h = font(15, 105, 750), 28; w = ink_bounds(words, f).width() + 20
    s.c.drawPath(rrect(x, y, w, h, 8), paint(COL[q])); put(s, words, x + 10, y + h / 2 + 15 * CAP / 2, f, INK); ratio('chip ' + q, INK, COL[q]); return w

def note(s, x, y, words): put(s, words, x, y + 14 + 14 * CAP / 2, font(14, 100, 600), SOFT); ratio('quiet text', SOFT, CREAM)

# ---------- nothing may cover a word: record every word, sticker and stamp, then measure ----------
WORDS, COVERS, INKED = [], [], []                         # (text, quad in pt, size) / (words drawn before it, name, mask) / (name, its own words, mask of its frame)
def masked(draw):
    S = skia.Surface(804, 1748); c = S.getCanvas(); c.scale(2, 2); draw(c); return S.makeImageSnapshot().toarray()[..., 3] > 128
def quad(c, l, t, r, b): m = c.getTotalMatrix(); return [(p.x() / 3, p.y() / 3) for p in m.mapPoints([skia.Point(l, t), skia.Point(r, t), skia.Point(r, b), skia.Point(l, b)])], m.mapRadius(1) / 3
def spy(put_):
    def f(s, t, x, y, fnt, col, align='l', hang=0.0):
        w = put_(s, t, x, y, fnt, col, align, hang); b = ink_bounds(t, fnt); l = {'l': x - hang, 'r': x - w, 'c': x - w / 2}[align]
        q, k = quad(s.c, l, y + b.top(), l + w, y + b.bottom()); WORDS.append((t, q, fnt.getSize() * k)); return w
    return f
def spy_mark(mark_):
    def f(c, kind, tx, ink, field):
        mark_(c, kind, tx, ink, field); w, h = C.mark_text_box(kind, tx); q, k = quad(c, -w / 2, -h / 2, w / 2, h / 2); WORDS.append((' '.join(tx), q, 11.5 * k))
    return f
put = spy(put); C.put, O.put, C.mark = spy(C.put), spy(O.put), spy_mark(C.mark)

def check():
    bad = 0
    for i, (t, q, size) in enumerate(WORDS):
        def cut(c): p = skia.Path(); p.addPoly([skia.Point(2 * u / 2, 2 * v / 2) for u, v in q], True); c.drawPath(p, paint(INK))
        m = masked(cut)
        for z, name, cov in COVERS:
            if z > i and (m & cov).any(): bad += 1; print(f'   COVERED: "{t}" by {name}, {100 * (m & cov).sum() / m.sum():.0f}%')
        for name, own, cov in INKED:
            if i not in own and (m & cov).any(): bad += 1; print(f'   CROSSED: "{t}" and the frame of {name}')
        ys = [v for _, v in q]; xs = [u for u, _ in q]
        if min(ys) > Y and max(ys) < Y + H and (min(xs) < 34 or max(xs) > 372 or max(ys) > 690): print('   near the page edge:', t, min(xs), max(xs), max(ys))
    print('   words', len(WORDS), 'covered or crossed', bad, 'smallest', sorted({(round(z, 1), t) for t, _, z in WORDS})[:3])
    for n, m in [(n, m) for _, n, m in COVERS] + [(n, m) for n, _, m in INKED]: xs, ys = np.nonzero(m.any(0))[0] / 2, np.nonzero(m.any(1))[0] / 2; print('   ', n, xs[0], xs[-1], ys[0], ys[-1])

if __name__ == '__main__':
    s = new_screen(); print(page_frame(s, 3, 'South America')); entry_stamp(s, 110, 260, 'Lisbon', when('PRT', 2), 'green'); entry_stamp(s, 280, 260, 'Chicago', when('USA'), 'blue', 'ring', 9)
    country_sticker(s, 'Japan', 120, 420, 116); finish(s, '/home/user/v2/out/v3/booklet/test-frame.png')

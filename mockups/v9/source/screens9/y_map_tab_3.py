"""Map tab 3: the plus. 03: "Lis" typed. 03b: Lisle is in, and the sheet is still open for the next place."""
from w_map_tab_common import *
from y_map_tab_common import seat
import m_tiles as MT
from y_stick_it_in_plain import plain
from screens.r2_04_zoom_country import rings
from b_country_stack_4 import keyboard
from x_shared import *
TOP, X, NX, R, H = 134, MARGIN, 76, 386, 71
MED = dict(size=20, width='semiexpanded', weight='medium', tracking_em=-.008)


def plain_sticker(s, key, cx, cy, size):
    """A country whose sticker has no drawing yet: the same plain round one that Passport hands over, sized like m_tiles' stickers."""
    a = skia.Image.open(plain(key)).toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType); yy, xx = np.nonzero(a[..., 3] > 200); x0, x1, y0, y1 = xx.min(), xx.max() + 1, yy.min(), yy.max() + 1
    k = size / max(y1 - y0, x1 - x0); c = s.c; c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-(x0 + x1) / 2, -(y0 + y1) / 2)
    c.drawImage(skia.Image.open(plain(key)), 0, 0, skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True)); c.restore(); s.changed()


def plus(s, m):
    cx = R - 17; s.c.drawCircle(cx, m, 17, paint(WHITE, .16)); p = paint(WHITE, stroke=2.4); s.c.drawLine(cx - 6.5, m, cx + 6.5, m, p); s.c.drawLine(cx, m - 6.5, cx, m + 6.5, p); s.changed()


def chevron(s, m): icon(s, 'caret-right', R - 8, m, 16, TEXT_2, weight='bold'); s.changed()


def small_button(s, words, right, m, h=44):
    """A quiet button inside a row: the same body as Undo in the message."""
    w = max(68, wide(words, 'caption', True) + 32); s.c.drawPath(capsule(right - w, m - h / 2, w, h), paint(WHITE, .16)); s.changed(); put(s, words, right - w / 2, m + 5.4, 'caption', align='center', strong=True); return right - w


def name(s, typed, rest, where, m, mark):
    """One result row: the sticker (or plain shape), the name with the typed letters bold, where it is."""
    mark(X + 24, m); a = text(s, typed, NX, m - 1.5, optical=False, **dict(TYPE['row'])) if typed else 0
    if rest: text(s, rest, NX + a, m - 1.5, color=WHITE if not typed else T.rgba(WHITE, .88), optical=False, **MED)
    s.changed(); put(s, where, NX, m + 19, 'caption', TEXT_2)


def sheet(done, lit, counts, typed):
    seat(spaced()); s = globe_screen(counts=None); counts_row(s, [n for n in counts[:2]] + [None if lit else counts[2]]); s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(GROUND, .58)); s.changed()
    if lit: counts_row(s, (None, None, counts[2]), colors=(WHITE, WHITE, lit))      # the count that has just changed, in its continent's colour
    glass(s, 0, TOP, 402, 800, RADIUS.sheet); s.c.drawPath(capsule(201 - 18, TOP + 7, 36, 5), paint(WHITE, .38)); s.changed()
    put(s, 'Add a place', X, TOP + 50, 'headline')
    w = wide(done, 'body', True) + 36                         # 18 each side, 44 high: the very same Cancel as in the Places search (y_places_list_2)
    if done == 'Done': s.c.drawPath(capsule(R - w, TOP + 19, w, 44), paint(WHITE)); s.changed(); put(s, done, R - w / 2, TOP + 47.1, 'body', INK, 'center', strong=True)
    else: glass(s, R - w, TOP + 19, w, 44); put(s, done, R - w / 2, TOP + 47.1, 'body', align='center', strong=True)
    search_field(s, X, TOP + 79, 370, typed, placeholder='City, state or country', active=True); return s, TOP + 79 + 54


def pin_row(s, y):
    m = y + H / 2; s.c.drawPath(rrect(X + 2, m - 22, 44, 44, RADIUS.tile), paint(WHITE, .14)); s.changed(); icon(s, 'map-pin', X + 24, m, 25, WHITE, weight='fill')
    put(s, 'Drop a pin on the map', NX, m - 1.5, 'row'); put(s, 'Move the globe under the pin', NX, m + 19, 'caption', TEXT_2); chevron(s, m)


def typing():
    s, y = sheet('Cancel', None, (19, 23, 164), 'Lis'); st = lambda k: lambda cx, cy: MT.sticker(s, k, cx, cy, 50)
    assert len(next(x for x in cities() if x['name'] == 'Lisbon')['years']) == 3
    for i, (rest, where, mark) in enumerate([('bon', 'Portugal', st('portugal')), ('le', 'Illinois, United States', st('united_states')), ('more', 'Ireland · New country', lambda cx, cy: plain_sticker(s, 'ireland', cx, cy, 50))]):
        m = y + H / 2
        if i: hairline(s, NX, R, y); plus(s, m)
        else: put(s, 'Visited 3 times', R - 24, m + 5.4, 'caption', WHITE, 'right'); chevron(s, m)
        name(s, 'Lis', rest, where, m, mark); y += H
    hairline(s, NX, R, y); pin_row(s, y); keyboard(s); save(s, OUT + '03-add.png')


def stays():
    s, y = sheet('Done', CORAL, (19, 23, 165), None); st = lambda cx, cy: MT.sticker(s, 'united_states', cx, cy, 50)
    m = y + H / 2; name(s, 'Lisle', '', 'Illinois, United States', m, st); x = small_button(s, 'Undo', R, m)
    w = wide('Added', 'caption', True); put(s, 'Added', x - 8, m + 5.4, 'caption', WHITE, 'right', strong=True); icon(s, 'check', x - 8 - w - 11, m, 14, WHITE, weight='bold'); s.changed(); y += H
    for t in ('Naperville', 'Joliet'):
        assert t not in [c['name'] for c in cities()]; hairline(s, NX, R, y); m = y + H / 2; name(s, '', t, 'Near Lisle · Illinois', m, st); plus(s, m); y += H
    hairline(s, NX, R, y); pin_row(s, y); keyboard(s); save(s, OUT + '03b-add-stays-open.png')


if __name__ == '__main__': typing(); stays()

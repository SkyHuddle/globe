"""Change 4, the city sheet in the sea's own blue, and change 5, a real swipe. Both on the new tiles (changes 1, 2 and 6)."""
from p_places_kit import *
from p_places_2 import end
UP = 17
RED_ON_SEA = 0xFFFF9BA2                                    # today's red (#FF5F6B) is made for black; on the sea it needs to be lighter to read
YEL = COL['EU']


def lifted_row(s, q, yy):
    s.c.drawPath(rrect(X + 6, yy + 2, 184, ROW - 4, RADIUS.tile), paint(0xFF2F64AC)); s.changed(); put(s, q['name'], TXT, yy + 28, 'body'); chevron(s, X + 180, yy + 22, size=11, col=WHITE); fig(s, max(q['years']), X + 169, yy + 28, WHITE)


def pill(s, words, x, y, on, ic=None):
    """The date sheet's pill, 44 high: a visit you have is lit in the country's colour, the offer beside it is quiet."""
    w = wide(words, 'caption', True) + 36 + (20 if ic else 0); s.c.drawPath(capsule(x, y, w, 44), paint(YEL) if on else paint(WHITE, .16)); s.changed(); tx = x + w / 2 + (10 if ic else 0)
    if ic: icon(s, ic, x + 25, y + 22, 15, WHITE, weight='bold'); s.changed()
    text(s, words, tx, y + 27.4, color=INK if on else WHITE, align='center', **dict(TYPE['caption'], width='semiexpanded', weight='bold', tracking_em=-.006)); s.changed(); return x + w


def city_sheet():
    s, y, b, py, P = uk_page(UK, up_=UP); c = s.c; c.drawRect(skia.Rect.MakeWH(402, 104), paint(GROUND)); c.drawRect(skia.Rect.MakeLTRB(0, 104, 402, 122), paint(shader=linear(0, 104, 0, 122, [GROUND, T.rgba(GROUND, 0)]))); s.changed(); header(s); fade_bottom(s, 762, 789)
    j = [q['name'] for q in UK].index('Edinburgh'); q = UK[j]; dim(s); lifted_row(s, q, py + j * ROW)
    x, w, L, E = 8, 386, 32, 370; h = 346; top = 849 - h; box = nav._sdf; k, cx, cy = 54, 292, 116
    glass(s, x, top, w, h, RADIUS.sheet, sdf=lambda X_, Y_, W_, H_, rt, rb: box(X_, Y_, W_, H_, RADIUS.sheet, RADIUS.sheet_bottom))
    with veil(lambda u, v: 0 * u * v, lambda u, v: up(v, 250, 130)):
        def make():
            img, _ = MT._map_shut('united_kingdom', w, h, q['lat'], q['lon'], k, cx, cy, 1.9, big=True); H_, W_ = img.shape[:2]; v = ((np.arange(H_) + .5) / 3)[:, None]; u = ((np.arange(W_) + .5) / 3)[None]
            t = np.broadcast_to(up(v, 120, 206), (H_, W_)); sea = MT._long(MT._rgb(SEA), W_, H_); return img * (1 - t[..., None]) + sea * t[..., None]      # the land sinks into the same sea, below and to the left
        own = MT._own; MT._own = lambda c_: [p_ for p_ in own(c_) if not (p_[0][:, 0].max() < -5.3 and p_[0][:, 1].max() < 55.5)]      # Northern Ireland would lie under the pills
        im = MT._cached(('united_kingdom', 'p-edinburgh', (w, h, k, cx, cy, 'e')), make); MT._own = own
    p = skia.Path(); p.addRRect(_rr(x, top, w, h)); c.save(); c.clipPath(p, True); c.drawImageRect(im, skia.Rect.MakeXYWH(x, top, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True)); c.drawPath(p, paint(WHITE, .22, stroke=1.6)); c.restore(); s.changed()
    c.drawPath(capsule(183, top + 7, 36, 5), paint(0xFF0A2247, .55, blur=3)); c.drawPath(capsule(183, top + 7, 36, 5), paint(WHITE, .85)); s.changed(); pin(s, x + cx, top + cy, 38)
    put(s, q['name'], L, top + 54, 'headline'); put(s, 'United Kingdom', L, top + 78, 'caption', T.rgba(WHITE, .9)); round_button(s, 'x', x + w - 12 - 22, top + 12 + 22)
    yy = top + 146; put(s, 'Visits', L, yy, 'caption', T.rgba(WHITE, .9)); e = L
    for yr in sorted(q['years'], reverse=True): e = pill(s, str(yr), e, yy + 14, True) + 8
    pill(s, 'Visit', e, yy + 14, False, 'plus')
    by = top + h - 24 - 44 - 6 - 50 - 2; primary_button(s, 'Show on map', L, by, E - L); put(s, 'Remove Edinburgh', 201, by + 50 + 6 + 27.4, 'caption', RED_ON_SEA, 'center', strong=True)
    print('sheet', top, 'pills', yy + 14, 'button', by); save(s, OUT + 'after-14-place-sheet.png')


def _rr(x, y, w, h):
    r = skia.RRect(); a, b = RADIUS.sheet, RADIUS.sheet_bottom; r.setRectRadii(skia.Rect.MakeXYWH(x + .4, y + .4, w - .8, h - .8), [(a, a), (a, a), (b, b), (b, b)]); return r


def swipe(bed=True, name='after-13-remove-a-place.png'):
    """The row, lifted, is as wide as the card. It has slid left under the card's edge and uncovers two round controls on the sea. Its name waits at the margin."""
    s, y, b, py, P = uk_page(UK); header(s); c = s.c; j = [q['name'] for q in UK].index('Bath'); yy = py + j * ROW; m = yy + ROW / 2; h = 60 if bed else 50; r1 = RIGHT - 16 - 44 - 10 - 44 - 14
    end_ = lambda: (fade_bottom(s, 762, 789), chrome(s, 1)); end_()
    c.drawRect(skia.Rect.MakeWH(402, 874), paint(T.rgba(GROUND, .34))); s.changed()
    c.save(); c.clipRect(skia.Rect.MakeLTRB(X + .7, 0, RIGHT - .7, 874))
    if bed: c.drawRect(skia.Rect.MakeLTRB(X, m - h / 2, RIGHT, m + h / 2), paint(0xFF0A2C5C))      # the bed the row has left
    if bed: c.drawRect(skia.Rect.MakeLTRB(X, m - h / 2, RIGHT, m - h / 2 + 7), paint(shader=linear(0, m - h / 2, 0, m - h / 2 + 7, [T.rgba(T.BLACK, .34), T.rgba(T.BLACK, 0)])))
    row = rrect(X - 40, m - h / 2, r1 - X + 40, h, (0, 18, 18, 0)); c.drawPath(rrect(X - 40, m - h / 2 + 1, r1 - X + 43, h, (0, 18, 18, 0)), paint(T.BLACK, .55, blur=8)); c.drawPath(row, paint(0xFF1D57A3)); c.drawPath(row, paint(WHITE, .20, stroke=1)); c.restore(); s.changed()
    put(s, 'Bath', TXT, yy + 28, 'body'); fig(s, 2026, r1 - 18, yy + 28, WHITE)
    cx = RIGHT - 16 - 22
    for q in (cx, cx - 54): c.drawCircle(q, m + 3, 22, paint(T.BLACK, .40, blur=6))
    round_button(s, 'calendar-blank', cx - 54, m); c.drawCircle(cx, m, 22, paint(0xFFE5404E)); c.drawCircle(cx, m, 21.6, paint(WHITE, .28, stroke=.8)); s.changed(); icon(s, 'trash', cx, m, 21, WHITE, weight='bold'); s.changed()
    save(s, OUT + name)


if __name__ == '__main__':
    use(True); bright_tiles(); city_sheet(); swipe(False); swipe(True, 'alt-13-remove-a-place-on-a-strip.png')
    sheet('ba-city-sheet.png', 'places-tab/14-place-sheet.png', 'after-14-place-sheet.png'); sheet('ba-swipe.png', 'places-tab/13-remove-a-place.png', 'after-13-remove-a-place.png')

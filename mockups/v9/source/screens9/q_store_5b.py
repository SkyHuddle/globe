"""Store 5: All 50 states, too. The states map has come off the page: the map of passport/05 (its shapes, ink, white edges, sheen and codes) as one large die-cut sheet, wider than the phone, held a little
crooked over the book. All 23 states are in it, Texas too, so the page's count is true. The screen under it is passport/05's own page, without its map. python3 q_store_5b.py"""
from q_store_common import *
import p6_03_united_states as U, p3_states as Z, p1_03_states_map as S
from scipy import ndimage as ndi
AF = COL['AF']; K5 = 1.310
CX, CY, TILT = 217, 510, -7                                  # the sheet's middle and its lean; its upper edge keeps 6 clear of the line "First state"
CHIP = {'MA': (403, 455), 'NJ': (404, 487)}                  # the two visited states too small for a code get it on a loose piece beside them, as on the page's own chips
FROM = (400.6, 431.5), (377.4, 461.5)                        # where the two lines start, inside Massachusetts and New Jersey


def as_image(a): return skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType, skia.kUnpremul_AlphaType).withDefaultMipmaps()


def blank_page():
    """passport/05 as it is, without the map."""
    import q_passport_common as Q; from p2_passport_page import REGION; from passport.data import STATES
    s = Q.page8(3); Q.of_line(s, 23, 'of 50 states', Q.BASE); Q.say(s, 'First state: Illinois \u00b7 Jun 2014', Q.L, Q.BASE + 24, 'caption', Q.SOFT); y = 262 + 605 * U.K + 24; tot = 0
    for i, r in enumerate(('West', 'Midwest', 'South', 'Northeast')):
        al = [q for q in REGION[r].split() if q != 'DC']; n = sum(q in STATES for q in al); tot += n; yy = y + i * 47; Q.hairline(s, Q.L, Q.R, yy, 'paper'); Q.say(s, r, Q.L, yy + 28.5, 'body', INK, strong=True); Q.say(s, f'{n} of {len(al)}', Q.R, yy + 28.5, 'body', INK, 'right')
    assert tot == 23; s.changed(); chrome(s, 2); status_bar(s); home_indicator(s); s.changed(); return s.snapshot()


def cut(rs, d, r):
    """The knife round a whole group of shapes: grown by d, bays narrower than 2r bridged."""
    q = Z.q_; n = 160; m = np.pad(Z.mask(rs), n); m = Z.shrink(np.pad(Z.grow(m, (d + r) * q), 1), r * q)[1:-1, 1:-1]; m = ndi.binary_fill_holes(m)
    f = ndi.gaussian_filter(np.where(m, ndi.distance_transform_edt(m) - .5, .5 - ndi.distance_transform_edt(~m)).astype(np.float32), 5) + 1e-5; return S.path_of([(p + .5 - n) / q for p in Z.contours(f) if S.area(p) > 400])


def lifted_map(s, cx, cy, tilt):
    import q_passport_common as Q
    c = s.c; NA = COL['NA']; U.MX = U.MY = 0; ST = list(U.STATES); assert len(ST) == 23
    base = Z.shapes(close=1.4, open_=.7, sig=.58, least=9); main = [k for k in base if k not in ('AK', 'HI')]; path = {k: S.path_of(v) for k, v in base.items()}; allr = [r for k in main for r in base[k]]
    a = np.concatenate(allr); mx, my = (a.min(0) + a.max(0)) / 2; mid = {k: np.concatenate(v).mean(0) for k, v in base.items()}
    sheets = [allr, base['AK'], base['HI']]
    away = {'AK': (-21, -1), 'HI': (-70, 37)}                  # the two loose pieces, moved after they are cut (the cutting mask starts at 0)
    edge = [cut(sheets[0], 4.6, 5), cut(sheets[1], 4.0, 3), cut(sheets[2], 4.0, 5)]; line = [cut(allr, .95, 1.5), cut(sheets[1], .9, 1.2), None]
    for i, k in ((1, 'AK'), (2, 'HI')): [p.offset(*away[k]) for p in (edge[i], line[i], path[k]) if p]
    def turn(dx=0, dy=0): c.translate(cx + dx, cy + dy); c.rotate(tilt); c.scale(K5, K5); c.translate(-mx, -my)
    for dx, dy, bl, al in ((12, 34, 22, .40), (5, 14, 9, .30), (1.5, 4, 2.4, .34)):
        c.save(); turn(dx, dy)
        for e in edge: c.drawPath(e, paint(0xFF2A1405, al, blur=bl / K5))
        c.restore()
    c.save(); turn()
    for e, l in zip(edge, line):
        for d in (1.5, 1.0, .5): c.save(); c.translate(d * .3, d); c.drawPath(e, paint(U.THICK)); c.restore()
        c.drawPath(e, paint(WHITE))
        if l: c.drawPath(l, paint(U.VINK))
    c.drawPath(cut(allr, 0, 1.5), paint(WHITE))              # open water inside the outline (Lake Michigan) is bare vinyl, not ink
    c.drawPath(path['HI'], U.rounded(paint(U.VINK, stroke=1.9))); q = skia.Path()
    for k in base: q.addPath(path[k])
    c.drawPath(q, paint(U.CREAM))
    for k in base:
        if k not in ST and k != 'HI': c.drawPath(path[k], U.rounded(paint(0xFFB5AC98, stroke=.8)))
    at = lambda k, d: S.path_of(Z.offset(base[k], d)); order = sorted(ST, key=lambda k: (k in ('NJ', 'MA'), -mid[k][1])); lw = {k: U.LINEW if k not in U.FINE else U.FINEW for k in order}
    fill = {k: at(k, -U.IN - lw[k]) for k in order}; S.EDGE, S.GROW = U.OUTW + U.IN + U.LINEW, 0
    for k in order:
        e = U.knife(base[k], U.OUTW); ink = at(k, -U.IN); body = skia.Path(fill[k])
        if k == 'NY':
            isle = skia.Path(); isle.addRect(skia.Rect.MakeLTRB(855 * U.K, 190 * U.K, 960 * U.K, 260 * U.K)); part = lambda d: skia.Op(at(k, d), isle, skia.PathOp.kIntersect_PathOp); ink, body = skia.Op(ink, part(.45), skia.PathOp.kUnion_PathOp), skia.Op(body, part(-.12), skia.PathOp.kUnion_PathOp)
        U.vinyl(c, e, ink, body, NA)
    s.changed(); S.code_font = lambda z, mar: Q.art_font(z, 95 if mar >= .5 else 84, 760); left = []
    def word(k, x, y, g, col): Q.art_put(s, k, x, y + g.getSize() * U.CAP / 2, g, col, 'c')
    for i, k in enumerate(order):
        if k in ('NJ', 'MA'): continue                       # too small for a code: on a chip, below
        got = S.seat(fill[k], [fill[o] for o in order[i + 1:]], k, ((14, 2.0), (13, 1.), (12, 1.0), (12, .5), (11, .5), (10, .5), (10, .3), (9, .3), (8.5, .15)))
        if got: g, x, yy = got; word(k, x, yy, g, INK)
        else: left.append(k)
    for k in base:
        if k in ST or k in ('VT', 'NH', 'RI', 'CT', 'DE', 'MD', 'WV', 'HI'): continue
        got = S.seat(path[k], [fill[o] for o in order], k, ((12, 1.6), (12, .9), (12, .5), (11, .5), (10, .5), (9, .3)))
        if got: g, x, yy = got; word(k, x, yy, Q.art_font(g.getSize(), 84, 600), U.CODE_Q)
        else: left.append(k)
    print('no code:', left); c.save(); c.clipPath(edge[0], True); b = edge[0].getBounds()
    for u, w, al in ((.20, .10, .16), (.33, .035, .12)):     # one laminate over the whole sheet
        x = b.left() + u * b.width(); h = b.height(); p = skia.Path(); p.addPoly([skia.Point(x + v + sg * .55 * h / 2, b.centerY() - sg * h / 2) for v, sg in ((0, 1), (w * b.width(), 1), (w * b.width(), -1), (0, -1))], True); c.drawPath(p, paint(WHITE, al))
    m = c.getTotalMatrix(); r = m.mapRect(b); print('sheet on the picture', [round(v / 3, 1) for v in (r.left(), r.top(), r.right(), r.bottom())]); c.restore(); c.restore(); s.changed()
    for (a, b), (x, y) in zip(FROM, CHIP.values()): c.drawLine(a, b, x, y, paint(U.VINK, stroke=1.1)); c.drawCircle(a, b, 1.9, paint(U.VINK)); s.changed()      # as on the page, a fine line says which piece it names
    for k, (x, y) in CHIP.items():                           # the page's chip (p6_03.chip) at the sheet's own size, cut from the same vinyl
        w, h = 25.5, 16.; c.save(); c.translate(x, y); c.rotate(tilt); e = rrect(-w / 2 - 3.6, -h / 2 - 3.6, w + 7.2, h + 7.2, 8)
        for dx, dy, bl, al in ((5, 12, 8, .34), (1.5, 4, 2.4, .34)): q = skia.Path(e); q.offset(dx, dy); c.drawPath(q, paint(0xFF2A1405, al, blur=bl))
        for d in (1.5, 1.0, .5): q = skia.Path(e); q.offset(d * .4, d * K5); c.drawPath(q, paint(U.THICK))
        c.drawPath(e, paint(WHITE)); b = rrect(-w / 2, -h / 2, w, h, 4.6); c.drawPath(b, paint(U.VINK)); f = rrect(-w / 2 + 1.1, -h / 2 + 1.1, w - 2.2, h - 2.2, 3.6); c.drawPath(f, paint(NA)); g = Q.art_font(12.5, 84, 760); s.changed()
        Q.art_put(s, k, 0, g.getSize() * U.CAP / 2, g, INK, 'c'); c.restore(); s.changed()


if __name__ == '__main__':
    s = page(AF, ('All 50', 'states, too.')); phone(s, as_image(blank_page())); lifted_map(s, CX, CY, TILT); done(s, '05-all-50-states.png')

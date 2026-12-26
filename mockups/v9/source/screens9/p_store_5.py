"""Store 5, proposed: the states map has come off the page. The same map as passport/05 (its shapes, ink, white edges, sheen, codes) as one large die-cut sheet, wider than the phone, held a little
crooked over the book; Texas has come off the map in turn, a full vinyl sticker with its name, and left its place behind. The page below is passport/05's own, without its map."""
from p_store_1 import *
import q_store_common as QS
import p_store_states as PS
import p6_03_united_states as U, p3_states as Z, p1_03_states_map as S
from scipy import ndimage as ndi
AF = COL['AF']; K5 = 1.300


def blank_page():
    """passport/05 without the map."""
    import q_passport_common as Q; from p2_passport_page import REGION; from passport.data import STATES
    s = Q.page8(3); Q.of_line(s, 23, 'of 50 states', BASE_(Q)); Q.say(s, 'First state: Illinois \u00b7 Jun 2014', Q.L, BASE_(Q) + 24, 'caption', Q.SOFT); y = 262 + 605 * .336 + 24
    for i, r in enumerate(('West', 'Midwest', 'South', 'Northeast')):
        al = [q for q in REGION[r].split() if q != 'DC']; n = sum(q in STATES for q in al); yy = y + i * 47; Q.hairline(s, Q.L, Q.R, yy, 'paper'); Q.say(s, r, Q.L, yy + 28.5, 'body', INK, strong=True); Q.say(s, f'{n} of {len(al)}', Q.R, yy + 28.5, 'body', INK, 'right')
    s.changed(); chrome(s, 2); status_bar(s); home_indicator(s); s.changed(); return s.snapshot()
def BASE_(Q): return Q.BASE


def cut(rs, d, r):
    """The knife round a whole group of shapes: grown by d, bays narrower than 2r bridged."""
    q = Z.q_; n = 160; m = np.pad(Z.mask(rs), n); m = Z.shrink(np.pad(Z.grow(m, (d + r) * q), 1), r * q)[1:-1, 1:-1]; m = ndi.binary_fill_holes(m)
    f = ndi.gaussian_filter(np.where(m, ndi.distance_transform_edt(m) - .5, .5 - ndi.distance_transform_edt(~m)).astype(np.float32), 5) + 1e-5; return S.path_of([(p + .5 - n) / q for p in Z.contours(f) if S.area(p) > 400])


def lifted_map(s, cx, cy, tilt, gone='TX'):
    c = s.c; NA = COL['NA']; U.MX = U.MY = 0; ST = [k for k in U.STATES if k != gone]
    base = Z.shapes(close=1.4, open_=.7, sig=.58, least=9); base = dict(base, AK=[r + (-13, 1) for r in base['AK']], HI=[r + (-62, 40) for r in base['HI']]); main = [k for k in base if k not in ('AK', 'HI')]; path = {k: S.path_of(v) for k, v in base.items()}; allr = [r for k in main for r in base[k]]
    a = np.concatenate(allr); mx, my = (a.min(0) + a.max(0)) / 2; sheets = [allr, base['AK'], base['HI']]
    edge = [cut(sheets[0], 4.6, 5), cut(sheets[1], 4.0, 3), cut(sheets[2], 4.0, 5)]; line = [cut(sheets[0], .95, 1.5), cut(sheets[1], .9, 1.2), None]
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
    c.drawPath(cut(sheets[0], 0, 1.5), paint(WHITE))                       # open water inside the outline (Lake Michigan) is bare vinyl, not ink
    p = skia.Path(); q = skia.Path()
    for k in base:
        if k == 'HI': c.drawPath(path[k], U.rounded(paint(U.VINK, stroke=1.9)))
    for k in base: q.addPath(path[k])
    c.drawPath(q, paint(U.CREAM))
    for k in base:
        if k not in ST and k != 'HI': c.drawPath(path[k], U.rounded(paint(0xFFB5AC98, stroke=.8)))
    c.save(); g = S.path_of(Z.offset(base[gone], -1.6)); c.drawPath(g, paint(T.mix(U.CREAM, NA, .30))); d = paint(NA, stroke=1.3); d.setPathEffect(skia.DashPathEffect.Make([3.4, 2.6], 0)); c.drawPath(g, U.rounded(d)); c.restore()
    at = lambda k, d: S.path_of(Z.offset(base[k], d)); mid = {k: np.concatenate(v).mean(0) for k, v in base.items()}; order = sorted(ST, key=lambda k: (k in ('NJ', 'MA'), -mid[k][1])); lw = {k: U.LINEW if k not in U.FINE else U.FINEW for k in order}
    fill = {k: at(k, -U.IN - lw[k]) for k in order}; S.EDGE, S.GROW = U.OUTW + U.IN + U.LINEW, 0
    for k in order:
        e = U.knife(base[k], U.OUTW); ink = at(k, -U.IN); body = skia.Path(fill[k])
        if k == 'NY':
            isle = skia.Path(); isle.addRect(skia.Rect.MakeLTRB(855 * U.K, 190 * U.K, 960 * U.K, 260 * U.K)); part = lambda d: skia.Op(at(k, d), isle, skia.PathOp.kIntersect_PathOp); ink, body = skia.Op(ink, part(.45), skia.PathOp.kUnion_PathOp), skia.Op(body, part(-.12), skia.PathOp.kUnion_PathOp)
        U.vinyl(c, e, ink, body, NA)
    s.changed(); import q_passport_common as Q; S.code_font = lambda z, mar: Q.art_font(z, 95 if mar >= .5 else 84, 760); left = []
    for i, k in enumerate(order):
        got = S.seat(fill[k], [fill[o] for o in order[i + 1:]], k, ((14, 2.0), (13, 1.), (12, 1.0), (12, .5), (11, .5), (10, .5), (10, .3)))
        if got and k != 'LA' : g, x, yy = got; Q.art_put(s, k, x, yy + g.getSize() * U.CAP / 2, g, INK, 'c')
        else: left.append(k)
    for k in base:
        if k in U.STATES or k in ('VT', 'NH', 'RI', 'CT', 'DE', 'MD', 'WV', 'HI'): continue
        got = S.seat(path[k], [fill[o] for o in order], k, ((12, 1.6), (12, .9), (12, .5), (11, .5), (10, .5), (9, .3)))
        if got: g, x, yy = got; Q.art_put(s, k, x, yy + g.getSize() * U.CAP / 2, Q.art_font(g.getSize(), 84, 600), U.CODE_Q, 'c')
        else: left.append(k)
    print('no code:', left); c.save(); c.clipPath(edge[0], True); b = edge[0].getBounds()
    for u, w, al in ((.20, .10, .16), (.33, .035, .12)):                                   # one laminate over the whole sheet
        x = b.left() + u * b.width(); h = b.height(); p = skia.Path(); p.addPoly([skia.Point(x + v + sg * .55 * h / 2, b.centerY() - sg * h / 2) for v, sg in ((0, 1), (w * b.width(), 1), (w * b.width(), -1), (0, -1))], True); c.drawPath(p, paint(WHITE, al))
    c.restore(); c.restore(); s.changed()


if __name__ == '__main__':
    s = page(AF, ('All 50', 'states, too.')); phone(s, as_image(blank_page())); lifted_map(s, 215, 512, -5)
    PS.draw(s.c, 'texas', 329, 813, 192); s.changed()
    s.save(OUT9 + 'after-store-5.png'); ba_sheet(NOW + 'app-store/05-all-50-states.png', OUT9 + 'after-store-5.png', 'ba-store-5.png')

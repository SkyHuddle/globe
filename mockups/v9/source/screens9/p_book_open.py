"""The open page drawn as a book: a fold with depth, a stack of page edges at the right and foot (as on the closed cover), a thin board, one corner a little lifted."""
import p_book_kit as BK
from p_book_kit import *
import q_passport_2 as Q2
from q_passport_2 import NAME, KEY, EMPTY8, line2
BX, BY, BR, BB = OUTER                                         # the board, 10..392 x 114..707: unchanged, so closed and open still fill one rectangle
TX, TY, TR, TB = 14.0, 116.6, 380.6, 697.2                      # the top page: board shows 4 at the fold, 2.6 above
SHEETS = 6; DX, DY = 1.25, 1.05                                 # six sheets under it, each this much further out to the right and down
LIFT_ = (84, 70, 7.0, 6.6)                                      # the lifted corner: how far along the foot and up the side it starts, and how far its tip has come in
edge = lambda k: (TX, TY, TR + DX * k, TB + DY * k)
def sheet_path(k): a, b, r, f = edge(k); return rrect(a, b, r - a, f - b, (3, 13, 13, 3))
def top_path():
    """The top page. Its lower right corner has come up: foot and side bend in towards a tip that is a little nearer to you."""
    a, b, r, f = edge(0); u, v, du, dv = LIFT_; p = skia.Path(); p.moveTo(a, b + 3); p.quadTo(a, b, a + 3, b); p.lineTo(r - 13, b); p.arcTo(skia.Rect.MakeLTRB(r - 26, b, r, b + 26), -90, 90, False)
    A, B = (r - du, f - dv - 13), (r - du - 14.5, f - dv + .9); ta, tb = (-.26, .966), (-.972, .235)      # the rounded tip lies between A and B; every joint shares its direction
    p.lineTo(r, f - v); p.cubicTo(r, f - v * .60, A[0] - ta[0] * 24, A[1] - ta[1] * 24, *A); p.cubicTo(A[0] + ta[0] * 7.6, A[1] + ta[1] * 7.6, B[0] - tb[0] * 7.6, B[1] - tb[1] * 7.6, *B)
    p.cubicTo(B[0] + tb[0] * 26, B[1] + tb[1] * 26, r - u * .66, f, r - u, f); p.lineTo(a + 3, f); p.quadTo(a, f, a, f - 3); p.close(); return p
LINP = lambda a, b, cols, pos: skia.GradientShader.MakeLinear([skia.Point(*a), skia.Point(*b)], [int(c) for c in cols], pos)
def shade_fold(c):
    """The page sinks into the fold, then swells: dark at the fold, gone after 34 points, a breath of light on the swell."""
    k = lambda a: T.rgba(0xFF2A1D10, a)
    c.drawRect(skia.Rect.MakeLTRB(TX, TY, TX + 40, TB), skia.Paint(Dither=True, Shader=LINP((TX, 0), (TX + 40, 0), [k(.50), k(.30), k(.165), k(.075), k(.025), k(0)], [0, .07, .20, .42, .70, 1])))
def light(c):
    c.drawRect(skia.Rect.MakeLTRB(TX + 20, TY, TX + 110, TB), skia.Paint(Dither=True, Shader=LINP((TX + 20, 0), (TX + 110, 0), [0x00FFFFFF, 0x5CFFFFFF, 0x00FFFFFF], [0, .38, 1])))
    c.drawRect(skia.Rect.MakeLTRB(TR - 90, TY, TR, TB), skia.Paint(Dither=True, Shader=LINP((TR - 90, 0), (TR, 0), [T.rgba(0xFF4A3A20, 0), T.rgba(0xFF4A3A20, .055)], [0, 1])))
def curl(c):
    """What the lifted corner does to the light: a soft bright roll across it, then a little shade at the very tip."""
    a, b, r, f = edge(0); k = lambda a_: T.rgba(0xFF3A2A14, a_)
    # the lift runs along the line from (r - 92, f) to (r, f - 74); m is on it, t is the tip
    m = (r - 46, f - 40); t = (r - 1, f + 5); c.drawRect(skia.Rect.MakeLTRB(r - 110, f - 100, r + 2, f + 2), skia.Paint(Dither=True, Shader=LINP(m, t, [k(0), k(.06), 0x00FFFFFF, 0x9CFFFFFF, 0x30FFFFFF, k(.10)], [0, .16, .30, .56, .78, 1])))
def bookpage(s, n):
    c = s.c; cov = rrect(BX, BY, BR - BX, BB - BY, (9, 16, 16, 9)); sh = BK.C['shade']
    shadow(s, cov, dy=16, blur=20, alpha=.66, color=sh); shadow(s, cov, dy=4, blur=5, alpha=.40, color=sh); c.drawPath(cov, paint(COVER))
    c.save(); c.clipPath(cov, True)                              # the board: cloth, light along the top edge, a rounded back at the fold
    c.drawRect(skia.Rect.MakeLTRB(BX, BY, BX + 7, BB), paint(shader=linear(BX, 0, BX + 7, 0, [0x40FFFFFF, 0x12FFFFFF, 0x66060A3A], [0, .4, 1])))
    c.drawRect(skia.Rect.MakeLTRB(BX, BB - 5, BR, BB), paint(0xFF0A0E46, .28)); c.drawRect(skia.Rect.MakeLTRB(BR - 4, BY, BR, BB), paint(0xFF0A0E46, .18)); c.restore(); BK.cloth(s, cov, .18)
    c.save(); c.clipPath(cov, True); c.drawPath(cov, paint(shader=linear(0, BY, 0, BY + 60, [0x9CFFFFFF, 0x10FFFFFF], [0, 1]), stroke=1.3)); c.restore()
    low = sheet_path(SHEETS); c.save(); c.clipPath(cov, True); shadow(s, low, dy=1, blur=1.6, alpha=.55, color=0xFF050830); c.restore()      # the block sits in the board
    for k in range(SHEETS, 0, -1):
        p = sheet_path(k); c.drawPath(p, paint(T.mix(CREAM, INK, .045 * k / SHEETS + .01))); c.save(); c.clipPath(p, True); c.drawPath(p, paint(0xFF6E604A, .62 if k % 3 else .85, stroke=.9)); c.restore()
    nxt = sheet_path(1); top = top_path(); c.save(); c.clipPath(nxt, True); a, b, r, f = edge(0)
    c.drawPath(nxt, paint(T.mix(CREAM, INK, .05)))
    shadow(s, top, dy=.5, blur=.7, alpha=.34, color=0xFF2A1D10); q = skia.Paint(); c.saveLayer(None, None); shadow(s, top, dy=2, blur=1.4, alpha=.40, color=0xFF2A1D10); shadow(s, top, dy=4, blur=4.5, alpha=.42, color=0xFF2A1D10)
    q = skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(r - 4, f - 4), 92, [0xFF000000, 0xC0000000, 0x00000000], [0, .35, 1])); q.setBlendMode(skia.BlendMode.kDstIn); c.drawPaint(q); c.restore()      # deepest under the tip, gone where the page lies flat
    c.restore()
    c.drawPath(top, paint(CREAM)); c.save(); c.clipPath(top, True); pattern(c, PX0 + PW * .56, PY0 + 440); light(c); c.drawRect(skia.Rect.MakeLTRB(L, PY0 + 42, R, PY0 + 44), paint(COVER)); shade_fold(c); c.restore(); s.changed()
def finish_page(s):
    """After the words: the corner's light goes over everything printed there, and the page gets its thin cut edge."""
    c = s.c; top = top_path(); c.save(); c.clipPath(top, True); curl(c); c.drawPath(top, paint(shader=linear(0, TY, 0, TB, [0x00FFFFFF, 0x00FFFFFF, 0x8CFFFFFF], [0, .8, 1]), stroke=1.0)); c.restore(); s.changed()
BK.BOOKPAGE = bookpage

def overview9():
    """q_passport_2.overview, with the band cut to the new page and shaded by the same fold."""
    s = page8(1); c = s.c; y = PY0 + 44 + 16 + 94 * CAP
    w = text(s, '19', L, y, size=94, width='semiexpanded', weight='bold', color=INK, tracking_em=-.045); s.changed(); say(s, 'countries', L + w + 11, y, 'title', INK)
    y = world(s, PX0 - 16.5, PX0 + PW - 11.5, y + 17, set(VISITS))
    y += 36; line2(s, len(SHARE), 'of 7 continents', y); y += 14; h = 26; g = 2; X0, X1 = TX, TR
    c.save(); c.clipPath(top_path(), True); u = (X1 - X0 - g * (len(SHARE) - 1)) / 19; x = X0
    for q, n in SHARE: c.drawRect(skia.Rect.MakeXYWH(x, y, n * u, h), paint(COL[q])); x += n * u + g
    c.clipRect(skia.Rect.MakeXYWH(X0, y, X1 - X0, h)); shade_fold(c); c.restore(); s.changed()
    y += h + 23; n = dict(SHARE); w = (R - L - 26) / 2
    for i, col in enumerate(KEY):
        x = L + i * (w + 26)
        for k, q in enumerate(col):
            b = y + k * 22; m = b - 5.4
            if q in n: c.drawCircle(x + 6, m, 6, paint(COL[q])); s.changed(); say(s, NAME[q], x + 20, b, 'caption', INK); say(s, n[q], x + w, b, 'caption', INK, 'right', strong=True)
            else: c.drawCircle(x + 6, m, 5.4, paint(EMPTY8, stroke=1.2)); s.changed(); say(s, NAME[q], x + 20, b, 'caption', SOFT)
    y += 66 + 14; hairline(s, L, R, y, 'paper'); y += 32; line2(s, 164, 'cities', y); y += 14; hairline(s, L, R, y, 'paper'); y += 32; line2(s, 23, 'of 50 states', y); finish_page(s); return s
if __name__ == '__main__': cure = sys.argv[1] if len(sys.argv) > 1 else 'navy'; use(cure, book=True); done(overview9(), f'after-02-overview-open-book.png')

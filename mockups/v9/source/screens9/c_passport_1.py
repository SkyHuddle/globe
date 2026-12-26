"""Idea 1, Stick it in yourself. 01 = the sticker in the hand; 01b = stuck, 18 has become 19."""
from c_passport_common import *
SHEET = 716

def held(c, k, cx, cy, w, tilt, fold):
    """Sticker in the air with one corner bent back. fold: (point, direction of the corner) in sticker space, pt."""
    n = w * BOX; r = skia.Rect.MakeXYWH(-n / 2, -n / 2, n, n); (px, py), ang = fold; B = 900
    half = lambda sgn: skia.Rect.MakeLTRB(-B, -B, 0, B) if sgn < 0 else skia.Rect.MakeLTRB(0, -B, B, B)
    F = skia.Matrix().setRotate(ang).postTranslate(px, py); inv = skia.Matrix(); F.invert(inv)       # fold frame: x > 0 is the lifted corner
    def cut(side): q = skia.Path(); q.addRect(half(side)); q.transform(F); return q
    mir = skia.Matrix(); mir.preConcat(F); mir.preScale(-.84, 1); mir.preConcat(inv)                                   # the corner, turned over the fold and foreshortened
    for dx, dy, b, al in ((16, 40, 17, .46), (5, 13, 6, .22)):                                       # its shadow on the page, without the lifted corner
        c.save(); c.translate(cx + dx, cy + dy); c.rotate(tilt); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(b, b), Alphaf=al)); c.clipPath(cut(-1), True); tinted(c, k, r, T.BLACK); c.restore(); c.restore()
    c.save(); c.translate(cx, cy); c.rotate(tilt)
    c.save(); c.clipPath(cut(-1), True); c.drawImageRect(body(k), r, LIN)
    c.saveLayer(); tinted(c, k, r, T.WHITE)                                                          # it bends up toward the fold: light, then a soft dark under the flap
    c.concat(F); c.drawRect(half(-1), skia.Paint(BlendMode=skia.BlendMode.kSrcIn, Shader=skia.GradientShader.MakeLinear([skia.Point(-w * .34, 0), skia.Point(0, 0)], [0x00FFFFFF, 0x00FFFFFF, 0x3CFFFFFF, 0x10000000], [0, .3, .8, 1]))); c.restore(); c.restore()
    c.save(); c.clipPath(cut(-1), True); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(5, 5), Alphaf=.5)); c.translate(-3, 5); c.concat(mir); tinted(c, k, r, T.BLACK); c.restore(); c.restore()
    c.save(); c.clipPath(cut(-1), True); c.saveLayer(); c.save(); c.concat(mir); tinted(c, k, r, 0xFFF3F5F8); c.restore(); c.concat(F)
    c.drawRect(half(-1), skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([skia.Point(-w * .3, 0), skia.Point(0, 0)], [0xFFFFFFFF, 0xFFF2F5F8, 0xFFC3CCD6, 0xFFE3E9EF, 0xFFAEB8C4], [0, .35, .72, .9, 1]))); c.restore(); c.restore()
    c.restore()

def base(n, skip):
    s = new_screen(); page_frame(s, 2, 'United States', total=3); s.c.save(); big_count(s, n); wall(s.c, skip); s.c.restore(); return s

def first():
    s = base(18, ('japan',)); c = s.c
    # the release sheet it came on, sliding up over the bar
    sh = rrect(0, SHEET, 402, 200, (26, 26, 0, 0)); shadow(s, sh, dy=-4, blur=14, alpha=.5); c.drawPath(sh, paint(BACK)); c.save(); c.clipPath(sh, True)
    for i in range(-2, 12):                                                                           # the printed back: thin diagonal ticks, as on real liner
        c.drawLine(i * 44 - 40, 874, i * 44 + 120, SHEET, paint(0xFFDDE4EB, stroke=9))
    k = 'japan'; c.save(); c.translate(84, 787); q = outline_of(k, 100); c.drawPath(q, paint(0xFFFBFCFD)); c.drawPath(q, paint(BACK_LINE, stroke=1.2)); c.restore(); c.restore()
    put(s, 'Japan is new', 158, 768, font(21, 110, 800), INK); put(s, 'Put it anywhere you like.', 158, 789, font(14, 100, 600), 0xFF4A5058)
    ratio('liner text', 0xFF4A5058, BACK); pill(s, 158, 802, 156, 40, 'Stick it for me', INK, WHITE, 15)
    held(c, k, 246, 586, 196, 9, ((72, 62), 40))
    s.changed(); return s

def second():
    s = base(19, ()); c = s.c
    for i, w in enumerate(('Hold a sticker', 'to move it')): put(s, w, R, 199 + 17 * i, font(14, 100, 600), SOFT, 'r')
    top_bar(s); s.changed(); nav3.tab_bar3(s, 2); add_button4(s); return s

if __name__ == '__main__':
    s = first(); end(s, '01-stick-it-in.png', True); s = second(); end(s, '01b-stuck.png')

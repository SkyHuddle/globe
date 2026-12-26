"""5a: day one, nineteen countries already stuck in. 5b: more than twenty, the page scrolls inside the book."""
from t_passport_tab_common import *
def day_one():
    W = load('wall'); report(W, skip=('australia',)); s = page(19); wall(s.c, W, ('australia',)); tray(s, hole=False, sticker=False); c = s.c; keys = sorted(i[0] for i in W if i[0] != 'australia')
    for n, k in enumerate(keys):                              # the sheet they came on: nineteen empty cuts
        r, q = divmod(n, 7); w = 17 / math.sqrt(max(K.body(k).toarray()[..., 3].mean() / 255 * 2.25, .1)); c.save(); c.translate(35 + q * 21.5 + (21 if r == 2 else 0), 721 + r * 24.5); c.rotate((-6, 5, -3)[n % 3]); p = outline(k, w); c.drawPath(p, paint(0xFFFCFDFE)); c.drawPath(p, paint(0xFF94A3B2, stroke=1)); c.restore()
    f = font(16, 102, 750); put(s, 'We stuck these', 200, 728, f, INK); put(s, 'in for you.', 200, 748, f, INK); put(s, 'Hold one to move it.', 200, 770, font(14, 100, 600), GREY); ratio('tray', GREY, 0xFFDCE4EC); top_bar(s); end6(s, '05a-day-one.png', True)
def many():
    W = load('scroll'); report(W); s = page(); c = s.c; box = rrect(18, 119, 362, 583, (4, 14, 14, 4)); HB = 207; c.save(); c.clipPath(box, True); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, HB, 402, 800)); wall(c, W); c.restore()
    c.drawRect(skia.Rect.MakeLTRB(27.5, HB, 380, HB + 12), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, HB), skia.Point(0, HB + 9)], [0x3814110A, 0x0014110A]))); c.drawRect(skia.Rect.MakeLTRB(28, 163.5, 380, HB), paint(CREAM)); c.restore()
    w = put(s, '32', L, 196, font(30, 96, 800), INK, hang=.5); put(s, 'countries', L + w + 7, 196, font(20, 112.5, 800), INK); c.drawPath(rrect(374, 400, 3.6, 280, 1.8), paint(INK, .38)); top_bar(s); end6(s, '05b-more-than-twenty.png')
if __name__ == '__main__': {'a': day_one, 'b': many}[sys.argv[1]]()

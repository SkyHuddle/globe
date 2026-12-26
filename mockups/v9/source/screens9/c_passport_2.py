"""Idea 2, The number made of your stickers: the 19 is spelled by the 19 stickers, shown as a poster in the share preview."""
from c_passport_common import *
PX, PY, PW, PH = 42, 112, 318, 565                        # a 9:16 story
ONE = [('mexico', 35, 88, -8), ('france', 82, 58, 4), ('iceland', 80, 116, -4), ('spain', 83, 175, 4), ('canada', 79, 233, -4), ('colombia', 83, 291, 4), ('portugal', 80, 349, -4)]
NINE = [('japan', 214, 56, -5), ('brazil', 264, 80, 5), ('greece', 281, 138, -4), ('costa_rica', 283, 198, 5), ('peru', 226, 212, -5), ('morocco', 170, 197, 5), ('germany', 148, 139, -5), ('united_kingdom', 162, 78, 4),
        ('united_states', 280, 258, -4), ('bahamas', 268, 312, 5), ('italy', 225, 343, -5), ('netherlands', 166, 353, 4)]
def poster(c, s, bg=COL['EU']):
    c.drawRect(skia.Rect.MakeXYWH(0, 0, PW, PH), paint(bg)); assert len({q[0] for q in ONE + NINE}) == 19
    for k, x, y, t in sorted(ONE + NINE, key=lambda q: (q[0] == 'mexico', -q[2])): stick(c, k, x, y + 2, 63, t)
if __name__ == '__main__':
    s = Screen(bg=GROUND); c = s.c; f = rrect(PX, PY, PW, PH, 22); shadow(s, f, dy=14, blur=20, alpha=.7)
    c.save(); c.clipPath(f, True); c.translate(PX, PY); poster(c, s); c.restore(); WORDS.clear()
    c.save(); c.translate(PX, PY)
    put(s, 'countries', 20, 472, size_to('countries', PW - 40, 112.5, 800), INK, hang=.5)
    put(s, 'Skyler', 21, 518, font(19, 112.5, 800), INK); put(s, '2014 to 2026', 21, 540, font(14, 105, 700), INK)
    c.drawCircle(PW - 40, 521, 20, paint(COVER)); globe4(s, PW - 40, 521, 17.5, COVER, 1.1); c.restore()
    ratio('poster', INK, COL['EU'])
    s.changed(); pill(s, 16, 60, 40, 40, ''); p = paint(WHITE, stroke=2.4); [c.drawLine(36 - 6, 80 - 6 * q, 36 + 6, 80 + 6 * q, p) for q in (1, -1)]
    put(s, 'Share', 201, 80 + 18 * CAP / 2, font(18, 110, 750), WHITE, 'c')
    sw = [COL['NA'], COL['SA'], COL['EU'], COL['AF'], COL['AS'], CREAM]; g = 46; x0 = 201 - g * 2.5                # poster colour
    for i, q in enumerate(sw):
        c.drawCircle(x0 + g * i, 714, 14, paint(q))
        if i == 2: c.drawCircle(x0 + g * i, 714, 18.5, paint(WHITE, stroke=2.4))
    pill(s, 42, 760, 112, 54, 'Save', None, WHITE, 17); pill(s, 164, 760, 196, 54, 'Share poster', WHITE, INK, 17); end(s, '02-made-of-stickers.png')

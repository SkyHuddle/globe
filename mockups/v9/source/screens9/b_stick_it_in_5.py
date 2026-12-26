"""5 of 5: the two awkward cases, each a full screen (05a, 05b), and both together on one screen (05)."""
from b_stick_it_in_common import *
from PIL import Image, ImageDraw, ImageFont
def day_one():
    s = page(19); wall(s.c, load('wall'), ('australia',)); tray(s, hole=False, sticker=False); c = s.c; keys = [i[0] for i in load('wall') if i[0] != 'australia']
    for n, k in enumerate(sorted(keys)):                      # the sheet they came on: nineteen empty cuts
        r, q = divmod(n, 7); w = 17 / math.sqrt(max(K.body(k).toarray()[..., 3].mean() / 255 * 2.25, .1)); c.save(); c.translate(38 + q * 21.5 + (10.5 if r == 2 else 0), 773 + r * 25); c.rotate((-6, 5, -3)[n % 3]); p = outline(k, w); c.drawPath(p, paint(0xFFFCFDFE)); c.drawPath(p, paint(0xFF9FACBA, stroke=1)); c.restore()
    f = font(16, 104, 750); put(s, 'We stuck these', 196, 778, f, INK); put(s, 'in for you.', 196, 798, f, INK); put(s, 'Hold one to move it.', 196, 821, font(14, 100, 600), 0xFF4A5058); top_bar(s); end5(s, '05a-day-one.png', True)
def many():
    s = page(); c = s.c; c.save(); c.clipPath(rrect(18, 119, 362, 623, (4, 14, 14, 4)), True); c.clipRect(skia.Rect.MakeLTRB(0, 207, 402, 800)); wall(c, load('scroll')); c.restore(); c.save(); c.clipPath(rrect(18, 119, 362, 623, (4, 14, 14, 4)), True)
    HB = 207; c.drawRect(skia.Rect.MakeLTRB(27.5, HB, 380, HB + 12), skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, HB), skia.Point(0, HB + 9)], [0x3814110A, 0x0014110A])))
    c.drawRect(skia.Rect.MakeLTRB(28, 163.5, 380, HB), paint(CREAM)); c.restore()
    f = font(30, 96, 800); w = put(s, '32', L, 196, f, INK, hang=.5); put(s, 'countries', L + w + 7, 196, font(20, 112.5, 800), INK)
    c.drawPath(rrect(374.2, 335, 3.6, 150, 1.8), paint(INK, .38)); top_bar(s); end5(s, '05b-thirty-two-countries.png')
def both():
    """The two, side by side at under half size, for one look."""
    B = Image.new('RGB', (1206, 2622), '#1C1C1E'); d = ImageDraw.Draw(B); w, h = 555, 1207
    for i, (f, a, b) in enumerate((('05a-day-one.png', 'Nineteen at once', 'Already laid out for you'), ('05b-thirty-two-countries.png', 'Thirty-two countries', 'The same page, now it scrolls'))):
        x = 32 + i * (w + 32); im = Image.open(OUT5 + f).convert('RGB').resize((w, h), Image.LANCZOS); m = Image.new('L', (w * 2, h * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), 150, fill=255); B.paste(im, (x, 600), m.resize((w, h), Image.LANCZOS))
        for t, y, z, wt, col in ((a, 1850, 42, 'SemiBold', '#F2F2F5'), (b, 1908, 36, 'Regular', '#A6A6AE')): d.text((x + w / 2, y), t, font=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-%s.otf' % wt, z), fill=col, anchor='ma')
    B.save(OUT5 + '05-awkward-cases.png')
if __name__ == '__main__': day_one(); many(); both()

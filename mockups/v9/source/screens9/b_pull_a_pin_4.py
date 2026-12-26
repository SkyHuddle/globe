"""Pull a pin 4, filled: Australia pink, 20 / 23 / 165, Sydney added with Undo, the new sticker looking out of the passport."""
from b_pull_a_pin_common import *


def main():
    g, lit = aus(('AUS',)); s = screen(lit, g); tokyo(s); x, y, _ = at(s, *SYDNEY); marker(s, x, y); s.changed()
    counts(s, (20, 23, 165), (PINK, T.WHITE, T.WHITE)); wheel_button(s); toast(s, 'Sydney added')
    sheet(s, 'rest', title='', subtitle=None, passport=False)
    text(s, 'Your Australia sticker', 28, 811, size=18, tracking_em=-.005, **BIG); text(s, 'is waiting in your passport', 28, 832, size=16, weight='medium', color=nav.SECOND, **MONA)
    im = australia_sticker(); z = 50; w = z * 1.4; s.c.save(); s.c.translate(290, 787); s.c.rotate(9)
    s.c.drawImageRect(im, skia.Rect.MakeXYWH(-w / 2, -w / 2, w, w), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); s.c.restore(); s.changed()
    passport_button(s, 288, 814, 50); save(s, OUT + '04-filled.png')


if __name__ == '__main__': main()

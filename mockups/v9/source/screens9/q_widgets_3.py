"""Widgets 3: every design on one sheet, 1.75 times its size, dark on the left and light on the right."""
from q_widgets_common import *
Z, CW, H_ = 1.75, 760, 1052


def side(s, x0, mode):
    c = s.c; a = WHITE if mode == 'dark' else INK; q = T.rgba(a, .74); x = x0 + (CW - 344 * Z) / 2
    c.save(); c.clipRect(skia.Rect.MakeXYWH(x0, 0, CW, H_)); c.drawRect(skia.Rect.MakeXYWH(x0, 0, CW, H_), paint(0xFF25272D if mode == 'dark' else 0xFFDDE5EC)); c.restore()
    text(s, 'Dark' if mode == 'dark' else 'Light', x, 82, size=34, color=a, tracking_em=-.018, **XB)
    def at(xx, yy, f, *k): c.save(); c.translate(xx, yy); c.scale(Z, Z); f(s, 0, 0, *k); c.restore(); s.changed()
    y = 116; at(x, y, number, mode); at(x + 182 * Z, y, newest, mode)
    lab = lambda t, xx, yy: text(s, t, xx, yy, size=16, width='normal', weight='medium', color=q)
    y += 162 * Z + 30; lab('Small: the count', x, y); lab('Small: your newest sticker', x + 182 * Z, y); y += 32
    at(x, y, globe, mode); y += 162 * Z + 30; lab('Medium: the globe and the counts', x, y); y += 32
    h = 72 * Z + 44; p = rrect(x, y, 344 * Z, h, 34); c.drawPath(p, paint(shader=linear(x, y, x + 600, y + h, [0xFF1E3A66, 0xFF3C4E74, 0xFF5A4A62] if mode == 'dark' else [0xFFC9DAEC, 0xFFEFE6DA, 0xFFF5DCC6]))); s.changed()
    w = (72 + 16 + 160) * Z; xx = x + (344 * Z - w) / 2; at(xx, y + 22, lock_round, a); at(xx + 88 * Z, y + 22, lock_rect, a); lab('Lock Screen: one colour, as the system asks', x, y + h + 30)


if __name__ == '__main__':
    s = Screen(CW * 2, H_, 2); side(s, 0, 'dark'); side(s, CW, 'light'); print(s.save(OUT + '03-widget-sheet.png'))

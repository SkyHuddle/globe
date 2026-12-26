"""First launch 1 (tabs version), Where's home?: one question, one field, nothing coloured in yet.  python3 t_first_launch_1.py"""
from t_first_launch_common import *
from c_add_3 import keyboard

CAMERA = dict(cx=603, cy=576, radius=390, lat0=18, lon0=-62, roll_deg=14)


def main():
    s = Screen(); g, px = globe(CAMERA, ()); blit(s, px); fade(s, 258, 322, 0, 1); s.c.drawRect(skia.Rect.MakeLTRB(0, 321.6, 402, 874), paint(T.BLACK)); s.changed()
    text(s, 'Skip', 382, 90, size=17, weight='semibold', align='right', color=QUIET)
    text(s, 'Where’s home?', 201, 334, size=43, tracking_em=-.025, align='center', **BIG)
    text(s, 'Your home state and country fill in first.', 201, 361, size=16, weight='medium', width='normal', align='center', color=QUIET)
    c = s.c; y = 378; c.drawPath(rrect(16, y, 370, 58, 18), paint(TILE)); c.drawPath(rrect(17, y + 1, 368, 56, 17), paint(T.WHITE, stroke=2))
    st = dict(size=26, tracking_em=-.015, **BIG); icon(s, 'house', 42, y + 29, 25, T.WHITE, weight='fill'); w = measure('Chi', **st)
    text(s, 'Chi', 64, y + 38.2, optical=False, **st); text(s, 'cago', 64 + w, y + 38.2, optical=False, color=QUIET, **st); c.drawPath(capsule(64 + w - 1, y + 14, 2.4, 30), paint(T.WHITE))
    c.drawCircle(360, y + 29, 11, paint(0xFF8C9099)); q = paint(TILE, stroke=2.4); [c.drawLine(360 - 3.8, y + 29 - d, 360 + 3.8, y + 29 + d, q) for d in (3.8, -3.8)]
    y += 58 + 8; c.drawPath(rrect(16, y, 370, 50, 15), paint(TILE, .92))          # the one return will take
    for i, (a, b) in enumerate((('Chicago', 'Illinois, United States'), ('Chihuahua', 'Mexico'))):
        n = text(s, a, 64, y + 31.8, size=19, **BIG); text(s, b, 64 + n + 9, y + 31.8, size=16, width='normal', weight='medium', color=QUIET); y += 52
        if not i: icon(s, 'arrow-elbow-down-left', 361, y - 27, 19, T.WHITE)
    s.changed(); keyboard(s); finish(s, '01-wheres-home.png')


if __name__ == '__main__': main()

"""First launch 1 (v7), Where's home?: one question, one field, nothing coloured in yet.  python3 w_first_launch_1.py"""
from w_first_launch_common import *

CAMERA = dict(cx=603, cy=537, radius=351, lat0=18, lon0=-62, roll_deg=14)      # y 62 to 296: the whole ball, 20 clear above the question


def main():
    s = Screen(); g, px = globe(CAMERA, ()); show(s, px)
    w = wide('Skip', 'caption', True) + 32; glass(s, RIGHT - w, 62, w, 44); nav._seen(s, 'Skip', RIGHT - w + 16, 78, w - 32, 12, WHITE); put(s, 'Skip', RIGHT - w / 2, 89.4, 'caption', WHITE, 'center', strong=True)
    put(s, 'Where’s home?', 201, 342, 'title', align='center')
    put(s, 'Your map starts there. You can change it later.', 201, 367, 'caption', TEXT_2, 'center')
    field(s, MARGIN, 386, CONTENT_W, 'Chi', 'cago', lead='house'); y = 438
    for i, (a, b) in enumerate((('Chicago', 'Illinois, United States'), ('Chihuahua', 'Mexico'))):
        s.c.drawPath(rrect(MARGIN, y, CONTENT_W, 50, RADIUS.tile), paint(0xFF3A3E47 if not i else 0xFF1B1D22)); s.changed()
        icon(s, 'map-pin', 40, y + 25, 18, WHITE if not i else DIM, weight='fill'); r = dict(size=17, width='semiexpanded', weight='regular', tracking_em=-.006)
        n = put(s, a[:3], 60, y + 31.1, 'body', strong=True); n += text(s, a[3:], 60 + n, y + 31.1, color=WHITE, optical=False, **r)
        put(s, b, 60 + n + 10, y + 30.7, 'caption', TEXT_2)
        if not i: icon(s, 'arrow-elbow-down-left', 364, y + 25, 18, WHITE, weight='bold')
        y += 56
    s.changed(); keyboard(s, 'go'); done(s, '01-wheres-home.png')


if __name__ == '__main__': main()

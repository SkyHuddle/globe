"""Widgets 2: a plain Lock Screen, the two one-colour widgets under the clock."""
from q_widgets_common import *
from q_widgets_1 import wallpaper
if __name__ == '__main__':
    s = Screen(); wallpaper(s, ((0, 0xFF1E3A66), (.42, 0xFF44618C), (.74, 0xFFB88A83), (1, 0xFFE8B07E)))
    text(s, 'Friday, December 25', 201, 116, size=21, weight='semibold', color=WHITE, align='center')
    text(s, '9:41', 202.2, 206, size=104, weight='semibold', color=WHITE, align='center', tracking_em=-.02)
    w = 72 + 16 + 160; x = 201 - w / 2; lock_round(s, x, 234); lock_rect(s, x + 88, 234)
    for cx, ic in ((71, 'flashlight'), (331, 'camera')): s.c.drawCircle(cx, 794, 25, paint(0xFF1B2230, .42)); s.changed(); icon(s, ic, cx, 794, 24, WHITE, weight='fill')
    status_bar(s, time=' '); home_indicator(s); s.changed(); print(s.save(OUT + '02-lock-screen.png'))

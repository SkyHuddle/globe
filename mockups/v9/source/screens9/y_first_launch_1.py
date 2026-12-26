"""First launch 1, Where's home?: a smaller ball with air under the Dynamic Island, the shared field, plain result rows."""
from y_first_launch_common import *
from w_first_launch_1 import CAMERA

if __name__ == '__main__':
    s = Screen(); g, px = globe(CAMERA, ()); small_ball(s, px, .88, 201, 184, (201, 179), 117)
    w = wide('Skip', 'caption', True) + 32; glass(s, RIGHT - w, 62, w, 44); nav._seen(s, 'Skip', RIGHT - w + 16, 78, w - 32, 12, WHITE); put(s, 'Skip', RIGHT - w / 2, 89.4, 'caption', WHITE, 'center', strong=True)
    put(s, 'Where’s home?', 201, 346, 'title', align='center')
    put(s, 'Your map starts there. You can change it later.', 201, 371, 'caption', TEXT_2, 'center')
    search_field(s, MARGIN, 389, CONTENT_W, 'Chi', active=True, ghost='cago', icon_name='house'); y = 440
    for i, (a, b) in enumerate((('Chicago', 'Illinois, United States'), ('Chihuahua', 'Mexico'))):
        if i: hairline(s, MARGIN + 44, RIGHT, y)
        icon(s, 'map-pin', MARGIN + 24, y + 27, 19, WHITE if not i else DIM, weight='fill'); x = MARGIN + 44
        n = put(s, a[:3], x, y + 33.1, 'body', strong=True); n += put(s, a[3:], x + n, y + 33.1, 'body'); put(s, b, x + n + 10, y + 32.7, 'caption', TEXT_2)
        if not i: icon(s, 'arrow-elbow-down-left', RIGHT - 22, y + 27, 18, WHITE, weight='bold')
        y += 54
    s.changed(); keyboard(s, 'go'); done(s, '01-wheres-home.png')

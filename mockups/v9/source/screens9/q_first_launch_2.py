"""First launch 2, home lands: the ball has come closer to home; one country, one state, one city; the wall has just come to rest under it."""
from q_first_launch_common import *

CAM = dict(cx=603, cy=1368, radius=954, lat0=20, lon0=-93, roll_deg=0)
Y = WALL_Y + 3 * ROW                                     # three rows fewer than the wall, on the same grid

def clear(s, x, y, w, h=18, pad=5):
    """No border line runs behind a name on the map: under the word the same land without its lines, with a soft edge."""
    bare = QG.seen(QG.picture(CAM, (), (), land=QG.NEAR['land'], ground=QG.LOOK['ground'], borders=0., coast=0.)[1]); a = s.snapshot()[..., :3].astype(np.float32)
    yy, xx = (np.mgrid[0:2622, 0:1206] + .5) / 3; d = np.hypot(np.maximum(np.maximum(x - xx, xx - x - w), 0), np.maximum(np.maximum(y - h + 4 - yy, yy - y - 2), 0)); m = np.clip(1.4 - d / pad, 0, 1)[..., None]
    s.blit(np.clip(a + (bare - a) * m + .5, 0, 255).astype(np.uint8), 0, 0); s.changed()


if __name__ == '__main__':
    s = Screen(); g, px = globe(CAM, ('USA',), ('IL',)); show(s, px); land(s, g, mask(g, 'IL', True), NA, lift=.16, hills=(.98, 1.05), glow=.5, wide_=1.6)
    x, y = (float(v) / 3 for v in g.project(41.88, -87.63)[:2]); clear(s, x + 17, y - 13, wide('Chicago', 'body', True)); pin(s, g, 41.88, -87.63, 30); halo_text(s, 'Chicago', x + 17, y - 13, 17, width='semiexpanded', weight='bold')
    sink(s, 424, 522); cover(s, 521.6, 874); tally(s, 1, 1, 1); back(s)
    ask(s, 'Where have you been?', '1 of 2', Y - (WALL_Y - ASK_Y)); wall(s, Y, FIRST30, {'United States'}); foot(s, 'Next: US states', 'caret-right'); done(s, '02-home-lands.png')

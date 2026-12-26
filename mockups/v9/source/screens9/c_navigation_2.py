"""Navigation 2, One sheet: Places lives in a sheet that rests low and pulls up; passport and add ride on it.
python3 screens/c_navigation_2.py [rest|half]"""
from c_navigation_common import *
from kit import nav
from screens import r4_01_grouping_far as far
from screens.r3_01_map import counts, marker
import vinyl
import numpy as np
from passport.util import CONT
from v3_06_places import COL

REST, HALF = 762, 452
# last trip there, from passport/data.py's returns and first dates
ROWS = [('PER', 'peru', 'Peru', 'November 2026'), ('MAR', 'morocco', 'Morocco', 'October 2026'), ('GBR', 'united_kingdom', 'United Kingdom', 'July 2026'),
        ('BRA', 'brazil', 'Brazil', 'May 2026'), ('MEX', 'mexico', 'Mexico', 'March 2026')]


def sticker(key, z):
    f = f'{SCRATCH}vinyl_{key}_{z}.png'
    if not os.path.exists(f):
        q = 6; n = int(z * 1.3 * q); u = skia.Surface(n, n); c = u.getCanvas(); c.clear(0); c.scale(q, q); vinyl.draw(c, key, n / q / 2, n / q / 2, z); u.makeImageSnapshot().save(f, skia.kPNG)
    return skia.Image.open(f)

def put_sticker(s, key, cx, cy, z):
    im = sticker(key, z); w = z * 1.3
    s.c.drawImageRect(im, skia.Rect.MakeXYWH(cx - w / 2, cy - w / 2, w, w), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), paint()); s.changed()


def header(s, top, sub):
    """Title on the left, the passport and the plus on the right: the same row at every height."""
    cy = top + 51
    text(s, 'Places', 28, cy + 4, size=28, width='semiexpanded', weight='bold', tracking_em=-.012)
    nav._seen(s, 'sub', 28, cy + 12, 150, 12, nav.SECOND); text(s, sub, 28, cy + 24, size=15, weight='medium', color=nav.SECOND, **MONA)
    mini(s, 288, cy + 1, 50)
    s.c.drawCircle(350, cy + 1, 25, paint(T.WHITE, .17)); plus(s, 350, cy + 1, 9.6, 3.1)


def small_globe():
    """The camera steps back as the sheet comes up, so the whole visited world stays in view above it."""
    g = Globe(1206, 2622, cx=603, cy=148 * 3 + 640, radius=640, lat0=33, lon0=-52, roll_deg=18); s = Screen()
    s.blit(g.render([k for k, *_ in COUNTRIES], STATES), 0, 0); pts = []
    for c in cities():
        x, y, vis, z = g.project(c['lat'], c['lon']); x /= 3; y /= 3
        if vis and z > .1 and 8 < x < 394 and 165 < y < HALF - 8: pts.append((x, y, c['name']))
    G = sorted(far.cluster(pts, 30), key=lambda k: far.place(k)[1])
    for k in G:
        x, y = far.place(k)
        marker(s, x, y) if len(k) == 1 else far.badge(s, x, y, len(k))
    s.changed(); counts(s); return s


def main(state='rest'):
    if state == 'rest':
        s = map_scene(); nav.glass_sheet(s, REST); header(s, REST, 'Last trip: Peru'); return finish(s, '02-one-sheet.png')
    s = small_globe(); nav.glass_sheet(s, HALF); header(s, HALF, 'Latest first')
    n = {}
    for c in cities(): n[c['country']] = n.get(c['country'], 0) + 1
    glass = s.snapshot().copy(); y = HALF + 98; h = 80; c = s.c; c.save(); c.clipPath(rrect(8, HALF, 386, 866 - HALF, 54), True)
    for iso, key, name, when in ROWS:
        c.drawPath(rrect(16, y, 370, h, 26), paint(COL[CONT[iso]])); s.changed()
        put_sticker(s, key, 62, y + h / 2, 69)
        text(s, name, 112, y + 36, size=24, width='semiexpanded', weight='bold', color=INK, tracking_em=-.01)
        text(s, f'{n[iso]} cities', 112, y + 58, size=15, weight='semibold', color=INK, **MONA)
        text(s, when, 366, y + 58, size=15, weight='semibold', color=INK, align='right', **MONA); y += h + 8
    c.restore(); a = s.snapshot(); y0, y1 = 826 * 3, 866 * 3; k = np.clip(np.arange(y1 - y0) / 78, 0, 1)[:, None, None]; k = k * k * (3 - 2 * k)
    a[y0:y1, :, :3] = (a[y0:y1, :, :3] * (1 - k) + glass[y0:y1, :, :3] * k + .5).astype(np.uint8); s.changed()
    finish(s, '02b-one-sheet-half.png')

if __name__ == '__main__': main(*sys.argv[1:])

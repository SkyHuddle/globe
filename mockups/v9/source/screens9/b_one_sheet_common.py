"""One sheet: what its five screens share beyond b_common: cached stickers, country bars, the board's paths."""
from b_common import *
import vinyl
from passport.util import CONT
from v3_06_places import COL
OUT = '/mnt/project-files/mockups/v5/one-sheet/'; SCRATCH = '/home/user/v2/out/v5/one-sheet/'
SOFT = dict(width='normal')


def vinyl_png(key, z):
    f = f'{SCRATCH}vinyl_{key}_{z}.png'
    if not os.path.exists(f):
        q = 6; n = int(z * 1.3 * q); u = skia.Surface(n, n); c = u.getCanvas(); c.clear(0); c.scale(q, q); vinyl.draw(c, key, n / q / 2, n / q / 2, z); u.makeImageSnapshot().save(f, skia.kPNG)
    return skia.Image.open(f)


def put_sticker(s, key, cx, cy, z):
    w = z * 1.3; s.c.drawImageRect(vinyl_png(key, z), skia.Rect.MakeXYWH(cx - w / 2, cy - w / 2, w, w), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), paint()); s.changed()


def count(iso): return sum(c['country'] == iso for c in cities())


def bar(s, y, h, iso, key, name, when, body=None):
    """A country in its continent's colour. body: the card's full height when the country is open."""
    s.c.drawPath(rrect(BAR_X, y, BAR_W, body or h, 26), paint(COL[CONT[iso]])); s.changed(); put_sticker(s, key, 66, y + h / 2, h - 12); m = y + h / 2
    text(s, name, 118, m - 3, size=24, width='semiexpanded', weight='bold', color=INK, tracking_em=-.01)
    text(s, f'{count(iso)} cities', 118, m + 21, size=15, weight='semibold', color=INK, **SOFT)
    text(s, when, 366, m + 21, size=15, weight='semibold', color=INK, align='right', **SOFT)

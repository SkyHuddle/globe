"""Place page: one cafe table across the years.
cd /home/user/v2 && python3 screens/s04_place.py [out.png] [device: prints|sliver|none]"""
import sys; sys.path.insert(0, '/home/user/v2')
import numpy as np
from scipy import ndimage as ndi
from kit import *
from kit.photo import cover

PH = '/home/user/v2/assets/photos2/cafe-%s.png'
LINE = 806
ZOOM = 1.10                                        # frames out the lamp and lifts the table clear of the words
X0, X1, PAD = T.MARGIN, T.W - T.MARGIN, .012
PW, PH_ = 48, 64                                   # the standing prints, true 3:4


def smooth(a, n=9, eps=7e-4):
    """Guided filter: takes the render's blotchy noise off walls and tiles, keeps edges."""
    w = np.array([.3, .59, .11], np.float32); g = a @ w
    box = lambda v: ndi.uniform_filter(v, (n, n) + (0,) * (v.ndim - 2), mode='nearest')
    m = box(g); var = box(g * g) - m * m
    c = (box(g[..., None] * a) - m[..., None] * box(a)) / (var + eps)[..., None]; b = box(a) - c * m[..., None]
    return np.clip(box(c) * g[..., None] + box(b), 0, 1)


def small(src):
    """A print: the same table, cropped alike; a touch of lift and crispness so it reads at 48 pt."""
    a = cover(src, PW, PH_, (.53, .49), 1.55).astype(np.float32) / 255
    a = a + .5 * (a - ndi.gaussian_filter(a, (1.2, 1.2, 0))); a = np.clip(a, 0, 1) ** .9
    return (np.clip(a + .2 * a * (1 - a) * (2 * a - 1) * 2, 0, 1) * 255 + .5).astype(np.uint8)


def grade(a):
    """Darkroom work on the hero: a mild contrast curve, the window burned a little, the table top dodged,
    so that the table is what the eye finds first."""
    a = smooth(a.astype(np.float32) / 255); H, W = a.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / 3
    g = lambda cx, cy, rx, ry: np.exp(-(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2))[..., None]
    a = a + .16 * a * (1 - a) * (2 * a - 1) * 2                       # contrast
    k = 1 - .17 * g(330, 180, 150, 190) + .14 * g(212, 420, 135, 58)
    a = a * k
    knee = .86; hi = a > knee                                         # roll off, no clipping
    a[hi] = knee + (1 - knee) * np.tanh((a[hi] - knee) / (1 - knee)) * .97
    return (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)


def main(out='/mnt/project-files/mockups/v2/04-place.png', device='prints'):
    s = Screen()
    draw_photo(s, grade(cover(PH % '2025-12-24', 402, 874, (.5, 1), ZOOM)), 0, 0, 402, 874, radius=0,
               finish=dict(grain=.008, vignette=.12, soften=.5))
    if device == 'sliver':
        draw_photo(s, PH % '2023-05-06', 0, 0, 13, 874, radius=0, focus=(.98, .5))
    lift = 82 if device == 'prints' else 0
    scrim(s, 0, 0, 402, 150, .56, 0)
    scrim(s, 0, 470 - lift, 402, 404 + lift, 0, .74)

    y = 766 - lift + (16 if device == 'prints' else 0)
    rows = [('Pastelaria Aurora', y - 118, 34, T.TEXT), ('date', y - 92, 17, T.TEXT), ('note', y - 56, 20, T.TEXT),
            ('sentence', y, 15, T.TEXT_2P)]
    for n, b, z, col in rows:
        h = z * .95 + (26 if n == 'note' else 0)
        print(f'{n:18s} {contrast_ratio(s, 16, b - z * .75, 350, h, col):.1f}')
    print(f'time line labels   {contrast_ratio(s, 16, LINE - 6, 370, 26, T.TEXT_2):.1f}')
    print(f'status L {contrast_ratio(s, 40, 24, 70, 17):.1f}  R {contrast_ratio(s, 290, 24, 85, 17):.1f}')

    w = text(s, 'Pastelaria Aurora', 16, y - 118, size=34, width='normal', weight='semibold', tracking_em=-.01)
    icon(s, 'heart', 16 + w + 17, y - 129, 17, T.WHITE, weight='fill')
    text(s, 'December 24, 2025, 4:10 PM', 16, y - 92, size=17, width='condensed', weight='medium')
    paragraph(s, 'Corner table by the window. Two warm custard tarts each, cinnamon on top.', 16, y - 56, 366, size=20,
              max_lines=3, lead=26)
    text(s, 'Four visits since September 2019.', 16, y, size=15, color=T.TEXT_2P)

    if device == 'prints':
        import datetime as dt
        ds = [dt.date(*v[0]) for v in sample.CAFE_VISITS]; span = (ds[-1] - ds[0]).days
        xs = [X0 + (X1 - X0) * (PAD + (1 - 2 * PAD) * (d - ds[0]).days / span) for d in ds]
        top = LINE - 15 - PH_
        for f, x in (('2019-09-14', xs[0] - 4.5), ('2023-05-06', xs[1] - PW / 2), ('2025-12-22', xs[3] - 4 - PW + .5)):
            draw_photo(s, small(PH % f), x, top, PW, PH_, radius=2, finish=False)
    visit_line(s, sample.CAFE_VISITS, y=LINE)
    glass_button(s, 'caret-left', 38); glass_button(s, 'dots-three', 364)
    status_bar(s); home_indicator(s)
    print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])

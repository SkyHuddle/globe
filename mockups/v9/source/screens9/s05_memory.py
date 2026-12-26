"""05-memory: "one year ago today", opened. One photograph, one minute.
cd /home/user/v2 && python3 screens/s05_memory.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
import numpy as np
from scipy import ndimage as ndi
from kit import *
from kit.photo import load_photo

PHOTO = '/home/user/v2/assets/photos2/viewpoint-dusk.png'
FINAL = '/mnt/project-files/mockups/v2/05-memory.png'
D = T.LISBON_DEC_DUSK
DAY = [h for h, _ in sample.MEMORY_DAY]                 # 10:20, 1:05, 4:10, 5:42, 8:15


def groomed(a, y1=1000, small=1500):
    """The rendered pine has needles floating free of its crown. Paint those out with the sky around them."""
    a = a.copy(); r = a[:y1]; L = r @ np.array([.3, .59, .11], np.float32)
    sky = ndi.percentile_filter(ndi.zoom(L, .125, order=1), 85, 25)
    sky = ndi.zoom(sky, (L.shape[0] / sky.shape[0], L.shape[1] / sky.shape[1]), order=1)
    lab, n = ndi.label(ndi.gaussian_filter(L, .8) < sky * .80)
    size = np.bincount(lab.ravel()); loose = (lab > 0) & (size[lab] < small)
    hole = ndi.binary_dilation(loose, iterations=5) & ~ndi.binary_dilation((lab > 0) & ~loose, iterations=2)
    ok = (~hole & (ndi.binary_dilation(lab > 0, iterations=4) == 0)).astype(np.float32)
    w = ndi.gaussian_filter(ok, 14)
    fill = np.dstack([ndi.gaussian_filter(r[..., c] * ok, 14) / np.maximum(w, 1e-4) for c in range(3)])
    g = r - np.dstack([ndi.gaussian_filter(r[..., c], 3) for c in range(3)])       # reuse the sky's own grain
    g = np.tile(g[:600, :300], (2, 5, 1))[:y1, :r.shape[1]]
    m = (ndi.gaussian_filter(hole.astype(np.float32), 1.0) * (w > .02))[..., None]
    a[:y1] = r * (1 - m) + (fill + g * (np.abs(g) < .06)) * m
    return a


def exposed(lift):
    """A touch more exposure in the sky only: the horizon must outshine the white type. The parapet stays as dark as it was."""
    a = groomed(load_photo(PHOTO).astype(np.float32) / 255)
    k = np.clip((a @ np.array([.3, .59, .11], np.float32) - .22) / .45, 0, 1); k = k * k * (3 - 2 * k)
    return np.clip(a * (1 + lift * k)[..., None], 0, 1)


def main(out=FINAL, weight='medium', zoom=1.0, focus=(.5, .5), cluster=False, hours=False, y=(698, 733, 757), lift=.24):
    s = Screen()
    draw_photo(s, exposed(lift), 0, 0, T.W, T.H, radius=0, focus=focus, zoom=zoom, finish=False)   # the file is already finished

    y1, y2, y3 = y
    say = lambda n, *a: print(f'{n:<16}{contrast_ratio(s, *a):5.1f}:1')
    say('5:42 PM', 16, y1 - 41, 175, 42); say('place', 16, y2 - 16, 200, 21)
    say('one year ago', 16, y3 - 12, 140, 16, T.TEXT_2P); say('line labels', 16, 811, 370, 15, T.TEXT_2P)
    say('status bar', 40, 24, 330, 18); say('orange mark', 285, 792, 12, 20, T.ACCENT)

    text(s, '5:42 PM', T.MARGIN, y1, size=56, width='condensed', weight=weight, tracking_em=-.01)
    text(s, 'Miradouro da Graça', T.MARGIN, y2, size=20, width='normal', weight='medium')
    text(s, 'One year ago today', T.MARGIN, y3, size=15, color=T.TEXT_2P)

    t = lambda h: t_hour(h, DAY[0], DAY[-1])
    ticks = [(t(h), 12, hour_color(h, D)) for h in DAY]
    if cluster:                                          # the 14 photos, one hairline each
        ticks += [(t(17.7 + m / 60), 5, hour_color(17.7, D)) for m in np.linspace(-26, 26, 14)]
    time_line(s, 806, ticks=ticks, labels=[(0, '10:20 AM'), (1, '8:15 PM')], mark=t(17.7),
              graduations=[t(h) for h in range(11, 21)] if hours else ())

    glass_button(s, 'x', 38)
    status_bar(s); home_indicator(s)
    s.save(out); return s


if __name__ == '__main__':
    main(*sys.argv[1:])

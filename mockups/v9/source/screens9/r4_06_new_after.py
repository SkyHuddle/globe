"""Round 4, the payoff, a moment after: Australia fills with Oceania pink, the count ticks up.  python3 /home/user/v2/screens9/r4_06_new_after.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
import numpy as np
import skia
from scipy import ndimage as ndi
from kit import *
from kit import nav
from kit.text import measure
from scenes.globe4b import Globe, STATES, _rings
from screens.r4_05_new_before import CAMERA, VISITED, counts, markers, chrome

OUT = '/home/user/v2/out/v9/v3/round4/06-new-country-after.png'
PINK = T.rgba(skia.ColorSetRGB(0xFF, 0x7A, 0xB8), 1)


def glow(g, px):
    """Light on the coast: a tight bright band, a wide pink one spilling onto the sea, a faint one inside."""
    x0, y0, x1, y1 = g._ground()['box']; A = g._cover(g._path(_rings('AUS')))
    edge = g._cover(g._path([p for p in _rings('AUS') if len(p[0]) > 60]), 5.0)
    tight = np.clip(ndi.gaussian_filter(edge, 5) * 1.7, 0, 1); wide = np.clip(ndi.gaussian_filter(A, 26) * 1.5, 0, 1) * (1 - A) + ndi.gaussian_filter(edge, 16) * 1.1 * A
    f = px[y0:y1, x0:x1].astype(np.float32) / 255
    for a, col, k in ((wide, (1, .50, .74), .80), (tight, (1, .86, .94), .72)):
        f = 1 - (1 - f) * (1 - np.clip(a, 0, 1)[..., None] * k * np.array(col, np.float32))
    out = px.copy(); out[y0:y1, x0:x1] = np.clip(f * 255 + .5, 0, 255).astype(np.uint8); return out


def main(out=OUT):
    g = Globe(1206, 2622, **CAMERA); s = Screen(); s.blit(glow(g, g.render(VISITED + ['AUS'], STATES)), 0, 0)
    markers(s, g)
    a, b = 'Australia is your 20th country', 'First time in Oceania'
    w = measure(a, size=15, weight='semibold') + 48; y = 131; nav.dark_glass(s, 201 - w / 2, y, w, 54, tint=.5)
    text(s, a, 201, y + 23, size=15, weight='semibold', align='center'); text(s, b, 201, y + 41.5, size=13, weight='medium', color=T.rgba(T.WHITE, .78), align='center')
    counts(s, [('20', 'countries', PINK), ('23', 'states', T.WHITE), ('165', 'cities', T.WHITE)])
    chrome(s); print(s.save(out))


if __name__ == '__main__': main(*sys.argv[1:])

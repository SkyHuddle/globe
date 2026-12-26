"""Map tab, final pass: w_map_tab_common plus the two repairs its screens share: markers seated on their own country, and a clean lift."""
from w_map_tab_common import *
from b_common import _rings, _vec, HEIGHT, marker
import m_tiles as MT


def country_mask(g, iso, big=0):
    """Where a country lies on the globe picture, 0..1, full screen."""
    P = [p for p in _rings(iso) if len(p[0]) > 3 and np.ptp(_vec(p[0][:, 1], p[0][:, 0]) @ g.r) * g.R > big]
    x0, y0, x1, y1 = g._ground()['box']; m = np.zeros((2622, 1206), np.float32); m[y0:y1, x0:x1] = g._cover(g._path(P)); return m


def seated(names, reach=7.0, inland=1.6):
    """_markers, with one more rule: a marker's tip stands on its own country. A tip that falls in the sea (a harbour town, a small island) moves
    to the nearest land of that country, never more than `reach` points."""
    def go(s, how, skip=None):
        g = s.globe; M, P = {}, []
        for c in cities():
            if c['country'] == skip or c['name'] not in names: continue
            x, y, vis, z = g.project(c['lat'], c['lon']); x = float(x) / 3; y = float(y) / 3
            if not vis or z <= .06 or not (-10 < x < 412 and 100 < y < 880): continue
            if c['country'] not in M: M[c['country']] = next((m for m in (country_mask(g, c['country'], b) for b in (24, 16, 9, 0)) if m.any()))      # islands too small to see do not count
            m = M[c['country']]; r = int(reach * 3) + 6; a, b = int(round(y * 3)), int(round(x * 3)); w = m[max(0, a - r):a + r, max(0, b - r):b + r] > .5
            deep = ndi.distance_transform_edt(w) >= inland * 3; w = deep if deep.any() else w
            if w.any():
                yy, xx = np.nonzero(w); d = np.hypot(yy + max(0, a - r) - y * 3, xx + max(0, b - r) - x * 3); k = d.argmin()
                if .5 * 3 < d[k] <= reach * 3: print(f'   {c["name"]} moved {d[k] / 3:.1f} pt'); x, y = (xx[k] + max(0, b - r)) / 3, (yy[k] + max(0, a - r)) / 3
            P.append((x, y))
        for x, y in sorted(P, key=lambda p: p[1]): marker(s, x, y, HEIGHT)
        s.changed()
    return go


def seat(names): b_common.NAMES = names; b_common._markers = seated(names); return names

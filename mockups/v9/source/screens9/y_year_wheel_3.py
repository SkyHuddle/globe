"""3 Mid-way: 13 May 2023. The Netherlands is in, Germany is most of the way in from Berlin, Greece is still to come."""
from y_year_wheel_common import *
from scenes.globe4b import _rings
CAM = dict(cx=603, cy=456 + 2150, radius=2150, lat0=9, lon0=9.5, roll_deg=0)
Y, NEWEST, PIN, REACH, RING = 2023, 'DEU', 'Berlin', 150, 150       # RING px = 100 pt across
yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32)


def front(x, y, reach, seed=3):
    an = np.arctan2(yy - y, xx - x)
    return reach * (1 + .06 * np.sin(an * 3 + seed) + .04 * np.sin(an * 5 + 1.3) + .02 * np.sin(an * 11)) - np.hypot(xx - x, yy - y)


def mask(g, iso, width=None):
    path = g._path(_rings(iso)); x0, y0 = g._ground()['box'][:2]; path.offset(float(x0), float(y0)); a = np.zeros((2622, 1206), np.uint8)
    f = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(1206, 2622), a, 1206); q = skia.Paint(AntiAlias=True)
    if width: q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(width); q.setStrokeJoin(skia.Paint.kRound_Join)
    f.getCanvas().drawPath(path, q); f.flushAndSubmit(); del f; return a[..., None].astype(np.float32) / 255


def main():
    done_ = [k for k in ORDER if YEAR[k] < Y] + ['NLD']; st = states_by(Y)
    g, before = planet(CAM, done_, st); _, after = planet(CAM, done_ + [NEWEST], st)
    # this moment counts everything to the end of 2022, the places of the Portugal trip of 4 May, the Netherlands, and Berlin
    cs = cities_by(Y - 1) + [c for c in CITIES if c['first_year'] == Y and (c['country'] in ('PRT', 'NLD') or c['name'] == PIN)]
    n = [totals(Y - 1)[0] + 2, len(st), len(cs)]; assert n == [15, 23, 132]
    c = next(c for c in CITIES if c['name'] == PIN); x, y, *_ = g.project(c['lat'], c['lon'])
    land, edge = mask(g, NEWEST), mask(g, NEWEST, 3.6); d = front(x, y, REACH)[..., None]; r = np.hypot(xx - x, yy - y)[..., None]
    a, b = before.astype(np.float32), after.astype(np.float32); inside = np.clip(d / 1.5 + .5, 0, 1)
    img = a.copy()                                                  # nothing else is dimmed: every country keeps its colour
    img = img * (1 - land * .62) + np.float32([255, 226, 150]) * land * .62                                   # the whole country takes a first, pale tint at once (pale, not darker: a dark yellow turns brown)
    wet = b + (np.float32([255, 197, 61]) - b) * .7; k = np.exp(-np.clip(d, 0, None) / 30) * .45; wet = wet + (np.float32([255, 240, 190]) - wet) * k
    img = img * (1 - land * inside) + wet * land * inside
    img += (255 - img) * edge * .95
    img += (255 - img) * np.exp(-((r - RING) / 2.2) ** 2) * .65 * (1 - land * .8)     # one ring, quieter where it crosses the country itself
    s = Screen(); s.blit(sink(np.clip(img + .5, 0, 255).astype(np.uint8), 545, 594), 0, 0); space(s)
    pins(s, g, cs, big=PIN); counts_row(s, n); wheel(s, YEARS.index(Y), slots(), level=.5)
    names(s, [(NAME[k], v) for k, v in zip(new_in(Y), (1, 1, 0))], over=f'New in {Y}'); play(s, on=True); closer(s); done(s, '03-a-year-filling.png')
if __name__ == '__main__': main()

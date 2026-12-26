"""3 Mid-way: May 2023. The Netherlands is in, Germany is filling from Berlin, Greece is still to come."""
from b_year_wheel_common import *
from scenes.globe4b import _rings
CAM = dict(cx=603, cy=456 + 2150, radius=2150, lat0=9, lon0=9.5, roll_deg=0)
Y, NEWEST, PIN = 2023, 'DEU', 'Berlin'


def fill_from(before, after, x, y, reach, seed=3):
    """Colour spreading out of a pin: before outside, after inside, a bright wet edge between. px."""
    yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); d = np.hypot(xx - x, yy - y); an = np.arctan2(yy - y, xx - x)
    e = reach * (1 + .07 * np.sin(an * 3 + seed) + .045 * np.sin(an * 5 + 1.3) + .02 * np.sin(an * 11)); m = np.clip((e - d) / 1.5 + .5, 0, 1)[..., None]
    a, b = before.astype(np.float32), after.astype(np.float32); own = np.clip((np.abs(b - a).sum(-1, keepdims=True) - 12) / 40, 0, 1)
    out = a * (1 - m) + b * m; rim = (np.exp(-((d - e + 5.5) / 4.2) ** 2)[..., None] * .95) * own
    return np.clip(out + (255 - out) * rim + .5, 0, 255).astype(np.uint8)


def outline(g, iso, px, x, y, reach):
    """The border still waiting for colour: a thin white line, so you can see how far it has to go."""
    path = g._path(_rings(iso)); x0, y0 = g._ground()['box'][:2]; path.offset(float(x0), float(y0)); a = np.zeros((2622, 1206), np.uint8)
    f = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(1206, 2622), a, 1206); f.getCanvas().drawPath(path, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=4.2, StrokeJoin=skia.Paint.kRound_Join)); f.flushAndSubmit(); del f
    yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); k = a[..., None] / 255 * np.clip((np.hypot(xx - x, yy - y) - reach * .9) / 20, 0, 1)[..., None] * .8
    return (px * (1 - k) + 255 * k + .5).astype(np.uint8)


def main():
    done = [k for k in ORDER if YEAR[k] < Y] + ['NLD']; st = states_by(Y)
    g, before = planet(CAM, done, st); _, after = planet(CAM, done + [NEWEST], st)
    # what this moment (13 May 2023) can count: everything to the end of 2022, the places of the Portugal trip of 4 May, the Netherlands, and Berlin
    cs = cities_by(Y - 1) + [c for c in CITIES if c['first_year'] == Y and (c['country'] in ('PRT', 'NLD') or c['name'] == PIN)]
    n = [totals(Y - 1)[0] + 2, len(st), len(cs)]; print('counts', n)
    c = next(c for c in CITIES if c['name'] == PIN); x, y, *_ = g.project(c['lat'], c['lon'])
    s = Screen(); s.blit(sink(outline(g, NEWEST, fill_from(before, after, x, y, 158), x, y, 158), 500, 636), 0, 0)
    pins(s, g, cs, big=PIN); counts(s, n); wheel(s, YEARS.index(Y), slots(), landed=1.5)
    names(s, [(NAME[k], CONT[k], v) for k, v in zip(new_in(Y), (1, .5, 0))]); play(s, on=True); ends(s); save(s, '03-a-year-filling.png')
if __name__ == '__main__': main()

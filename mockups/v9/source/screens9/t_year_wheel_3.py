"""3 Mid-way: May 2023. The Netherlands is in, Germany is half filled from Berlin, Greece is still to come."""
from t_year_wheel_common import *
from scenes.globe4b import _rings
CAM = dict(cx=603, cy=456 + 2150, radius=2150, lat0=9, lon0=9.5, roll_deg=0)
Y, NEWEST, PIN, REACH = 2023, 'DEU', 'Berlin', 112
yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32)


def front(x, y, reach, seed=3):
    """How far each pixel is inside the spreading colour, px; its edge is a little uneven, like ink."""
    an = np.arctan2(yy - y, xx - x)
    return reach * (1 + .07 * np.sin(an * 3 + seed) + .045 * np.sin(an * 5 + 1.3) + .02 * np.sin(an * 11)) - np.hypot(xx - x, yy - y)


def mask(g, iso, width=None):
    path = g._path(_rings(iso)); x0, y0 = g._ground()['box'][:2]; path.offset(float(x0), float(y0)); a = np.zeros((2622, 1206), np.uint8)
    f = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(1206, 2622), a, 1206); q = skia.Paint(AntiAlias=True)
    if width: q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(width); q.setStrokeJoin(skia.Paint.kRound_Join)
    f.getCanvas().drawPath(path, q); f.flushAndSubmit(); del f; return a[..., None].astype(np.float32) / 255


def main():
    done = [k for k in ORDER if YEAR[k] < Y] + ['NLD']; st = states_by(Y)
    g, before = planet(CAM, done, st); _, after = planet(CAM, done + [NEWEST], st)
    # what this moment (13 May 2023) can count: everything to the end of 2022, the places of the Portugal trip of 4 May, the Netherlands, and Berlin
    cs = cities_by(Y - 1) + [c for c in CITIES if c['first_year'] == Y and (c['country'] in ('PRT', 'NLD') or c['name'] == PIN)]
    n = [totals(Y - 1)[0] + 2, len(st), len(cs)]; print('counts', n)
    c = next(c for c in CITIES if c['name'] == PIN); x, y, *_ = g.project(c['lat'], c['lon'])
    land, edge = mask(g, NEWEST), mask(g, NEWEST, 5.4); d = front(x, y, REACH)[..., None]; r = np.hypot(xx - x, yy - y)[..., None]
    a, b = before.astype(np.float32), after.astype(np.float32); inside = np.clip(d / 1.5 + .5, 0, 1)
    # 1 the rest of the globe steps back a little while a country lands
    img = a * (.87 + .13 * land)
    # 2 fresh colour: Europe's own sunflower, lighter while it is wet, lightest at the edge that is moving
    wet = b + (np.float32([255, 214, 92]) - b) * .62; k = np.exp(-np.clip(d, 0, None) / 26) * .55; wet = wet + (np.float32([255, 244, 206]) - wet) * k
    img = img * (1 - land * inside) + wet * land * inside
    # 3 the moving edge, and the whole border, drawn in white: you see how far it has to go
    rim = np.exp(-((d - 1) / 3.6) ** 2) * land; img += (255 - img) * rim; img += (255 - img) * edge
    # 4 one thin ring running ahead of it, out from the pin
    ring = np.exp(-((r - 214) / 2.3) ** 2) * .85 + np.exp(-((r - 262) / 1.9) ** 2) * .38; img += (255 - img) * ring
    s = Screen(); s.blit(sink(np.clip(img + .5, 0, 255).astype(np.uint8), 500, 636), 0, 0)
    pins(s, g, cs, big=PIN); counts(s, n); wheel(s, YEARS.index(Y), slots(), landed=1.5)
    names(s, [(NAME[k], CONT[k], v) for k, v in zip(new_in(Y), (1, .5, 0))]); play(s, on=True); ends(s); save(s, '03-a-year-filling.png')
if __name__ == '__main__': main()

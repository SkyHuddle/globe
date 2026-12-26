"""Navigation 03, the city: python3 screens/nav03_city.py [out.png]   (city frame: out/s03/city3.png + .pkl, reused, moved up)"""
import sys, pickle; sys.path.insert(0, "/home/user/v2")
import numpy as np, skia
from kit import *
from kit import nav
from scenes.city2 import CityScene, get_plan
O = "/home/user/v2/out/nav/c/"; CITY = "/home/user/v2/out/s03/city3"
OUT = "/mnt/project-files/mockups/v2/navigation/nav-03-city.png"
P2, P1 = "/home/user/v2/assets/photos2/", "/home/user/v2/v1src/assets/photos/lisbon-"
UP, TOP, ROW = 129, 474, 60          # the city moves up by UP pt; the sheet starts at TOP
NOW = 0xFFFF9230
ROWS = [("Pastelaria Aurora", "Four visits since 2019", P2 + "cafe-2025-12-24.png", (.5, .5)),
        ("Miradouro da Graça", "One year ago today", P2 + "viewpoint-dusk.png", (.5, .42)),
        ("Castelo de São Jorge", "Two visits, 2019 and 2023", P1 + "castle-view.png", (.5, .5)),
        ("Museu Nacional do Azulejo", "An afternoon in 2023", P1 + "tiles.png", (.5, .5)),
        ("Praça do Comércio", "Three visits since 2019", P1 + "river-arch.png", (.5, .5)),
        ("Taberna do Largo", "Lunch in 2025", P1 + "lunch-table.png", (.5, .5))]


def pins():
    p = pickle.load(open(CITY + ".pkl", "rb"))
    sc = CityScene(None, get_plan(), p["cam"], p["W"], p["H"], dict(lights=p["lights"], params=p["args"]))
    return lambda n: (sc.pin(n)[0] / 3, sc.pin(n)[1] / 3 - UP)


def selected(s, x, y, name):
    """the chosen light: a thin white ring round it, its name set on the map beside it"""
    c = s.c; r = 12
    shade(s, x + r + 8 + 68, y - 21, 84, 15, .62)
    c.drawCircle(x, y, r, paint(T.rgba(0xFF000000, .55), stroke=3.4))
    c.drawCircle(x, y, r, paint(T.WHITE, stroke=1.6))
    tx, ty = x + r + 7, y - 15
    print(name, "on the map", round(float(contrast_ratio(s, tx, ty - 13, 146, 17)), 1))
    text(s, name, tx, ty, size=17, weight="semibold")


def main(out=OUT):
    s = Screen(); s.c.clear(0xFF000000)
    s.c.drawImageRect(skia.Image.open(CITY + ".png"), skia.Rect.MakeXYWH(0, -UP, 402, 874), skia.SamplingOptions(), None)
    scrim(s, 0, 0, 402, 104, 1, 0); scrim(s, 0, 560, 402, 170, 0, 1); s.c.drawRect(skia.Rect.MakeLTRB(0, 729, 402, 874), paint(T.BLACK)); s.changed()
    pin = pins()
    for r in ROWS:
        try: print(r[0], [round(v) for v in pin(r[0])])
        except Exception as e: print(r[0], "no pin", e)
    selected(s, *pin(ROWS[0][0]), ROWS[0][0])
    end = nav.path_capsule(s, ["World", "Portugal", "Lisbon"]); left = nav.years_capsule(s); print("path ends", round(end), "years starts", round(left))
    x, y, w, h = nav.glass_sheet(s, TOP, "Lisbon", "38 places across three trips")
    y = nav.sheet_section(s, x, y + 17, "Places"); bare = s.snapshot().copy()
    for i, (name, sub, ph, f) in enumerate(ROWS):
        if y > 866: break
        now = sub == "One year ago today"
        nxt = nav.sheet_row(s, x, y, w, name, ("\u2003" if now else "") + sub, thumb=ph, selected=i == 0, h=ROW, focus=f)
        if now: s.c.drawCircle(x + 57 + 3.6, y + ROW / 2 + 11.4, 3.3, paint(NOW)); s.changed()
        y = nxt
    # the list runs on under the sheet's bottom edge: it dissolves into the glass there
    a = s.snapshot(); H = a.shape[0]; yy = (np.arange(H) + .5) / 3
    k = np.clip((yy - 845) / 7.5, 0, 1); k = (k * k * (3 - 2 * k))[:, None, None]
    a[int(842 * 3):, :, :3] = (a * (1 - k) + bare * k)[int(842 * 3):, :, :3].astype(np.uint8); s.changed()
    status_bar(s); home_indicator(s); nav.report(); s.save(out)
    im = skia.Image.open(out); im.resize(603, 1311, skia.SamplingOptions(skia.CubicResampler.Mitchell())).save(O + "small.png", skia.kPNG)
    q = lambda n, X, Y, W, HH: im.makeSubset(skia.IRect.MakeXYWH(X, Y, W, HH)).save(O + n, skia.kPNG)
    q("top.png", 0, 160, 1206, 560); q("light.png", 200, 1080, 1006, 520); q("rows.png", 0, 1420, 1206, 1202); print(out)


if __name__ == "__main__": main(*sys.argv[1:])

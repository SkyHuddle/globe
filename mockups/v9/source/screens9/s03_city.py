"""Screen 03, the city: python3 screens/s03_city.py [out.png]   (the relit city comes from screens/s03_city_render.py, cached in out/s03/)"""
import os, sys, math, pickle; sys.path.insert(0, "/home/user/v2")
import skia
from kit import *
from kit.text import text_path
from scenes.city2 import CityScene, get_plan
O = "/home/user/v2/out/s03/"; CITY = "city3"
DUSK = T.LISBON_DEC_DUSK
OUT = "/mnt/project-files/mockups/v2/03-city.png"


def word(s, sc, name="Lisbon", px=(585, 540), width_m=640., rot=10., stretch=1.42, a=.42):
    """the city's name printed flat on the river, as on a map"""
    p = text_path(name, 0, 0, size=400, width="expanded", weight="medium", tracking_em=.035); b = p.computeTightBounds()
    x, y = sc.unproject(*px); d = width_m * b.height() / b.width() * stretch; c = s.c
    c.save(); c.scale(1 / 3, 1 / 3); c.concat(sc.ground_matrix(x, y, width_m, d, rot, b.width(), b.height())); c.translate(-b.left(), -b.top())
    c.drawPath(p, paint(T.rgba(0xFFEBEBF5, a))); c.restore()


def leader(s, x, y0, y1):
    s.c.drawRect(skia.Rect.MakeLTRB(x - 1 / 3, y0, x + 1 / 3, y1), paint(T.rgba(T.WHITE, .75)))


def compass(s, sc, cx=364, cy=84):
    """the map is turned (the river, south, is at the top), so the compass shows, as Apple's does. The needle points to true north in this view."""
    (x0, y0), (x1, y1) = sc.project(132, 40, 0), sc.project(132, -60, 0); an = math.degrees(math.atan2(x1 - x0, -(y1 - y0)))
    glass_capsule(s, cx - 22, cy - 22, 44, 44); c = s.c; r = math.radians(an); ux, uy = math.sin(r), -math.cos(r)
    text(s, "N", cx + ux * -3.2, cy + uy * -3.2 + 4.7, size=13, weight="semibold", align="center")
    c.save(); c.translate(cx + ux * 10.5, cy + uy * 10.5); c.rotate(an); p = skia.Path(); p.moveTo(-3.8, 2.6); p.lineTo(0, -3.8); p.lineTo(3.8, 2.6); p.close(); c.drawPath(p, paint(T.WHITE))
    c.restore(); return an


def trips_line(s, y=806):
    """one tick per day of each trip, days 4.4 pt apart so that a trip can be seen; the distance between trips is to scale. Height: photos that day."""
    x0, x1 = 16, 386; W = x1 - x0; step = 4.4 / W
    trips = [("2019", (2019, 9, 11), [(5, 14), (8, 11), (12, 9.5), (9, 17), (6, 13)]), ("2023", (2023, 5, 4), [(6, 13), (10, 18), (12, 10), (7, 15)]),
             ("2025", (2025, 12, 20), [(4, 20), (8, 12), (11, 14.7), (7, 17.6), (14, 16.2), (6, 11)])]
    a, b = trips[0][1], trips[-1][1]; room = 1 - 5 * step; ticks, labels = [], []
    for name, d, days in trips:
        t0 = t_date(d, a, b) * room
        ticks += [(t0 + i * step, h, hour_color(hr, DUSK) if d[0] == 2025 else hour_color(hr)) for i, (h, hr) in enumerate(days)]
        labels.append((name, t0 + (len(days) - 1) / 2 * step))
    mark = room + 4 * step; labels = [(t if n != "2025" else mark, n) for n, t in labels]
    time_line(s, y=y, x0=x0, x1=x1, ticks=ticks, labels=labels, mark=mark)


def main(out=OUT, city=CITY):
    if not os.path.exists(O + city + ".pkl"): from screens import s03_city_render; s03_city_render.main(city)
    P = pickle.load(open(O + city + ".pkl", "rb")); sc = CityScene(None, get_plan(), P["cam"], P["W"], P["H"], dict(lights=P["lights"], params=P["args"]))
    s = Screen(); s.c.drawImageRect(skia.Image.open(O + city + ".png"), skia.Rect.MakeWH(402, 874), skia.SamplingOptions(), None)
    scrim(s, 0, 0, 402, 60, 1, 0)                                           # the far bank ends in plain black
    word(s, sc)
    lx, ly = (v / 3 for v in sc.pin("Pastelaria Aurora")); lx = round(lx * 3) / 3
    # the print: its left edge, the leader, the light and the caption share one vertical
    w, h = 150, 200; x, y = lx - 1 / 3, ly - 24 - h
    shade(s, x + w * .5, y + h + 5, w * .60, 17, .80); shade(s, x + w * .5, y + h + 1, w * .53, 6, .75)
    draw_photo(s, "/home/user/v2/assets/photos2/cafe-2025-12-24.png", x, y, w, h, radius=3, focus=(.5, .5))
    leader(s, lx, y + h, ly - 3)
    tx, ty = lx, ly + 67
    print("name", contrast_ratio(s, tx, ty - 18, 190, 24), "visits", contrast_ratio(s, tx, ty + 9, 140, 18, T.TEXT_2P), "years", contrast_ratio(s, 16, 811, 370, 14, T.TEXT_2))
    text(s, "Pastelaria Aurora", tx, ty, size=22, width="normal", weight="semibold")
    text(s, "Four visits since 2019", tx, ty + 23, size=15, color=T.TEXT_2P)
    trips_line(s)
    glass_button(s, "caret-left", 38); print("north at", round(compass(s, sc)), "deg clockwise from up")
    status_bar(s); home_indicator(s); s.save(out)
    im = skia.Image.open(out); im.resize(603, 1311, skia.SamplingOptions(skia.CubicResampler.Mitchell())).save(O + "small.png", skia.kPNG); print(out)


if __name__ == "__main__": main(*sys.argv[1:])

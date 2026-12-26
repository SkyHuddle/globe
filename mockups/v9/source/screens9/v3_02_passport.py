"""Version 3, screen 2: Passport, the counts. python3 /home/user/v2/screens9/v3_02_passport.py [out.png] [states] [stamps]
states: coral | coral-white | paper | dark; stamps: fill | line | paper  (the defaults are the chosen ones; the rest were tried)."""
import sys, math; sys.path.insert(0, '/home/user/v2')
import numpy as np, skia
from kit import *
from kit import nav
from passport.util import font, ink_bounds, NAMES, CONT, CAP, country_shape, date, rng, new_mask, mask_arr, press_ink, dev_scale, ndi
from passport.stamps import frame_path, _draw_clean, HALF
from passport.states import TILES
from passport.data import STATES, ORDER, VISITS

COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF)
BANDS = ['NA', 'SA', 'EU', 'AF', 'AS']                    # the continents, top to bottom
INK, GROUND, WHITE = 0xFF14110A, 0xFF0B0C0E, 0xFFFFFFFF
RATIO = []

def lum(c):
    f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    r, g, b = (f(((c >> k) & 255) / 255) for k in (16, 8, 0)); return .2126 * r + .7152 * g + .0722 * b
def ratio(what, a, b):
    x, y = sorted((lum(a), lum(b))); RATIO.append(f'{what} {(y + .05) / (x + .05):.1f}')

def put(s, t, x, y, f, col, align='l'):
    """One line hung on its ink. Returns the ink width."""
    b = ink_bounds(t, f); x -= {'l': b.left(), 'r': b.right(), 'c': (b.left() + b.right()) / 2}[align]
    s.c.drawString(t, x, y, f, paint(col)); return b.width()

def countries(s, h=15.5, top=62, foot=11):
    """19 rows, one per country, coloured by continent; the bands are therefore true proportions. Bleeds off the top."""
    c = s.c; bottom = top + 19 * h + foot; y = top
    c.save(); c.clipPath(rrect(0, -60, 402, bottom + 60, 30), True)
    for k, q in enumerate(BANDS):
        L = [i for i in ORDER if CONT[i] == q]; y0 = 0 if k == 0 else y; y1 = bottom if k == 4 else y + len(L) * h
        c.drawRect(skia.Rect.MakeLTRB(0, round(y0 * 3) / 3, 402, round(y1 * 3) / 3), paint(COL[q]))
        for i in L: put(s, NAMES[i], 290, y + h / 2 + 4.4, font(12.5, 100, 650), INK); y += h
        ratio('names on ' + q, INK, COL[q])
    c.restore()
    put(s, '19', 23, 245, font(247, 98, 800), INK)
    put(s, 'countries', 24, 295, font(49.5, 112.5, 750), INK)
    put(s, '164 cities on 5 of 7 continents', 24, 319, font(16, 100, 650), INK)
    return bottom

def us_states(s, y, look='coral', t=29.6, th=26.8, g=2.8):
    c = s.c; x = 24; H = 8 * th + 7 * g + 42       # tiles a little wider than tall, 24 to 378
    bg, on, ont, off, head = dict(coral=(COL['NA'], INK, WHITE, INK, INK), white=(COL['NA'], 0xFFFFF4EE, INK, INK, INK),
        paper=(0xFFDCE3E4, COL['NA'], INK, 0xFF4A555B, INK), dark=(0xFF17191C, COL['NA'], INK, 0xFFA9ACB0, WHITE))[look]
    c.drawPath(rrect(8, y, 386, H, 28), paint(bg)); top = y + 23
    ratio('states headline', head, bg); ratio('visited code', ont, on); ratio('unvisited code', off, bg)
    for code, (i, j) in TILES.items():
        if code == 'AK': i, j = 0, 6                       # Alaska beside Hawaii, as inset maps do: frees the corner for the count
        X, Y = x + i * (t + g), top + j * (th + g); v = code in STATES
        if v: c.drawPath(rrect(X, Y, t, th, 5), paint(on))
        else: c.drawPath(rrect(X + .5, Y + .5, t - 1, th - 1, 4.5), paint(off, .30, stroke=1))
        f = font(12.5, 95, 750 if v else 550); put(s, code, X + t / 2, Y + th / 2 + 12.5 * CAP / 2, f, ont if v else off, 'c')
    b = top + 2 * th + g - 7.5
    nw = put(s, '23', x, b, font(76, 107.5, 800), head)
    put(s, 'states', x + nw + 11, b, font(38, 112.5, 750), head); put(s, 'of 50', x + nw + 12, b - 41.5, font(18, 105, 650), head)
    return y + H

def stamp(s, cx, cy, iso, scale=1.0, look='fill', rot=None):
    """The country stamp of stamps.py, unchanged in shape, map, dates and wear, in its continent's colour."""
    v = VISITS[iso]; cont = CONT[iso]; col = COL[cont]; r = rng(v['visit_id']); rot = r.uniform(-5, 5) if rot is None else rot
    k = dev_scale(s.c); ks = k * scale; hw, hh = HALF[cont]; n = int(math.ceil(2 * (math.hypot(hw, hh) + 10) * ks / 2)) * 2
    def layer():
        a, c = new_mask(n, n, ks); c.translate(n / ks / 2, n / ks / 2); c.rotate(rot); return a, c
    (a, c), (a2, c2), (a3, c3) = layer(), layer(), layer()
    _draw_clean(c, c2, c3, cont, NAMES[iso], country_shape(iso, v['places']), v['places'], date(v['first_date']), v['arrival_hour'], None)
    cov = np.maximum(mask_arr(a), mask_arr(a2)); d = 1 - press_ink(cov, (0, 0, 0), k * min(scale, 1.5), r)[..., 0]
    if look == 'fill':
        s.c.save(); s.c.translate(cx, cy); s.c.rotate(rot); s.c.scale(scale, scale)
        s.c.drawPath(frame_path(cont, -5.5), paint(col)); s.c.restore()
    ink = INK if look != 'line' else col
    if look == 'paper': ink = T.mix(col, 0xFF000000, .25)
    ratio('stamp ' + iso, ink, col if look == 'fill' else GROUND if look == 'line' else 0xFFDCE3E4)
    im = np.empty(d.shape + (4,), np.uint8); im[..., :3] = [(ink >> q) & 255 for q in (16, 8, 0)]; im[..., 3] = np.clip(d * 255 + .5, 0, 255)
    s.c.drawImageRect(skia.Image.fromarray(im, colorType=skia.kRGBA_8888_ColorType), skia.Rect.MakeXYWH(cx - n / k / 2, cy - n / k / 2, n / k, n / k),
                      skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())

def controls(s):
    try:
        from kit.nav3 import tab_bar3, add_button
        tab_bar3(s, 2); add_button(s); return 'kit/nav3.py'
    except ImportError:
        x, y, w, h = 21, 791, 266, 62; nav.dark_glass(s, x, y, w, h)
        s.c.drawPath(capsule(x + 4 + 86 * 2, y + 4, 86, h - 8), paint(WHITE, .17)); s.changed()
        for i, (label, name, size) in enumerate((('Map', 'globe-hemisphere-west', 26), ('Places', 'map-pin', 26), ('Passport', 'passport', 25.5))):
            cx = x + 4 + 86 * (i + .5); col = WHITE if i == 2 else nav.SOFT; nav._seen(s, label, cx - 24, y + 41, 48, 11, col)
            icon(s, name, cx, y + 24.2, size, col, weight='fill'); text(s, label, cx, y + 49.4, size=10, weight='semibold', color=col, align='center', tracking_em=.006)
        body = nav.BODY; nav.BODY = np.array([1.0, .80, .27], np.float32)            # the same glass, tinted sunflower
        try: nav.dark_glass(s, 319, 791, 62, 62, tint=.86, shadow=.28)
        finally: nav.BODY = body
        nav._seen(s, 'plus', 338, 810, 24, 24, 0xFF1A1300); icon(s, 'plus', 350, 822, 27, 0xFF1A1300); return 'own drawing, geometry of SIMPLE.md'

def main(out='/home/user/v2/out/v9/v3/02-passport.png', states='coral', stamps='fill'):
    s = Screen(bg=GROUND)
    y = us_states(s, countries(s) + 8, states)
    if stamps == 'paper': s.c.drawPath(rrect(8, y + 8, 386, 300, 28), paint(0xFFDCE3E4))
    put(s, 'Stamps', 24, y + 34, font(25, 112.5, 700), WHITE if stamps != 'paper' else INK); ratio('Stamps label', WHITE, GROUND)
    y += 47
    # newest trips first: Peru, Morocco, United Kingdom; next row Iceland, Mexico, Brazil (all 2026). Green, not yellow, under the add button
    for iso, cx, dy in (('PER', 68, 64), ('MAR', 185, 61), ('GBR', 319, 43), ('ISL', 74, 186), ('MEX', 212, 178), ('BRA', 336, 172)):
        stamp(s, cx, y + dy, iso, .92, stamps)
    s.changed(); how = controls(s)
    status_bar(s, dark_content=True); home_indicator(s)
    print('controls:', how); nav.report(); print('contrast:', ', '.join(dict.fromkeys(RATIO))); print(s.save(out))

if __name__ == '__main__':
    main(*sys.argv[1:])

"""Version 3, screen 2, refined: Passport, the counts.
python3 /home/user/v2/screens9/v3_02_passport_refined.py [out.png] [option=value ...]      (the defaults are the chosen ones)
  row stamps|places   what the row under the states is; onblocks: comma list of place stickers stuck on the blocks, '' for none
  land line|solid   how the country is drawn on its stamp;  hair 0..1  alpha of a line between bands"""
import sys, math; sys.path.insert(0, '/home/user/v2')
import numpy as np, skia
import stickers
from kit import *
from kit import nav, nav3
from kit.nav3b import improved_add_button
from passport.util import font, ink_bounds, tw, NAMES, CONT, CAP, country_shape, ring_path, date, fit_font, MONTHS
from passport.stamps import frame_path, fit_map
from passport.states import TILES as TILES51
from passport.data import STATES, ORDER, VISITS

COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF)
BANDS = ['NA', 'SA', 'EU', 'AF', 'AS']                    # the continents, top to bottom
INK, GROUND, WHITE, PALE = 0xFF14110A, 0xFF0B0C0E, 0xFFFFFFFF, 0xFFFFDDD7
TILES = {k: v for k, v in TILES51.items() if k != 'DC'}   # the count says 50 states, so the map has 50 tiles
assert len(TILES) == 50 and len(STATES) == 23 and set(STATES) <= set(TILES) and len(ORDER) == 19
M = 16                                                    # the page margin, for what sits on the dark ground
BX, BW = 8, 386                                           # the colour blocks: 8 pt from each side of the screen, as on Places
LEFT, RIGHT = 24, 378                                     # one left edge and one right edge for everything inside a block
RATIO = []

def lum(c):
    f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    r, g, b = (f(((c >> k) & 255) / 255) for k in (16, 8, 0)); return .2126 * r + .7152 * g + .0722 * b
def ratio(what, a, b):
    x, y = sorted((lum(a), lum(b))); RATIO.append(f'{what} {(y + .05) / (x + .05):.1f}')
def px(v): return round(v * 3) / 3                        # land edges on whole pixels

def put(s, t, x, y, f, col, align='l', hang=0.0):
    """One line hung on its ink; hang lets a round first letter reach past the margin so it looks aligned. Returns the ink width."""
    b = ink_bounds(t, f); x -= {'l': b.left() + hang, 'r': b.right(), 'c': (b.left() + b.right()) / 2}[align]
    s.c.drawString(t, x, y, f, paint(col)); return b.width()

def size_to(t, w, wdth, wght):
    """The font size whose ink is exactly w wide."""
    return font(100 * w / ink_bounds(t, font(100, wdth, wght)).width(), wdth, wght)

# ---------- the poster ----------
TOP, ROW = 58, 16                                         # first row's top; one row per country
def countries(s, hair=0.0):
    """19 equal rows, one per country, coloured by continent, so the bands are true proportions. Coral bleeds up under the clock."""
    c = s.c; bottom = TOP + 19 * ROW; y = TOP; f = font(14, 95, 650)
    nx = RIGHT - max(ink_bounds(n, f).width() for n in map(NAMES.get, ORDER))
    c.save(); c.clipPath(rrect(BX, -60, BW, bottom + 60, 28), True)
    for k, q in enumerate(BANDS):
        L = [i for i in ORDER if CONT[i] == q]; y0 = 0 if k == 0 else y
        c.drawRect(skia.Rect.MakeLTRB(0, y0, 402, y + len(L) * ROW), paint(COL[q]))
        if k and hair: c.drawRect(skia.Rect.MakeXYWH(0, y, 402, 1 / 3), paint(INK, hair))
        for i in L: put(s, NAMES[i], nx, y + ROW / 2 + 14 * CAP / 2, f, INK); y += ROW
        ratio('names on ' + q, INK, COL[q])
    c.restore()
    w = nx - 13 - LEFT                                       # numeral and word share one width, clear of the names
    cap = TOP + (ROW - 14 * CAP) / 2                      # the numeral stands on the cap line of the first name
    f = size_to('19', w, 98, 800); base = px(cap + ink_bounds('1', f).height()); put(s, '19', LEFT, base, f, INK)
    f2 = size_to('countries', w + .8, 112.5, 750); b2 = base + 45.5; put(s, 'countries', LEFT, b2, f2, INK, hang=.8)
    text(s, '164 cities on 5 of 7 continents', LEFT, b2 + 23.5, size=16.5, weight='medium', color=INK)
    print(f'names x {nx:.1f}, numeral {f.getSize():.0f} pt, cap {cap:.1f}, baselines {base:.1f} {b2:.1f} {b2 + 23.5:.1f}, word {f2.getSize():.1f} pt, bottom {bottom}')
    return bottom

# ---------- the states ----------
def us_states(s, y, th=25.67, g=2.667, pad=14):
    c = s.c; x = LEFT; W = RIGHT - LEFT; t = (W - 10 * g) / 11; th = px(th)
    H = 2 * pad + 8 * th + 7 * g; c.drawPath(rrect(BX, y, BW, H, 28), paint(COL['NA'])); top = y + pad
    ratio('states headline', INK, COL['NA']); ratio('visited code', PALE, INK); ratio('unvisited code', INK, COL['NA'])
    for code, (i, j) in TILES.items():
        X0, X1 = px(x + i * (t + g)), px(x + i * (t + g) + t); Y = px(top + j * (th + g)); w = X1 - X0; v = code in STATES
        if v: c.drawPath(rrect(X0, Y, w, th, 5.5), paint(INK))
        else: c.drawPath(rrect(X0 + .5, Y + .5, w - 1, th - 1, 5), paint(INK, .42, stroke=1))
        f = font(13, 95, 750 if v else 600); put(s, code, X0 + w / 2, Y + th / 2 + 13 * CAP / 2, f, PALE if v else INK, 'c')
    # headline: its left edge on the third column, in the open country between Alaska and Vermont, two rows tall
    hx = x + 2 * (t + g); b = px(top + 2 * th + g) - 5; h = b - top - 1
    f = font(h / CAP, 105, 800); nw = put(s, '23', hx, b, f, INK, hang=.6); x2 = hx + nw + 11
    f3 = font(33, 112.5, 750); put(s, 'states', x2, b, f3, INK, hang=.4); put(s, 'of 50', x2, top + 1 + 18 * CAP, font(18, 105, 700), INK, hang=.4)
    return y + H

# ---------- stamps ----------
def words(s, t, x, y, f, col, align='l'): put(s, t, x, y, f, col, align)
def stamp(s, cx, cy, iso, k=1.0, rot=0.0, land='line'):
    """The country stamp: same shapes, colours and outlines as the first pass, cut clean, with one frame and only the words you can read."""
    v = VISITS[iso]; cont = CONT[iso]; col = COL[cont]; shp = country_shape(iso, v['places']); d = date(v['first_date']); c = s.c
    when = f'{MONTHS[d.month - 1][:3]} {d.year}'; nm = NAMES[iso]; keep = frame_path(cont, 7); u = 1 / k; dt = font(13 * u, 95, 650)
    c.save(); c.translate(cx, cy); c.rotate(rot); c.scale(k, k)
    out = frame_path(cont, 0); shadow(s, out, dy=2.5, blur=3.5, alpha=.5)
    c.drawPath(out, paint(col)); c.drawPath(frame_path(cont, 4.2), paint(INK, stroke=1.5))
    if cont == 'EU' and ' ' in nm:
        a, b = nm.split(' ', 1); f = font(17.5, 100, 750); put(s, a, -61, -23, f, INK); put(s, b, -61, -4, f, INK); put(s, when, -61, 37, dt, INK); box = (17, -38, 63, 38)
    elif cont == 'EU': f = fit_font(nm, 118, 29); put(s, nm, -61, 37, f, INK); put(s, when, -61, -26, dt, INK); box = (4, -39, 62, 13)
    elif cont == 'NA': f = fit_font(nm, 90, 26); put(s, nm, -46, 36, f, INK); put(s, when, -46, -25, dt, INK); box = (22, -40, 62, 12)
    elif cont == 'AF': f = fit_font(nm, 92, 25); put(s, nm, 0, 17, f, INK, 'c'); put(s, when, 0, 36, dt, INK, 'c'); box = (-44, -50, 44, -5)
    elif cont == 'AS': f = fit_font(nm, 86, 26); put(s, nm, 0, 20, f, INK, 'c'); put(s, when, 0, 40, dt, INK, 'c'); box = (-42, -48, 42, -2)
    else: f = fit_font(nm, 82, 27); put(s, nm, -41, 32, f, INK); put(s, when, -41, 51, dt, INK); box = (-41, -56, 41, 10)
    q, ox, oy = fit_map(shp, box, keep); p = ring_path(shp[0], q, ox, oy, .8)
    if land == 'solid': c.drawPath(p, paint(INK))
    else:
        pt = paint(INK, stroke=1.25); pt.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p, pt)
    for pl, z in zip(v['places'], shp[1]):
        if pl[2]: c.drawCircle(float(z[0] * q + ox), float(z[1] * q + oy), 1.5 + .75 * math.sqrt(pl[2]), paint(col if land == 'solid' else INK))
    c.restore(); ratio('stamp ' + iso, INK, col)

def edge_fade(s, y0=750, y1=814, a=.94):
    """Scroll edge: what passes under the bar sinks into the ground, eased at both ends."""
    n = 24; cols = [T.rgba(GROUND, a * (lambda t: t * t * (3 - 2 * t))(i / n)) for i in range(n + 1)]
    sh = skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], cols)
    s.c.drawRect(skia.Rect.MakeLTRB(0, y0, 402, 874), skia.Paint(Shader=sh, Dither=True)); s.changed()

ON = dict(kyoto=(234, 347, 70, 7), new_york=(361, 0, 78, -6), chicago=(357.5, 0, 74, 6), lisbon=(383, 232, 78, 6), rio=(384, 190, 74, 8), utah=(352, 0, 78, -6), california=(352, 0, 78, -5))
def main(out='/home/user/v2/out/v9/v3/02-passport.png', row='stamps', onblocks='kyoto,chicago', land='line', hair='0', th='25.67', gap='8'):
    s = Screen(bg=GROUND)
    y = countries(s, float(hair)); y1 = us_states(s, y + float(gap), float(th)); print('states end', y1)
    for key in filter(None, onblocks.split(',')):
        cx, cy, z, r = ON[key]; stickers.draw(s.c, key, cx, cy or y1 - 34, z, tilt_deg=r)
    lab = y1 + 29; put(s, 'Stickers' if row == 'places' else 'Stamps', M, lab, font(25, 112.5, 700), WHITE, hang=.5); ratio('section title', WHITE, GROUND); ratio('status bar', 0xFF000000, COL['NA']); ratio('164 cities line', INK, COL['EU'])
    if row == 'places':
        for i, (key, r) in enumerate((('lisbon', -4), ('reykjavik', 3), ('kyoto', -3), ('marrakech', 4))): stickers.draw(s.c, key, M + 44 + i * 94, lab + 60, 92, tilt_deg=r)
        for i, (key, r) in enumerate((('rio', 4), ('chicago', -3), ('paris', 3), ('new_york', -4))): stickers.draw(s.c, key, M + 44 + i * 94, lab + 162, 92, tilt_deg=r)
    else:
        m = lab + 59
        for iso, cx, dy, k, r in (('ISL', 78, 113, .86, 3), ('MEX', 216, 111, .86, -4), ('JPN', 338, 117, .86, 5),
                                  ('PER', 58, 0, .76, -3), ('MAR', 175, 0, .84, 4), ('GBR', 317, -1, .92, -4)): stamp(s, cx, m + dy, iso, k, r, land)
    edge_fade(s); nav3.tab_bar3(s, 2); improved_add_button(s)
    status_bar(s, dark_content=True); home_indicator(s)
    nav.report(); print('contrast:', ', '.join(dict.fromkeys(RATIO))); print(s.save(out))

if __name__ == '__main__':
    a = sys.argv[1:]; pos = [v for v in a if '=' not in v]; main(*pos, **dict(v.split('=', 1) for v in a if '=' in v))

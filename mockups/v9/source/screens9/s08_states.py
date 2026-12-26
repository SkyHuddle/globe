"""08, the US states page of the passport.  cd /home/user/v2 && python3 screens/s08_states.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
import numpy as np, skia
from scipy import ndimage as ndi
from kit import *
from kit import sample
from passport import util as U
from passport.page import draw_sheet, INK_TEXT
from passport.states import TILES, FIPS
from passport.stamps import _hang, _hour12
from passport.data import STATES, STATE_VISITS
from passport.page import draw_ground
from screens import s07_passport as book     # the same book: its lamp (importing it relights the paper), cover, turned pages, page numeral

FINAL = '/mnt/project-files/mockups/v2/08-states.png'

# First photo in each state. Utah's date and every hour come from passport/data.py; Illinois, Wisconsin and Michigan follow the
# first US visit there. The other dates are invented here, each on a trip in kit/sample.py, in the brief's order of states.
FIRST = dict(IL=(2014,6,14), WI=(2014,6,16), MI=(2014,6,19), IN=(2014,8,9), OH=(2014,8,11), NY=(2014,11,26), NJ=(2014,11,28),
             PA=(2015,7,4), MA=(2015,11,25), FL=(2016,2,13), GA=(2016,5,28), TN=(2016,10,8), LA=(2017,4,1), TX=(2017,11,22),
             CO=(2018,2,18), UT=(2018,10,6), AZ=(2019,3,9), NV=(2019,5,25), CA=(2019,7,20), OR=(2021,7,10), WA=(2021,7,15),
             MN=(2022,9,3), MO=(2024,6,1))
assert set(FIRST) == set(STATES) and U.date(STATE_VISITS['UT']['first_date']).timetuple()[:3] == FIRST['UT']

# ---- the page and its grid (points) ----
PX, PY, PW, PH = 16, 128, 368, 612            # seen closer than screen 07; the cover still clears the screen's edge
M, GAP = 14, 1.8
book.ZX, book.ZY = book.PW / PW, book.PH / PH
TILE = (PW - 2 * M - 10 * GAP) / 11
P = TILE + GAP
GX, GY = PX + M, PY + 50                      # top left of the tile map
col, row = lambda c: GX + c * P, lambda r: GY + r * P
B_COL, B_ROW, B_W, B_H = 1, 9, 8, 7           # the opened state, in the map's own tiles
LEAD = 27                                     # the hairline meets the block at the height of its name
QUIET = (0x46, 0x51, 0x57)


class Even:
    """The hash's random source without the pale patch: at tile size a patch reads as gloss on a button."""
    def __init__(self, r): self.r = r
    def random(self): return .99
    def __getattr__(self, k): return getattr(self.r, k)


def press(c, x, y, w, h, key, hour, draw, rot, jitter=.4, wobble=.09, pressed=.45):
    """A solid block of ink, pressed: the paper shows through whatever draw() cuts. Its edge wanders a fraction of a point."""
    k = U.dev_scale(c); r = U.rng(key); pad = 5; W, H = int((w + 2 * pad) * k), int((h + 2 * pad) * k); s, m = U.new_mask(W, H, k)
    m.translate(pad + w / 2 + r.uniform(-jitter, jitter), pad + h / 2 + r.uniform(-jitter, jitter)); m.rotate(rot); m.translate(-w / 2, -h / 2)
    m.drawRoundRect(skia.Rect.MakeWH(w, h), .7, .7, skia.Paint(AntiAlias=True)); a = U.mask_arr(s)
    n = [ndi.gaussian_filter(r.standard_normal((H, W)), 3.4 * k) for _ in 'xy']; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    a = ndi.map_coordinates(a, [yy + n[0] / n[0].std() * wobble * k, xx + n[1] / n[1].std() * wobble * k], order=1)
    s2, m2 = U.new_mask(W, H, k)                                   # the lettering is cut straight, not wandering
    m2.translate(pad + w / 2, pad + h / 2); m2.rotate(rot); m2.translate(-w / 2, -h / 2); draw(m2, skia.Paint(AntiAlias=True))
    a = a * (1 - U.mask_arr(s2))
    mul = U.press_ink(a, U.ink_for(hour), k, Even(r), strength=r.uniform(.93, 1.0))
    flat = 1 - (ndi.gaussian_filter(a, .16 * k) * .87)[..., None] * (1 - np.array(U.ink_for(hour), np.float32) / np.array(U.PAPER, np.float32))
    U.blit_multiply(c, mul * pressed + flat * (1 - pressed),              # the ink's dark rim, held back: at this size it reads as a bevel
                    round((x - pad) * k) / k, round((y - pad) * k) / k, k)


def tiles(c):
    f, g = U.font(TILE * .46, 95, 750), U.font(TILE * .42, 95, 350); thin = skia.Paint(AntiAlias=True, Color=U.color(QUIET))
    for code, (i, j) in TILES.items():
        if code in STATES:
            press(c, col(i), row(j), TILE, TILE, 'state' + code, STATES[code],
                  lambda m, q: _hang(m, code, TILE / 2, TILE / 2 + f.getSize() * U.CAP / 2, f, q, 'c'), U.rng('rot' + code).uniform(-1.1, 1.1))
        else:
            _hang(c, code, col(i) + TILE / 2, row(j) + TILE / 2 + g.getSize() * U.CAP / 2, g, thin, 'c')


def opened(c, v):
    """The tapped state at the map's own grid: name, first photo, and the places at their true positions."""
    x, y = col(B_COL), row(B_ROW); w, h = B_W * P - GAP, B_H * P - GAP; d = U.date(v['first_date'])
    def cut(m, q):
        f = U.font(36, 120, 700); _hang(m, v['name'], 13, 14 + f.getSize() * U.CAP, f, q)
        g = U.font(15, 80, 620); b = h - 14
        for i, s in enumerate([_hour12(v['arrival_hour']), str(d.year), f'{U.MONTHS[d.month - 1]} {d.day}']): _hang(m, s, 13, b - 18 * i, g, q)
        rings, pts, (sw, sh) = U.state_shape(FIPS[v['code']], v['places']); z = (h - 62) / sh; ox, oy = w - 16 - sw * z / 2, h - 16 - (h - 62) / 2
        m.drawPath(U.ring_path(rings, z, ox, oy, .5), skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.1, StrokeJoin=skia.Paint.kRound_Join))
        t = U.font(11.5, 95, 520)
        lab = {'Salt Lake City': (6, 0, 'l', ['Salt Lake', 'City']), 'Moab': (-7, 0, 'r', ['Moab']), 'Springdale': (6, -3, 'l', ['Springdale']), 'Bryce': (6, -2.5, 'l', ['Bryce'])}
        for (la, lo, n, name), p in zip(v['places'], pts):
            X, Y = float(p[0] * z + ox), float(p[1] * z + oy); m.drawCircle(X, Y, 1.7 + 1.1 * n ** .5, q)
            dx, dy, al, ls = lab[name]
            for i, s in enumerate(ls): _hang(m, s, X + dx, Y + 4.1 + dy + 12.5 * i, t, q, al)
    press(c, x, y, w, h, 'open' + v['code'], v['arrival_hour'], cut, -.4, 0, .08, .85)


def leader(c, v):
    """One printed hairline from the state's tile to its opened block."""
    i, j = TILES[v['code']]; x = col(i) - GAP / 2 - 5
    p = skia.Path(); p.moveTo(col(i) + .6, row(j) + TILE - .4); p.lineTo(x, row(j) + TILE + 5.5); p.lineTo(x, row(B_ROW) + LEAD); p.lineTo(col(B_COL)+1, row(B_ROW) + LEAD)
    c.drawPath(p, skia.Paint(AntiAlias=True, Color=U.color(U.ink_for(v['arrival_hour'])), Style=skia.Paint.kStroke_Style, StrokeWidth=.8, StrokeJoin=skia.Paint.kMiter_Join))


def main(out=FINAL):
    s = Screen(); c = s.c; ut = STATE_VISITS['UT']
    draw_ground(c, -40, PY, PX + PW + 48, PH + 8); book.cover(s, PX, PY, PW, PH)
    draw_sheet(c, PX, PY, PW, PH, 'USA', ground=False, lines=False); book.turned(s, PX, PY, PH)
    f = U.font(26, 104, 560); _hang(c, f'{len(STATES)} of 50 states', col(1), row(1) + TILE / 2 + TILE * .42 * U.CAP / 2, f, skia.Paint(AntiAlias=True, Color=U.color(INK_TEXT)))
    book.perforate(c, 7, PX + PW - 29, PY + 18)
    leader(c, ut); tiles(c); opened(c, ut)
    t = lambda d: t_date(d, sample.LIFE0, sample.LIFE1)
    ticks, sep, last = [], 7 / 3 / (T.W - 2 * T.MARGIN), 2          # states first seen days apart still show one tick each
    for k in sorted((k for k in FIRST if k != 'UT'), key=FIRST.get, reverse=True):
        last = min(t(FIRST[k]), last - sep); ticks.append((last, 6, T.rgba(T.WHITE, .62)))       # short and neutral, as on 07
    time_line(s, y=806, ticks=ticks, labels=sample.year_labels(),
              graduations=sample.year_graduations(), mark=t(FIRST['UT']))
    glass_button(s, 'caret-left', 38)
    status_bar(s); home_indicator(s)
    print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])

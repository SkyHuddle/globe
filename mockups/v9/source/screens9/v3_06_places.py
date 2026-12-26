"""Version 3, screen 6: Places. Every country as a row in its continent's colour, with the place stickers it earned.
python3 /home/user/v2/screens9/v3_06_places.py [out.png] [layout]
layout: band (chosen: one block per continent) | rows (a rounded block per country) | bleed (edge to edge) | heads (band + continent names).
A third argument scrolls the list by that many points (to check the rows below the bar)."""
import sys; sys.path.insert(0, '/home/user/v2')
import numpy as np, skia
from scipy import ndimage as ndi
from kit import *
from kit import nav, nav3
from passport.util import font, ink_bounds, CONT, CAP
from passport.data import VISITS
from scenes.world_data import cities, trips_2026, COUNTRIES
import stickers

COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF)      # as on the passport poster
HEAD = dict(NA='North America', SA='South America', EU='Europe', AF='Africa', AS='Asia')
BANDS = ['NA', 'SA', 'EU', 'AF', 'AS']
INK, GROUND, WHITE = 0xFF14110A, 0xFF0B0C0E, 0xFFFFFFFF
M = 16                                                # the page margin, for what sits on the dark ground
X, W, PAD, R = 8, 386, 16, 28                         # block (8 pt from each side, as on Passport), text inset inside it, corner radius of the set
TOP, ROW, GAP = 116, 72, 8
STATES = len({c['state'] for c in cities() if c['state']})
WORDS = 'no one two three four five six seven eight nine ten'.split()
STICK = 50                                           # sticker size, pt
STEP = 35                                            # from one sticker to the next in a fan
# sticker keys per country, the front one first (it lies on top, at the left of the fan); the city names they stand for lead the city line
KEYS = dict(USA=['chicago', 'new_york', 'utah', 'california'], MEX=['mexico_city'], CRI=['costa_rica'], BHS=['bahamas'], PER=['cusco'],
            BRA=['rio'], COL=['cartagena'], GBR=['london'], ISL=['reykjavik'], PRT=['lisbon', 'porto'], ESP=['barcelona'], GRC=['athens'],
            NLD=['amsterdam'], FRA=['paris'], ITA=['rome'], MAR=['marrakech'], JPN=['tokyo', 'kyoto'])
TILT = [-5, 4, -3, 6, -6, 3]
RATIO = []


def lum(c):
    f = lambda v: v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
    r, g, b = (f(((c >> k) & 255) / 255) for k in (16, 8, 0)); return .2126 * r + .7152 * g + .0722 * b
def ratio(what, a, b):
    x, y = sorted((lum(a), lum(b))); RATIO.append(f'{what} {(y + .05) / (x + .05):.1f}')


def data():
    """{continent: [(iso, name, [cities])]}, most recent visit first. Cities: the ones with a sticker, then by nights."""
    month = {t['country']: t['start'][1] for t in trips_2026()}; out = {q: [] for q in BANDS}
    first = {iso: VISITS[iso]['first_date'] for iso, *_ in COUNTRIES}
    for iso, name, _ in COUNTRIES:
        C = [c for c in cities() if c['country'] == iso]; has = {stickers.info(k)['name'] for k in KEYS.get(iso, [])}
        year = max(max(c['years']) for c in C)
        when = 2027 if iso == 'USA' else year + (month.get(name, 0) if year == 2026 else 0) / 13        # home comes first
        C.sort(key=lambda c: (c['name'] not in has, not c['home'], -c['nights']))
        out[CONT[iso]].append((when, first[iso], iso, name, [c['name'] for c in C]))
    return {q: [r[2:] for r in sorted(L, reverse=True)] for q, L in out.items()}


def city_line(names, room, st):
    """'Lisbon, Porto, Sintra and three more': as many names as the room allows, never cut."""
    n = len(names)
    if n <= 2 or (n == 3 and measure(f'{names[0]}, {names[1]} and {names[2]}', **st) <= room):
        return f"{', '.join(names[:-1])} and {names[-1]}" if n > 1 else names[0]
    for k in (3, 2, 1):
        m = n - k; t = f"{', '.join(names[:k])} and {WORDS[m] if m <= 10 else m} more"
        if m > 0 and measure(t, **st) <= room: return t
    return names[0]


def row(s, y, h, iso, name, names, i, tx, right):
    """One country: the name, a line of its cities, its stickers at the right on one centre line."""
    keys = KEYS.get(iso, []); cy = y + h / 2; left = right - (STICK + STEP * (len(keys) - 1) if keys else 0)
    f = font(23, 112.5, 700); b = ink_bounds(name, f); st = dict(size=15, weight='medium')
    s.c.drawString(name, tx - b.left(), cy - 2.2, f, paint(INK))
    t = f'{len(names)} cities in {STATES} states' if iso == 'USA' else city_line(names, left - 32 - tx, st); w = measure(t, **st); text(s, t, tx, cy + 19.2, color=INK, **st)
    free = left - max(tx + w, tx + b.width())
    for j, k in reversed(list(enumerate(keys))):
        stickers.draw(s.c, k, left + STICK / 2 + STEP * j, cy, STICK, tilt_deg=TILT[(i + j) % 6])
    s.changed(); return f'{name}: {t}' + (f' [{free:.0f}]' if keys else '')


def blocks(s, layout='band'):
    y, i, log = TOP, 0, []; rowh = ROW
    for q in BANDS:
        L = DATA[q]; ratio('ink on ' + HEAD[q], INK, COL[q]); hd = 0
        if layout == 'heads': hd = 30
        hh = hd + len(L) * rowh
        if layout in ('band', 'heads'): s.c.drawPath(rrect(X, y, W, hh, R), paint(COL[q]))
        if layout == 'bleed': s.c.drawRect(skia.Rect.MakeXYWH(0, y, 402, hh), paint(COL[q]))
        if hd: text(s, HEAD[q], X + PAD, y + 25, size=15, weight='semibold', color=INK); y += hd
        for n, (iso, name, names) in enumerate(L):
            if -80 < y < T.H:
                if layout == 'rows': s.c.drawPath(rrect(X, y, W, rowh - 4, 22), paint(COL[q]))
                log.append(row(s, y, rowh - (4 if layout == 'rows' else 0), iso, name, names, i, X + PAD if layout != 'bleed' else X, X + W - 13 if layout != 'bleed' else 390))
            y += rowh; i += 1
        y += GAP if layout in ('band', 'heads') else 0
    return log


def edge(s, y0=754, y1=838, dark=.93, blur=5.0):
    """The scroll edge under the bar: what passes beneath it softens and sinks into the ground."""
    S = s.s; a = s.snapshot(); Y0 = int(y0 * S); im = a[Y0 - 60:, :, :3].astype(np.float32)
    yy = (np.arange(im.shape[0]) + Y0 - 60 + .5) / S; t = np.clip((yy - y0) / (y1 - y0), 0, 1); t = (t * t * (3 - 2 * t))[:, None, None]
    lo, hi = (ndi.gaussian_filter(im, (g * S, g * S, 0), mode='nearest') for g in (blur * .35, blur))
    k = t * 2; im = im * np.clip(1 - k, 0, 1) + lo * np.minimum(k, np.clip(2 - k, 0, 1)) + hi * np.clip(k - 1, 0, 1)
    g = np.array([(GROUND >> v) & 255 for v in (16, 8, 0)], np.float32); im = im * (1 - dark * t) + g * dark * t
    im += (np.random.default_rng(3).random(im.shape[:2])[..., None] - .5)
    a[Y0 - 60:, :, :3] = np.clip(im + .5, 0, 255).astype(np.uint8); s.changed()


def order_button(s, label='By continent', right=402 - M, cy=82, h=38):
    mw = measure(label, size=15, weight='semibold'); w = 15 + mw + 7 + 10 + 13; x = right - w
    nav.dark_glass(s, x, cy - h / 2, w, h, shadow=0)      # flat on the ground: its shadow would dirty the first block
    nav._seen(s, label, x + 15, cy - 6, mw, 13, WHITE)
    text(s, label, x + 15, cy + 5.3, size=15, weight='semibold', optical=False)
    icon(s, 'caret-right', x + 15 + mw + 7 + 5, cy + .8, 11, T.rgba(WHITE, .80), rotate=90)


def main(out='/home/user/v2/out/v9/v3/06-places.png', layout='band', scroll=0):
    global DATA, TOP
    TOP -= float(scroll)
    DATA = data(); s = Screen(bg=GROUND)
    log = blocks(s, layout); s.changed()
    f = font(34, 112.5, 700); b = ink_bounds('Places', f)
    if float(scroll): s.c.drawRect(skia.Rect.MakeWH(402, 112), paint(GROUND)); s.changed()
    s.c.drawString('Places', M - b.left(), 82 + 34 * CAP / 2, f, paint(WHITE)); ratio('title', WHITE, GROUND)
    order_button(s); edge(s)
    nav3.tab_bar3(s, 1)
    try: from kit.nav3b import improved_add_button as add
    except ImportError: add = nav3.add_button
    add(s); print('add button:', add.__module__)
    status_bar(s); home_indicator(s)
    print('\n'.join(log)); nav.report(); print('contrast:', ', '.join(RATIO)); print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])

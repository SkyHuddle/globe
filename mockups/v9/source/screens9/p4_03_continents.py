"""Passport booklet, pages 3 to 7: the continents; Europe has two. Driven by data.
python3 /home/user/v2/screens9/p4_03_continents.py [page_no ...]

Data: city counts from scenes/world_data.py; visit dates from passport/data.py. A visit's city: the first city of a first
visit and the trip titles are in passport/data.py; the other 2026 returns take the first stop of that country's 2026 trip
in world_data.py. A return whose city no file names gets no stamp.
Layers: page, ink stamps, country stickers, city stickers. Nothing may cover a name or a date: check() in p4_booklet_common.py measures it."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
from p4_booklet_common import *
from passport.data import VISITS, TRIPS
from scenes.world_data import cities, trips_2026

DIR = '/home/user/v2/out/v9/v3/booklet/'
CONTINENTS = {'Africa': 'AF', 'Asia': 'AS', 'Europe': 'EU', 'North America': 'NA', 'South America': 'SA'}
# page: title, its continents, file, what follows, the visits to print as stamps (country, k-th visit) and the city stickers
PAGES = {
    3: dict(title='North America', parts=['NA'], file='04-page-north-america.png', next='South America', skip=['USA'], note='+ United States', slots='four',
            stamps=[('MEX', 1), ('CRI', 0), ('BHS', 0), ('CAN', 0)], extras=['mexico_city', 'costa_rica']),
    4: dict(title='South America', parts=['SA'], file='05-page-south-america.png', next='Europe', slots='three',
            stamps=[('PER', 1), ('BRA', 1), ('COL', 0), ('PER', 0)], extras=['rio', 'cartagena']),
    5: dict(title='Europe', parts=['EU'], file='06-page-europe.png', next='More of Europe', take=(0, 5), note='+ 4 on the next page', slots='five',
            stamps=[('ISL', 1), ('GBR', 1), ('PRT', 2)], extras=['reykjavik', 'lisbon', 'athens']),
    6: dict(title='More of Europe', parts=['EU'], file='06a-page-europe-2.png', next='Africa and Asia', take=(5, 9), slots='four_b',
            stamps=[('NLD', 0), ('ESP', 0), ('ITA', 0), ('FRA', 0)], extras=['amsterdam', 'rome', 'paris']),
    7: dict(title='Africa and Asia', parts=['AF', 'AS'], file='06b-page-africa-asia.png', next='Your next stop', slots='one',
            stamps=[('MAR', 1), ('MAR', 0), ('JPN', 0)], extras=['marrakech', 'kyoto', 'tokyo'])}
NAME = dict(NA='North America', SA='South America', EU='Europe', AF='Africa', AS='Asia', OC='Oceania')
PLURAL = lambda n, a, b: f'{n} {a if n == 1 else b}'

def last(iso): v = VISITS[iso]; return max([v['first_date']] + [r['date'] for r in v['returns']])
def countries_of(q, skip=()): return sorted((i for i in VISITS if C.CONT[i] == q and i not in skip), key=last, reverse=True)
def n_cities(isos): return sum(c['country'] in isos for c in cities())
def visit(iso, k):
    """(city, '9 OCT 2026') of the k-th visit; None when no file names the city."""
    v = VISITS[iso]
    if k == 0: return v['first_city'], when(iso, 0)
    d = v['returns'][k - 1]['date']; t = [t for t in TRIPS.values() if t['country'] == iso and t['start'] == d]
    if t: return t[0]['places'][0][0], when(iso, k)
    t = [t for t in trips_2026() if t['country'] == NAMES[iso] and str(t['start'][0]) == d[:4]]
    return (t[0]['stops'][0]['name'], when(iso, k)) if t else None

# ---------- the layouts ----------
# k: one scale for every country sticker on the page, so their dated marks print at one size (11.5 k pt).
# c, s, x: countries (dx, dy, tilt), stamps (dx, dy, tilt, shape, width), city stickers (dx, dy, tilt, size), from the centre of the group's area
SLOTS = dict(
    one=dict(k=1.38, c=[(-85, 4, -5)],
             s=[(66, -48, 6, 'ring', 0), (68, 60, -5, 'box', 122)], x=[(116, 0, 7, 66), (30, 57, -8, 82)]),
    three=dict(k=1.22, c=[(-88, -134, -5), (84, -4, 4), (-84, 128, -3)],
               s=[(50, -158, 7, 'ring', 0), (88, 102.5, 5, 'box', 122), (28, 184, -6, 'box', 116), (-39, -6, -5, 'box', 116)], x=[(118, -112, 7, 70), (118, 179, -6, 68)]),
    four=dict(k=1.12, c=[(-92, -146, -4), (87, -74, 4), (-88, 16, 3), (92, 84, -4)],
              s=[(84, -184, -5, 'box', 122), (-106, 122, -7, 'ring', 0), (-28, 190, -5, 'box', 112), (100, 186, 4, 'box', 112)], x=[(-6, -46, -6, 66), (-36, 114, 7, 66)]),
    four_b=dict(k=1.12, c=[(94, -132, 4), (-90, -78, -4), (90, 22, -3), (-88, 84, 4)],
                s=[(-78, -186, -5, 'box', 122), (100, 126, 7, 'ring', 0), (30, 190, 5, 'box', 112), (-100, 186, -4, 'box', 112)], x=[(2, -40, 6, 66), (34, 114, -7, 66), (0, 60, 5, 62)]),
    five=dict(k=1.07, c=[(-98, -152, -4), (97, -97, 4), (-94, -12, 3), (95, 39, -4), (-98, 129, -3)],
              s=[(88, -198, -4, 'box', 122), (82, 134, 4, 'box', 112), (24, 187, -5, 'box', 112)], x=[(-19, -80, 6, 64), (0, 80, -6, 64), (124, 186, 6, 62)]))

INK_OF = ('blue', 'red', 'green', 'black')          # stamps take the inks in turn, so neighbours differ

def group(s, isos, stamps, extras, area, inks, S, flip=False):
    x0, y0, x1, y1 = area; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; m = -1 if flip else 1; c = s.c
    for (iso, k), (dx, dy, t, shape, w), ink in zip(stamps, S['s'], inks):
        city, day = visit(iso, k); entry_stamp(s, cx + m * dx, cy + dy, city, day, ink, shape, m * t, w=w or None)
    for iso, (dx, dy, t) in zip(isos, S['c']):
        w = C.SHAPES[C.shape_of(iso, C.outline(iso)[2])][0]().getBounds().width(); country_sticker(s, iso, cx + m * dx, cy + dy, w * S['k'], m * t)
    free = S['x'] if len(isos) > 1 or len(stamps) < 2 else S['x'][:1]          # one country: the second city sticker takes the place of a second stamp
    for key, (dx, dy, t, size) in zip(extras, free): city_sticker(s, key, cx + m * dx, cy + dy, size, m * t)

def page(no, out=None):
    d = PAGES[no]; s = new_screen(); x0, y0, x1, y1 = page_frame(s, no, d['next']); base = title_line(s, d['title'])
    top = base + 12; many = len(d['parts']) > 1; each = (y1 + 4 - top) / len(d['parts'])
    for i, q in enumerate(d['parts']):
        isos = countries_of(q, d.get('skip', ()))[slice(*d.get('take', (None,)))]; y = top + i * each
        words = PLURAL(len(isos), 'country', 'countries') + ' · ' + PLURAL(n_cities(isos), 'city', 'cities'); print(no, NAME[q], words, isos)
        w = chip(s, x0, y, q, f'{NAME[q]} · {words}' if many else words)
        if 'note' in d: note(s, x0 + w + 9, y, d['note'])
        st = [v for v in d['stamps'] if v[0] in isos]; ex = [k for k in d['extras'] if stickers.info(k)['country'] in isos]
        group(s, isos, st, ex, (x0, y + 38, x1, y + each - (10 if many else 0)), [INK_OF[(j + 2 * i) % 4] for j in range(4)], SLOTS[d['slots']], flip=bool(i % 2))
    finish(s, out or DIR + d['file'])

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:] if a.isdigit()] or PAGES: page(n)

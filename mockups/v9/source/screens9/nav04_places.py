"""Navigation screen 04, Places: everything the traveller has, as one plain list. Glass is only the controls.
cd /home/user/v2 && python3 screens/nav04_places.py [out.png] [recent|alpha]"""
import sys; sys.path.insert(0, '/home/user/v2')
from kit import *
from kit import nav
from scenes.world_data import cities, trips_2026, COUNTRIES
from passport.data import VISITS

X, W = T.MARGIN, T.W - 2 * T.MARGIN
SECOND = T.TEXT_2                                        # secondary text on black
ROW = 60
WORDS = 'no one two three four five six seven eight nine ten'.split()
LATELY = [('Cusco', 'November 2026', 'cusco-mountains', (.36, .38), 1.25),
          ('Marrakech', 'October 2026', 'marrakech-courtyard', (.5, .56), 1.3),
          ('Lisbon', 'One year ago today', '/home/user/v2/assets/photos2/lisbon-viewpoint-small.png', (.56, .40), 1.12)]
LAST = {'PRT': 2025 + 11 / 12}                           # December 2025; the others come from the 2026 trips or the year


def countries(order='recent'):
    """[(name, line)]. The line names the three cities with the most nights (first those the
    passport also names, so the screens agree) and says how many are left."""
    when = {t['country']: 2026 + (t['start'][1] - 1) / 12 for t in trips_2026()}; out = []
    for first, (iso, name, _) in enumerate(COUNTRIES):
        known = lambda c: any(abs(c['lat'] - a) + abs(c['lon'] - b) < .1 for a, b, *_ in VISITS[iso]['places'])
        C = sorted((c for c in cities(home=False) if c['country'] == iso), key=lambda c: (not known(c), -c['nights']))
        last = when.get(name) or LAST.get(iso) or max(max(c['years']) for c in C)
        names = [c['name'] for c in C[:3]]; more = len(C) - 3
        line = ', '.join(names) + f" and {WORDS[more] if more < 11 else more} more" if more > 0 else ' and '.join(filter(None, [', '.join(names[:-1]), names[-1]]))
        out.append((last, first, name, line))
    out.sort(key=(lambda r: r[2]) if order == 'alpha' else (lambda r: (-r[0], -r[1])))
    return [r[2:] for r in out]


def segmented(s, x, y, w, items, selected=0, h=32):
    """The system segmented control: flat, not glass."""
    s.c.drawPath(capsule(x, y, w, h), paint(0xFF1C1C1E)); step = (w - 4) / len(items)
    s.c.drawPath(capsule(x + 2 + step * selected, y + 2, step, h - 4), paint(0xFF48484A)); s.changed()
    for i, v in enumerate(items):
        cx = x + 2 + step * (i + .5); st = dict(size=14, weight='semibold' if i == selected else 'medium')
        col = T.WHITE if i == selected else T.rgba(T.WHITE, .80)
        nav._seen(s, v, cx - 24, y + 10, 48, 12, col); text(s, v, cx, y + h / 2 + 4.95, color=col, align='center', **st)
        if i and selected not in (i, i - 1):
            s.c.drawRect(skia.Rect.MakeXYWH(x + 2 + step * i - 1 / 6, y + 9, 1 / 3, h - 18), paint(T.WHITE, .22))


def section(s, y, label):
    nav._seen(s, label, X, y - 11, 60, 12, SECOND); text(s, label, X, y, size=15, weight='semibold', color=SECOND)


def row(s, y, title, line, thumb=None, focus=(.5, .5), zoom=1, now=False, last=False):
    tx, cy = X, y + ROW / 2
    if thumb:
        draw_photo(s, thumb, X, cy - 22, 44, 44, radius=6, focus=focus, zoom=zoom, finish=dict(grain=0, vignette=0, soften=.25)); s.changed(); tx = X + 44 + 13
    end = X + W; icon(s, 'caret-right', end - 4, cy, 12, T.rgba(T.WHITE, .45)); room = end - 20 - tx
    if y < 700: nav._seen(s, title, tx, cy - 16, 60, 13, T.WHITE); nav._seen(s, 'line', tx, cy + 5, 120, 12, SECOND)
    text(s, title, tx, cy - 3.2, size=17, weight='semibold', max_w=room)
    mw = text(s, line, tx, cy + 16.3, size=14, color=SECOND, max_w=room)
    if now:
        s.c.drawCircle(tx + mw + 10, cy + 11.6, 3.25, paint(T.ACCENT))
    if not last:
        s.c.drawRect(skia.Rect.MakeXYWH(tx, y + ROW - 1 / 3, X + W - tx, 1 / 3), paint(T.WHITE, .20))
    return y + ROW


def main(out='/mnt/project-files/mockups/v2/navigation/nav-04-places.png', order='recent', title='mona'):
    s = Screen()
    st = dict(size=34, width='semiexpanded', weight='semibold', tracking_em=-.012) if title == 'mona' else dict(size=34, weight='bold')
    text(s, 'Places', X, 144, **st)
    segmented(s, X, 162, W, ['Countries', 'Cities', 'Places'])
    section(s, 229, 'Lately'); y = 236
    for i, (n, l, p, f, z) in enumerate(LATELY):
        y = row(s, y, n, l, p, f, z, now=n == 'Lisbon', last=i == 2)
    section(s, y + 32, 'Countries'); y += 39
    if order == 'recent':                                # the order says its name, and a tap changes it
        nav._seen(s, 'sort', X + W - 90, y - 18, 80, 12, SECOND)
        icon(s, 'caret-right', X + W - 5, y - 11.4, 10, SECOND, rotate=90)
        text(s, 'Most recent', X + W - 16, y - 7, size=15, color=SECOND, align='right')
    for n, l in countries(order):
        if y < T.H: y = row(s, y, n, l)
    scrim(s, 0, 800, T.W, 74, 0, .96)                    # the system's soft edge under the bar
    s.changed(); nav.years_capsule(s); nav.tab_bar5(s, 1); nav.report()
    status_bar(s); home_indicator(s); print(s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])

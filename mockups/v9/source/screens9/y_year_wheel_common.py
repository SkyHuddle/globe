"""Year wheel, final pass (copied from w_year_wheel_common.py). Every wedge is its continent's own colour; the past and the future are smaller, never darker.
Year wheel on the shared kit (u_kit). Data, globes and markers come from t_year_wheel_common; the wheel, its hub and the lines are new."""
from t_year_wheel_common import *
from t_year_wheel_common import planet, sink, pins, wedge, mix, ratio, YEARS, CITIES
from kit.icons import icon
from u_kit import *

OUT = '/mnt/project-files/mockups/v7/year-wheel/'; os.makedirs(OUT, exist_ok=True)
CX, CY = 201, 858
R0, R1, GROW, STEP, BEZ = 118, 196, 12, 24., 17                 # hub edge, wedge edge, how far the chosen year stands out, degrees a year, dial
HUB, LINE, ENDS = 815, 618, 664                                 # button centre, the year's line (baseline), corner buttons
SIZE = (12, 0, -9, -16)                                          # the outer edge, from R1: at the pointer, then one, two, three and more years away
LABEL = ('row', 'body', 'label')
NONE = (0xFF464A55, 0xFF343740, 0xFF2B2D35, 0xFF23252B)         # a year with nothing new


def year(s, words, x, y, style='row', color=WHITE, align='left', strong=False):
    """put(), but with the face's ordinary figures. Rule 11 is broken here on purpose: the equal-width wide figures have a slashed zero
    and a slab 1, so 2014 looked like code and unlike the big counts. No column here needs them: every year starts with 20."""
    st = dict(TYPE[style]); st.update(dict(width='semiexpanded', weight='bold', tracking_em=-.006) if strong else {})
    text(s, str(words), x, y, color=color, align=align, tnum=False, **st); s.changed()


class Even(Globe):
    """One hue for each continent: Spain no longer reads as Africa, Mexico no longer as another red (reviewers, point 10)."""
    shade = dict(Globe.shade, ESP='#FFBE34', DEU='#FFC53D', MEX='#F75F51', CAN='#FF7A68')


def planet(camera, visited, states):
    g = Even(1206, 2622, **camera)
    f = '/home/user/v2/out/v7/year-wheel/g-' + hashlib.md5(repr((sorted(camera.items()), sorted(visited), sorted(states))).encode()).hexdigest()[:10] + '.npy'
    if not os.path.exists(f): np.save(f, g.render(list(visited), list(states)))
    return g, np.load(f)


CAM_WHOLE = dict(cx=603, cy=358 * 3, radius=555, lat0=26, lon0=-42, roll_deg=0)      # the globe whole, margin to margin: x 16..386, y 173..543


def wheel(s, at, slots, cy=CY, level=None, words=2, shadow=.5, pointer=True):
    """slots: [(label, [continents])]. at: which one is at the pointer. level: how full that wedge is, 0..1 (None = full).
    words: labels this many places to either side. at=None: the empty ring, every place on it waiting."""
    c = s.c; R = R1 + BEZ; empty = at is None
    if shadow: c.drawCircle(CX, cy, R + 2, paint(T.BLACK, shadow, blur=14))
    c.drawCircle(CX, cy, R, paint(0xFF101115)); c.drawCircle(CX, cy, R - .5, paint(WHITE, .22, stroke=1.))
    for i in range(-30, 31):                                                     # the dial: five marks a year, all the way round
        a = i / 5 * STEP
        if abs(a) > 100: continue
        yr = i % 5 == 0; f = max(.35, 1 - abs(a) / 120) * (.6 if empty else 1)
        if empty or abs(a) > STEP / 2 - .2:
            c.save(); c.translate(CX, cy); c.rotate(a); c.drawLine(0, -(R - 4), 0, -(R - (11 if yr else 8)), paint(WHITE, (.80 if yr else .36) * f, stroke=1.6 if yr else 1.1)); c.restore()
    if empty:
        for i in range(-4, 5):
            p = wedge(i * STEP - STEP / 2 + 1, i * STEP + STEP / 2 - 1, R0, R1, cy, 6.); c.drawPath(p, paint(WHITE, .075))
        c.drawCircle(CX, cy, R0 - 4, paint(0xFF17181C)); c.drawCircle(CX, cy, R0 - 4.5, paint(WHITE, .12, stroke=1.)); s.changed(); return
    low = 99
    for i, (label, ks) in enumerate(slots):
        a = (i - at) * STEP; off = min(3, abs(i - at))
        if abs(a) > 106: continue
        half = STEP / 2 - 1; r1 = R1 + SIZE[off]; cols = [COL[k] for k in ks] or [NONE[off]]
        p = wedge(a - half, a + half, R0, r1, cy, 6.); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); u_ = sorted(set(cols), key=cols.index); w = 2 * half / len(u_)
        if off == 0 and level is not None:                                       # filling: grey like a year with nothing in it, and the colour rises through it as one piece
            c.drawPath(wedge(a - half - 1, a + half + 1, R0 - 2, r1 + 2, cy, 0), paint(NONE[0])); top = R0 + 46 + (r1 - R0 - 46) * level
            c.drawPath(wedge(a - half - 1, a + half + 1, R0 - 2, top, cy, 0), paint(cols[0])); c.drawPath(wedge(a - half - 1, a + half + 1, top - 2.2, top, cy, 0), paint(WHITE))
        else:
            for j, col in enumerate(u_): c.drawPath(wedge(a - half + j * w - .2, a - half + (j + 1) * w + .2, R0 - 2, r1 + 2, cy, 0), paint(col))
        c.restore()
        if abs(i - at) <= words and off < 3:
            ink = INK if ks else WHITE; low = min(low, ratio(ink, cols[0])); st = LABEL[off]
            c.save(); c.translate(CX, cy); c.rotate(a); year(s, label, 0, -(R0 + (34, 34, 32)[off]), st, ink, 'center', strong=True); c.restore()
    c.drawCircle(CX, cy, R0 - 4, paint(0xFF17181C)); c.drawCircle(CX, cy, R0 - 4.5, paint(WHITE, .12, stroke=1.))
    y = cy - R1 - GROW - 5; tri = skia.Path().addPoly([skia.Point(CX - 10, y - 11), skia.Point(CX + 10, y - 11), skia.Point(CX, y + 1)], True)
    if pointer: c.drawPath(tri, paint(T.BLACK, .5, blur=3)); q = paint(WHITE); q.setPathEffect(skia.CornerPathEffect.Make(2.5)); c.drawPath(tri, q)
    s.changed(); print('   lowest wheel label contrast %.1f' % low)


def play(s, on=False, cy=HUB - 5, d=62):
    """The hub's one white button: play, or pause while it plays."""
    c = s.c; c.drawCircle(CX, cy, d / 2, paint(WHITE))
    if on:
        for x in (-10, 3): c.drawRoundRect(skia.Rect.MakeXYWH(CX + x, cy - 11.5, 7, 23), 2, 2, paint(INK))
    else:
        t = skia.Path().addPoly([skia.Point(CX - 8, cy - 13), skia.Point(CX + 14.5, cy), skia.Point(CX - 8, cy + 13)], True); q = paint(INK); q.setPathEffect(skia.CornerPathEffect.Make(4)); c.drawPath(t, q)
    s.changed()


def hub_button(s, label):
    w = wide(label, 'body', True) + 34; primary_button(s, label, CX - w / 2, HUB - 25, w)


def names(s, items, y=LINE, over=None):
    """The year's countries on one line, 17 wide bold: (name, landed?). White once it has landed, quiet while it is still to come. Longer lines scroll.
    over: the quiet line above it, 'New in 2014': the wheel holds each country in the year you FIRST went (Places goes by the latest visit)."""
    dot = ' \u00b7 '; gap = wide('a' + dot + 'a', 'body', True) - 2 * wide('a', 'body', True); W = [wide(n, 'body', True) for n, _ in items]; tot = sum(W) + gap * (len(W) - 1); x = 201 - tot / 2
    if over: put(s, over, 201, y - 24, 'caption', T.rgba(WHITE, .86), 'center')
    for i, ((n, on), w) in enumerate(zip(items, W)):
        put(s, n, x, y, 'body', WHITE if on else T.rgba(WHITE, .58), strong=True); x += w
        if i < len(items) - 1: put(s, '\u00b7', x + gap / 2, y, 'body', WHITE, 'center', strong=True)
        x += gap
    s.changed(); print('   names', round(tot), 'pt')


def map_home(screen=home):
    """The Map's own home globe: the markers are chosen and seated by y_map_tab_common, the functions map-tab/01-home.png is drawn with. screen: home or globe_screen."""
    import b_common, y_map_tab_common as MTC
    b_common._markers = MTC.seated(MTC.seat(MTC.spaced())); return screen()


def closer(s): round_button(s, 'x', 38, ENDS)


def done(s, name): nav.report(); status_bar(s); home_indicator(s); s.changed(); s.save(OUT + name); print(name)


# ---- the new person, first week (as in first launch 8): 19 countries ticked, 23 states, 6 cities, three countries with a year -----------------------
DATED = [(2018, 'ITA'), (2022, 'BRA'), (2026, 'MEX')]
WEEK_CITIES = [c for c in CITIES if c['name'] in ('Chicago', 'New York', 'Miami', 'Mexico City', 'Oaxaca', 'Rome')]

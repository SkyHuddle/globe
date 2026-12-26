"""Year wheel, BEST round. The lit ball stands on the wheel: one instrument. The ball is the home screen's own, the same size and north up; it has only
risen 72 points to make room. Turning the wheel spins it east or west to the year's new places. The white foot under the ball is the wheel's pointer.
Shared by q_year_wheel_1 .. _9. Any command that may render a globe: flock /tmp/globe.lock python3 screens/q_year_wheel_N.py"""
import q_air                                                 # more air after a figure that ends in 1
import q_globe
import q_globe as QG
from y_year_wheel_common import *
from y_year_wheel_common import hub_button as _hb, play as _play
from q_globe import *
OUT = '/mnt/project-files/mockups/v9/year-wheel/'; SCRATCH = '/home/user/v2/out/v9/year-wheel/'; os.makedirs(OUT, exist_ok=True); os.makedirs(SCRATCH, exist_ok=True)
QG.CACHE = SCRATCH                                                # picture() keeps this flow's globes here
_all_cities, _all_visited = QG.cities, QG.VISITED

BX, BY, BR = 201, 384, 190                                        # the ball: home's own size, risen from y 456
CX, CY = 201, 803                                                 # the wheel's centre
R0, R1, GROW, STEP, BEZ = 118, 196, 12, 24., 17
SIZE = (12, 0, -9, -16); LABEL = ('row', 'body', 'label')
OVER, LINE = 150, 173                                             # a quiet line and the bold one under it, on every wheel screen at these two baselines
CORNER = (364, 152)                                               # the x stands where the button was that opened the wheel
PLAY, SHARE = 751, 797                                            # in the hub: the round key's centre, the button's top
SKY, SOFT = 0xFF8CC6FF, 0xFF55697B                               # the lamp's edge light, as on the ball; the slate of a place still waiting
NONE = (0xFF4B5264, 0xFF363C4B, 0xFF2B303D, 0xFF232733)           # a year with nothing new
REST = dict(lat0=CAMERA['lat0'], lon0=CAMERA['lon0'])


def cam(lon0=None, lat0=None): return dict(cx=BX * 3, cy=BY * 3, radius=BR * 3, lat0=REST['lat0'] if lat0 is None else lat0, lon0=REST['lon0'] if lon0 is None else lon0, roll_deg=0)


def planet_screen(visited, states, cs, lon0=None, lat0=None, img=None, skip=(), numbers=True, stand=None):
    """A Screen with the lit ball for this moment, and the home screen's numbered teardrops for the cities so far."""
    s = Screen(); g, px = picture(cam(lon0, lat0), visited, states); s.globe = g; s.blit(px if img is None else img(g, px), 0, 0); space(s)
    if numbers: standing(s, g, visited, [c for c in cs if c['name'] not in skip], stand=stand)
    return s


def standing(s, g, visited, cs, obstacles=(), stand=None):
    """stand: {number: city} puts the marker with that number on another of its own cities."""
    QG.cities, QG.VISITED = (lambda *a, **k: cs), tuple(visited)
    try: G = QG.groups(g, box=(6, 396, 190, 575))
    finally: QG.cities, QG.VISITED = _all_cities, _all_visited
    for n_, name in (stand or {}).items(): c = next(c for c in cs if c['name'] == name); u, v = g.project(c['lat'], c['lon'])[:2]; G = [(u / 3, v / 3, n) if n == n_ else (x, y, n) for x, y, n in G]
    for x, y, n in G:
        if np.hypot(x - BX, y - (QG.head(n) if n > 1 else 5.5) * 2.05 - BY) + QG.head(n) > BR + 3: continue      # a number never hangs over the ball's edge
        if any(np.hypot(x - a, y - b) < d for a, b, d in obstacles): continue
        QG.marker(s, x, y) if n == 1 else QG.drop(s, x, y, n)
    s.changed(); print('   markers', [(round(x), round(y), n) for x, y, n in G]); return G


def behind(s, amount=1.):
    """The ball steps back behind a lifted country: the one evening of the whole app (map-tab/04, first-launch/04), so each continent keeps its own colour, only quieter, here too."""
    QG.step_back(s, amount)


# ---- what a year's wedge wears ------------------------------------------------------
_new_slots = slots


def been_in(y):
    """Every country visited that year, new or not; the last visited comes last. Home is left out, as on the share picture."""
    def last(k): return max([d for d in [VISITS[k]['first_date']] + [r['date'] for r in VISITS[k]['returns']] if int(d[:4]) == y], default='')
    return sorted([k for k in ORDER if k != 'USA' and last(k)], key=last)


def ground_of(y):
    """The share picture's own rule: the continent with the most countries that year; if two tie, the one visited last."""
    n = {}; ks = been_in(y); [n.__setitem__(CONT[k], n.get(CONT[k], 0) + 1) for k in ks]; top = max(n.values()); return next(CONT[k] for k in reversed(ks) if n[CONT[k]] == top)


def slots():
    """A wedge wears the colours of the countries that were new that year. A year of places you already knew is not an empty year: it wears its share picture's colour."""
    return [(label, ks or ([ground_of(int(label))] if been_in(int(label)) else [])) for label, ks in _new_slots()]


# ---- the wheel -------------------------------------------------------------------
def arc_text(s, words, r, a, style='body', color=WHITE, strong=True):
    """Words that follow the wheel: baseline at radius r, centred on the angle a."""
    st = dict(TYPE[style]); st.update(dict(width='semiexpanded', weight='bold', tracking_em=-.006) if strong else {}); W = measure(words, **st); c = s.c
    for i, ch in enumerate(words):
        if ch == ' ': continue
        m = (measure(words[:i], **st) if i else 0) + measure(ch, **st) / 2; c.save(); c.translate(CX, CY); c.rotate(a + float(np.degrees((m - W / 2) / r))); text(s, ch, 0, -r, color=color, align='center', tnum=False, **st); c.restore()
    s.changed()


def _w(a0, a1, r0, r1, rad=4.):
    """A true keystone: both arcs exact, the four corners rounded alike (the old one, with a corner effect on arcs, came out lopsided)."""
    A0, A1 = np.radians(a0), np.radians(a1); e = lambda r: float(np.arcsin(min(1, rad / r))); q, z = r1 - rad, r0 + rad
    f = lambda r, t: skia.Point(CX + r * float(np.sin(t)), CY - r * float(np.cos(t))); n = max(12, int(abs(a1 - a0) * 2))
    p = skia.Path().addPoly([f(q, t) for t in np.linspace(A0 + e(q), A1 - e(q), n)] + [f(z, t) for t in np.linspace(A1 - e(z), A0 + e(z), n)], True)
    if not rad: return p
    k = skia.Paint(AntiAlias=True, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=2 * rad, StrokeJoin=skia.Paint.kRound_Join); d = skia.Path(); k.getFillPath(p, d); return skia.Simplify(d) or d


def _sheen(c, p, a0, r1, k=.5):
    """The lamp stands at the upper left for the wheel too: a fine light edge on every wedge, none of its colour changed."""
    q = paint(WHITE, stroke=2.); q.setAlphaf(1); q.setShader(linear(CX - 200, CY - 200, CX + 140, CY + 60, [T.rgba(WHITE, k), T.rgba(WHITE, k * .3), T.rgba(WHITE, 0)], [0, .55, 1]))
    c.save(); c.clipPath(p, True); c.drawPath(p, q); c.restore()


def body(s):
    c = s.c; R = R1 + BEZ; ul = (CX - R * .7, CY - R * .7, CX + R * .7, CY + R * .7)
    c.drawCircle(CX + 6, CY + 8, R + 2, paint(T.BLACK, .55, blur=16))
    q = paint(SKY, stroke=5, blur=7); q.setShader(linear(*ul, [T.rgba(SKY, .34), T.rgba(SKY, .05), T.rgba(SKY, 0)], [0, .5, 1])); c.drawCircle(CX, CY, R + 1, q)      # the same blue air as round the ball
    c.drawCircle(CX, CY, R, paint(shader=linear(*ul, [0xFF17284A, 0xFF0F1526, 0xFF0B0D13], [0, .5, 1])))
    c.save(); p = skia.Path(); p.addCircle(CX, CY, R); c.clipPath(p, True); c.drawOval(skia.Rect.MakeLTRB(CX - 70, CY - R - 16, CX + 118, CY - R + 15), paint(0xFF020812, .62, blur=8)); c.restore()      # the ball's shade on the dial
    q = paint(SKY, stroke=1.4); q.setShader(linear(*ul, [T.rgba(SKY, .95), T.rgba(SKY, .34), T.rgba(WHITE, .10)], [0, .5, 1])); c.drawCircle(CX, CY, R - .7, q); s.changed()


def ticks(s, skip=()):
    c = s.c; R = R1 + BEZ
    for i in range(-35, 36):
        a = i / 5 * STEP
        if abs(a) > 140 or any(p < a < q for p, q in skip): continue
        yr = i % 5 == 0; f = 1 - .45 * abs(a) / 120
        c.save(); c.translate(CX, CY); c.rotate(a); c.drawLine(0, -(R - 4.5), 0, -(R - (11.5 if yr else 8.5)), paint(WHITE, (.86 if yr else .42) * f, stroke=1.7 if yr else 1.1)); c.restore()
    s.changed()


def hub(s):
    c = s.c; r = R0 - 4; ul = (CX - r * .7, CY - r * .7, CX + r * .7, CY + r * .7)
    c.drawCircle(CX, CY, r, paint(shader=linear(*ul, [0xFF1E2942, 0xFF141826, 0xFF101218], [0, .5, 1])))
    q = paint(WHITE, stroke=1.); q.setShader(linear(*ul, [T.rgba(SKY, .62), T.rgba(WHITE, .16), T.rgba(WHITE, .06)], [0, .5, 1])); c.drawCircle(CX, CY, r - .5, q); s.changed()


def foot(s, glow=None):
    """The ball's stand and the wheel's pointer in one white piece: a saucer that follows the ball, tapering to a point on the chosen year.
    glow: the year's colour, thrown back on the underside of the ball."""
    c = s.c
    if glow:                                                      # a thin crescent along the ball's lower edge, brightest over the foot
        c.save(); p = skia.Path(); p.addCircle(BX, BY, BR - .3); c.clipPath(p, True); fade = lambda k: skia.GradientShader.MakeRadial(skia.Point(BX, BY + BR), 104, [T.rgba(glow, k), T.rgba(glow, k * .45), T.rgba(glow, 0)], [0, .45, 1])
        for w, b, k in ((2.6, 1.2, .95), (13, 7, .62), (34, 15, .26)): c.drawCircle(BX, BY, BR, paint(blend=skia.BlendMode.kScreen, stroke=w, blur=b, shader=fade(k)))
        c.restore(); s.changed()
    r, t, a = BR + 4.9, 5.0, 9.2; tip = CY - R1 - GROW + 7; f = lambda R, g: (BX + R * float(np.sin(np.radians(g))), BY + R * float(np.cos(np.radians(g))))
    rail = skia.Path().addPoly([skia.Point(*f(r, g)) for g in np.linspace(-a, a, 60)], False); d = skia.Path()
    skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=t, StrokeCap=skia.Paint.kRound_Cap).getFillPath(rail, d); y = f(r, 0)[1] + t / 2 - 1; stem = skia.Path(); stem.moveTo(BX - 17, y - 1.4)
    stem.cubicTo(BX - 9, y + 1, BX - 6.5, y + 5, BX - 1.5, tip - 1.4); stem.quadTo(BX, tip + .8, BX + 1.5, tip - 1.4); stem.cubicTo(BX + 6.5, y + 5, BX + 9, y + 1, BX + 17, y - 1.4); stem.close(); d = skia.Op(d, stem, skia.kUnion_PathOp)
    c.save(); c.translate(1.5, 3); c.drawPath(d, paint(0xFF020812, .75, blur=3)); c.restore(); q = paint(0xFF14161B, .92, stroke=1.6); c.drawPath(d, q)
    # clean white, as every marker on the ball; the lamp shows only in the far end and the tip, which are a breath cooler. No patch, no tint of the year
    c.drawPath(d, paint(shader=linear(BX - 22, y - 9, BX + 34, y + 13, [0xFFFFFFFF, 0xFFFFFFFF, 0xFFE1E8F4], [0, .52, 1]))); s.changed()


def bead(c, r, a, col, d=5.2):
    """A country still without a year: the same ringed dot as a tiny country on the ball."""
    c.save(); c.translate(CX, CY); c.rotate(a); c.drawCircle(.6, -r + 1.2, d + .6, paint(0xFF020812, .45, blur=1.6)); c.drawCircle(0, -r, d, paint(WHITE)); c.drawCircle(0, -r, d * .70, paint(col)); c.restore()


def waiting_wedge(s, a0, a1, r1, countries, d=5.2, big=True):
    """The one soft wedge: every country that has no year yet, as beads in their continents' colours, ready to drop into a year."""
    c = s.c; p = _w(a0 + 1, a1 - 1, R0, r1, 6.); c.drawPath(p, paint(SOFT)); _sheen(c, p, a0, r1, .42); K = [CONT[k] for k in countries]; n = len(K); K.sort(key=['NA', 'SA', 'EU', 'AF', 'AS', 'OC'].index)
    pad = float(np.degrees((d + 9) / (r1 - d - 8)))
    for i, k in enumerate(K): bead(c, r1 - d - 8, a0 + 1 + pad + (a1 - a0 - 2 - 2 * pad) * i / max(1, n - 1), COL[k], d)
    s.changed(); m = (a0 + a1) / 2
    if not big: m = a0 + 27                                       # the part of the wedge that is on the screen
    c.save(); c.translate(CX, CY); c.rotate(m); text(s, str(n), 0, -(R0 + 32.5), color=WHITE, align='center', tnum=False, **TYPE['headline']); c.restore(); arc_text(s, 'no year yet', R0 + 12.5, m, 'body')
    print('   soft wedge contrast %.1f' % ratio(WHITE, SOFT))


def dial(s, at, items, level=None, words=2, waiting=(), wait_deg=96., glow=True):
    """items: [(label, [continents])], at: the one at the pointer, level: how full it is (None = full). waiting: countries without a year, on one wide wedge
    after the last year; with no items at all that wedge stands at the pointer."""
    c = s.c; body(s); ticks(s); low = 99
    lo, hi = (-at - .5, len(items) - at - .5 + (wait_deg / STEP if waiting else 0)) if items else (-wait_deg / STEP / 2, wait_deg / STEP / 2) if waiting else (0, 0)
    for i in range(-6, 7):                                         # where the wheel has no year: barely there, so the dial is always whole
        if not lo < i < hi: c.drawPath(_w(i * STEP - STEP / 2 + 1, i * STEP + STEP / 2 - 1, R0, R1 - 16), paint(WHITE, .045))
    if waiting and not items: waiting_wedge(s, -wait_deg / 2, wait_deg / 2, R1 + 8, waiting, 6.0)
    for i, (label, ks) in enumerate(items):
        a = (i - at) * STEP; off = min(3, abs(i - at))
        if abs(a) > 140: continue
        half = STEP / 2 - 1; r1 = R1 + SIZE[off]; cols = [COL[k] for k in ks] or [NONE[off]]; p = _w(a - half, a + half, R0, r1); c.save(); c.clipPath(p, True); u = list(dict.fromkeys(cols)); w = 2 * half / len(u)
        if off == 0 and level is not None:
            c.drawPath(_w(a - half - 1, a + half + 1, R0 - 2, r1 + 2, 0), paint(NONE[0])); top = R0 + 46 + (r1 - R0 - 46) * level
            c.drawPath(_w(a - half - 1, a + half + 1, R0 - 2, top, 0), paint(cols[0])); c.drawPath(_w(a - half - 1, a + half + 1, top - 2.2, top, 0), paint(WHITE))
        else:
            for j, col in enumerate(u): c.drawPath(_w(a - half + j * w - .2, a - half + (j + 1) * w + .2, R0 - 2, r1 + 2, 0), paint(col))
        c.restore(); _sheen(c, p, a, r1, .55 if off == 0 else .42)
        if abs(i - at) <= words and off < 3:
            ink = INK if ks else WHITE; low = min(low, ratio(ink, cols[0])); c.save(); c.translate(CX, CY); c.rotate(a); year(s, label, 0, -(R0 + (34, 34, 32)[off]), LABEL[off], ink, 'center', strong=True); c.restore()
    if waiting and items: a0 = (len(items) - 1 - at + .5) * STEP; waiting_wedge(s, a0, a0 + wait_deg, R1 - 2, waiting, 4.6, big=False)
    hub(s); g = None
    if glow is True: g = COL[items[at][1][0]] if items and items[at][1] else None
    foot(s, g); s.changed(); print('   lowest wheel label contrast %.1f' % low)


# ---- what stands in the hub ---------------------------------------------------------
def key(s, on=False, cy=PLAY, lead=True):
    """Play or pause. lead: the white one; otherwise it is dark glass and the button under it leads."""
    if lead: _play(s, on, cy, 62); return
    c = s.c; glass(s, CX - 31, cy - 31, 62, 62); t = skia.Path().addPoly([skia.Point(CX - 8, cy - 13), skia.Point(CX + 14.8, cy), skia.Point(CX - 8, cy + 13)], True); q = paint(WHITE); q.setPathEffect(skia.CornerPathEffect.Make(4)); c.drawPath(t, q); s.changed()


def button(s, label, lead=False, y=SHARE, ic=None):
    w = wide(label, 'body', True) + 36 + (26 if ic else 0); (primary_button if lead else quiet_button)(s, label, CX - w / 2, y, w, icon_name=ic)


def raised(s, iso, isos, scale=1.05, rise=3.0, calm=0., sea=1.):
    """One country lifted off the dimmed ball, as on map-tab/02: a fine white edge, so that small islands stay land, and three soft shadows. Its lakes stay as dim as
    the water around them. sea: how far the ball had stepped back before; calm: a further step now."""
    from b_common import _rings, _vec
    g = s.globe; g0 = np.float32([11, 12, 14]); lit = QG.seen(QG._render(g, isos)); big = [p for p in _rings(iso) if np.ptp(_vec(p[0][:, 1], p[0][:, 0]) @ g.r) * g.R > 24]
    path = g._path(big); x0, y0 = g._ground()['box'][:2]; path.offset(float(x0), float(y0)); b = path.getBounds(); mx, my = b.centerX(), b.centerY(); M = skia.Matrix(); M.setScale(scale, scale, mx, my); M.postTranslate(0, -rise * 3); path.transform(M)
    def cover(width=None):
        a = np.zeros((2622, 1206), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(1206, 2622), a, 1206); q = skia.Paint(AntiAlias=True)
        if width: q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(width); q.setStrokeJoin(skia.Paint.kRound_Join)
        f.getCanvas().drawPath(path, q); f.flushAndSubmit(); del f; return a.astype(np.float32) / 255
    m, ln = cover(), cover(3.0); solid = np.maximum(m, ln); img = s.snapshot()[..., :3].astype(np.float32); img = QG.stepped(img, calm)
    for sig, dx, dy, k in ((4, 3, 7, .40), (12, 11, 20, .42), (34, 20, 42, .34)): img *= (1 - k * ndi.shift(ndi.gaussian_filter(solid, sig), (dy, dx), order=1))[..., None]
    yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); sy, sx = my + (yy + rise * 3 - my) / scale, mx + (xx - mx) / scale
    top = np.dstack([ndi.map_coordinates(lit[..., k], [sy, sx], order=1) for k in range(3)]); wet = np.clip(ndi.gaussian_filter(np.clip((top[..., 2] - top[..., 0] - 10) / 30, 0, 1), .8), 0, 1)[..., None]
    lum = top.mean(-1, keepdims=True); up = np.clip((lum + (top - lum) * 1.06) * 1.04, 0, 255); top = up * (1 - wet) + QG.stepped(top, sea) * wet
    img = img * (1 - m[..., None]) + top * m[..., None]; img = img * (1 - ln[..., None]) + 255 * ln[..., None]; s.blit(np.clip(img + .5, 0, 255).astype(np.uint8), 0, 0); s.changed()


def line(s, items, over=None):
    """The year's countries on one line, as one string, so the spaces round the dot are even."""
    if over: put(s, over, 201, OVER, 'caption', T.rgba(WHITE, .86), 'center')
    put(s, ' \u00b7 '.join(n for n, _ in items), 201, LINE, 'body', WHITE, 'center', strong=True)


def total_line(s, y):
    """The whole year in the words of the Map's message and of the share picture."""
    from scenes import world_data as WD
    n, c = len(been_in(y)), len(WD.cities(year=y)); print('   ', y, n, 'countries', c, 'cities', been_in(y)); line(s, [(f'{n} countries', 1), (f'{c} cities', 1)], over=f'In {y}')


def closer(s): round_button(s, 'x', *CORNER)


def done(s, name): nav.report(); status_bar(s); home_indicator(s); s.changed(); s.save(OUT + name); print(name)


def year_screen(y, lon0=None, lat0=None, **kw): return planet_screen([k for k in ORDER if YEAR[k] <= y], states_by(y), cities_by(y), lon0, lat0, **kw)


def today(words=None, quiet=False):
    """The wheel at rest on 2026. Screens 1 and 4, and what lies behind the share screen: play is the white key in all of them, because turning the wheel is what one does here."""
    s = year_screen(2026); counts_row(s, totals(2026)); dial(s, YEARS.index(2026), slots())
    if words: words(s)
    elif not quiet: total_line(s, 2026)
    key(s); button(s, 'Share 2026'); closer(s); return s

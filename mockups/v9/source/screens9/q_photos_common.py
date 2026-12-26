"""Shared by the photo screens (q_photos_1 to 9): the sample finds, the country group with its map and its rows, ticks, the teardrop, the sheet.
SAMPLE NUMBERS  before: 19 countries, 23 states, 6 cities. Found: 38 clear places in 13 countries, 4 doubtful. After: 19, 23, 44."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
from y_first_launch_places import *
from q_photos_pics import pic
import m_tiles as MT, y_places_common as YP
import q_places_common as QP, q_places_regions as QR      # the Places tab's own head, and Canada's conic map
import q_globe as QG                                       # its teardrop is the one outline of the app
def _air(k=.04):
    """A little more air after a figure that ends in 1 ("21 places"), as in Places (q_places_list_common); does nothing once the kit does it itself."""
    import re, importlib; KT = importlib.import_module('kit.text')
    if getattr(KT, 'airy', False): return
    was = KT._layout; at = re.compile(r'(?<!\d\d\d)1 (?=[a-z])')
    def layout(txt, f, tnum):
        ids, xs, w = was(txt, f, tnum)
        for m in at.finditer(txt): xs = [v + k * (i >= m.end()) for i, v in enumerate(xs)]; w += k
        return ids, xs, w
    KT._layout, KT.airy = layout, True
_air()
OUT = '/mnt/project-files/mockups/v9/photos/'; TMP = '/home/user/v2/out/v9/photos/'; NAVY = YP.NAVY_CARD
_old = MT._cached
def _mine(key, make):
    a = MT.CACHE
    if '-q' not in key[1]: return _old(key, make)
    MT.CACHE = TMP + 'tiles_'
    try: return _old(key, make)
    finally: MT.CACHE = a
MT._cached = _mine

# country -> (name, date, picture); latest first, as on the Places tab. Only the groups that are on screen need rows; the rest is counted.
FOUND = dict(
    peru=[('Cusco', 'Nov 2026', 'terraces'), ('Puno', 'Nov 2026', 'reeds'), ('Huaraz', 'May 2022', 'andes')],
    morocco=[('Marrakech', 'Oct 2026', 'minaret'), ('Essaouira', 'Oct 2026', 'boats'), ('Fes', 'Oct 2026', 'door')],
    united_kingdom=[('London', 'Jul 2026', 'lamp'), ('Bath', 'Jul 2026', 'window'), ('Edinburgh', 'Jul 2016', 'castle'), ('York', 'Jul 2016', 'paper')],
    canada=[('Banff', 'Aug 2022', 'lake'), ('Vancouver', 'Aug 2022', 'harbour'), ('Victoria', 'Aug 2022', 'lighthouse')])
OTHERS = dict(brazil=3, mexico=3, iceland=3, portugal=4, united_states=4, costa_rica=2, bahamas=1, germany=2, japan=3)
N = sum(map(len, FOUND.values())) + sum(OTHERS.values()); COUNTRIES_N = len(FOUND) + len(OTHERS); assert (N, COUNTRIES_N) == (38, 13)
BEFORE, AFTER = (19, 23, 6), (19, 23, 6 + N)
DOUBT = [('Dublin', 'Ireland · 2016', 'One photo, at the airport', 'wing', 'ireland', (53.35, -6.26)), ('Geneva', 'Switzerland · 2018', 'Right on the French border', 'jet', 'switzerland', (46.2, 6.14)),
         ('Frankfurt', 'Germany · 2023', 'Two photos, one hour apart', 'corner', 'germany', (50.11, 8.68)), ('Coimbra', 'Portugal · 2023', 'Only one photo from here', 'hilltown', 'portugal', (40.21, -8.43))]


def photo(s, name, x, y, w, h=None, r=12, a=1., line=.18):
    h = h or w; p = rrect(x, y, w, h, r); im = pic(name); c = s.c; c.save(); c.clipPath(p, True); d = max(w, h)
    c.drawImageRect(im, skia.Rect.MakeXYWH(x + (w - d) / 2, y + (h - d) / 2, d, d), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True, Alphaf=a))
    if line: c.drawPath(p, paint(WHITE, line, stroke=1.4))
    c.restore(); s.changed()


STEM = 2.28                                                # the globe's marker: its head's centre stands 2.28 radii above the tip
def drop_path(r, tip=STEM, e=0.):
    """The app's one pointed teardrop (the globe's own outline), its tip at 0, 0 and its head r wide."""
    return QG._tear(0, 0, r, tip, e)


def teardrop(s, x, y, r, col=WHITE, dot=0xFF14161B, shade=.45, edge=0xFF14161B, ew=None):
    """A coloured marker standing on x, y: the globe's marker in a continent's colour, with the same hairline."""
    c = s.c; p = drop_path(r); c.save(); c.translate(x, y)
    c.drawOval(skia.Rect.MakeXYWH(-r * .8, -r * .3, r * 1.9, r * .75), paint(T.BLACK, shade, blur=r * .22)); ew = ew or max(.5, r * .042)
    if edge is not None: c.drawPath(drop_path(r, e=ew), paint(edge, .92))
    c.drawPath(p, paint(col)); c.drawCircle(0, -r * STEM, r * .40, paint(dot)); c.restore(); s.changed()


def tick_disc(s, cx, cy, on=True, col=WHITE, d=26):
    if on: s.c.drawCircle(cx, cy, d / 2, paint(col)); check(s, cx, cy + .3, 5.4 * max(1, d / 28), INK, 2.6 * max(1, d / 28))
    else: s.c.drawCircle(cx, cy, d / 2 - 1, paint(T.BLACK, .22)); s.c.drawCircle(cx, cy, d / 2 - 1, paint(WHITE, .62, stroke=2))
    s.changed()


HEADH, ROWH, PH = QP.BAR_H, 60, 50                         # a group's head is the Places tile's own; a row; a photo
SX, TX = QP.SX, QP.TX                                      # sticker centre and where words start, as in Places
TICK_X, TICK_Y = QP.ARROW, QP.BAR_H / 2                   # where Places has its arrow


def head_map(s, k, x, y, w, h, melt=30, big=False):
    """The Places bar's own map, whose lower edge melts into the card. Returns project."""
    F = MT.FRAMING[k]; args = (F['lat'], F['lon'], F['k'], F['cx'], 39, F['line']); n = MT._rgb('#%06X' % (NAVY & 0xFFFFFF))
    def make():
        img, _ = MT._map(k, w, h, *args); py = (np.arange(img.shape[0]) + .5) / 3; t = np.clip((py - (h - melt)) / melt, 0, 1); t = (t * t * (3 - 2 * t))[:, None, None]; img = img * (1 - t) + n * t
        px = (np.arange(img.shape[1]) + .5) / 3; full, clear = {'peru': (238, 272), 'brazil': (206, 226)}.get(k, (160, 226)); t = (MT._ramp(px, full, clear) * .97)[None, :, None]; return img * (1 - t) + n * t
    im = MT._cached((k, f'head-q{w:g}x{h:g}', args, melt), make); s.c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True)); s.changed()
    q = float(np.cos(np.radians(args[0]))); return lambda la, lo: (x + args[3] + (lo - args[1]) * q * args[2], y + 39 - (la - args[0]) * args[2])


def badge(s, cx, cy, on, col, ground_=NAVY):
    """The tick sits on the photo's corner, as when you pick photos on the phone; the map keeps the right half to itself."""
    s.c.drawCircle(cx, cy, 14.6, paint(ground_)); s.changed()
    if on: s.c.drawCircle(cx, cy, 12, paint(col)); check(s, cx, cy + .3, 5, INK, 2.5)
    else: s.c.drawCircle(cx, cy, 11, paint(WHITE, .10)); s.c.drawCircle(cx, cy, 11, paint(WHITE, .9, stroke=2))
    s.changed()


def find_row(s, y, name, sub, picture, on, col, line=False, x=MARGIN, end=RIGHT - 12, ground_=NAVY, lit=None):
    m = y + ROWH / 2; px = x + SX - PH / 2
    if line: hairline(s, x + TX, end, y)
    photo(s, picture, px, m - PH / 2, PH, a=1 if on or lit else .62); badge(s, px + PH - 5, m + PH / 2 - 5, on, col, ground_)
    put(s, name, x + TX, m - 2.6, 'body', strong=True); text(s, sub, x + TX, m + 17.4, color=T.rgba(WHITE, .82), **TYPE['caption']); s.changed()      # not put(): a date alone would get equal-width figures, and their zero has a slash


def group_h(n): return HEADH + n * ROWH + 8


BOX = dict(peru=(226, 60, 354, 262), morocco=(222, 66, 366, 254), united_kingdom=(226, 60, 350, 320), canada=(220, 66, 432, 300))      # where each country and its markers must fit
def group(s, k, y, on=True):
    """One country, drawn as the Places tab draws an opened one: its map at the right with a marker for every find, its cities at the left. The tick in the
    head answers for the whole group."""
    R = FOUND[k]; h = group_h(len(R)); col = MT.CONTINENT_COLOUR[k]; c0 = MT._cached; MT._cached = lambda key, make: c0((key[0], key[1] + '-q', *key[2:]), make)
    pr = canada_map(s, y, h) if k == 'canada' else MT.tile_open(s, k, MARGIN, y, CONTENT_W, h, pins=False, box=BOX[k]); MT._cached = c0
    YP._quiet_left(s, MARGIN, y, CONTENT_W, h, RADIUS.card, 180, 240 if k != 'canada' else 226, .96); at = {q['name']: pr(q['lat'], q['lon']) for q in MT.tile_cities(k)}
    stand(s, [at[r[0]] for r in R], 18); QP.bar_words(s, k, y, f"{len(R)} {'city' if len(R) == 1 else 'cities'}")
    s.c.drawCircle(TICK_X, y + TICK_Y, 19.6, paint(NAVY, .8)); tick_disc(s, TICK_X, y + TICK_Y, on, col, 36)
    for i, r in enumerate(R): find_row(s, y + HEADH + i * ROWH, *r, on, col, line=i > 0, end=MARGIN + 206)
    return y + h


def canada_map(s, y, h):
    """Canada as Places opens it: the conic map, the provinces the photos were taken in lit, the others in their dark tint."""
    pr, back, _ = QR.fit('canada', BOX['canada']); n = MT._rgb('#%06X' % (NAVY & 0xFFFFFF)); W_ = CONTENT_W; been = tuple(sorted({QR.IN[r[0]] for r in FOUND['canada']}))
    def shades(img): py = (np.arange(img.shape[0]) + .5) / 3; t = (MT._ramp(py, 46, 104) * .86)[:, None, None]; return img * (1 - t) + n * t
    QR.show(s, 'canada', f'-qconic2{BOX["canada"]}{been}', MARGIN, y, W_, h, lambda: QR.surface('canada', W_, h, pr, back, been, shades, edge=1.2, least=12), RADIUS.card)
    return lambda la, lo: tuple(float(v) + d for v, d in zip(pr(la, lo), (MARGIN, y)))


stand = QP.stand                                           # the same markers, and the same rule for close ones, as an opened country in Places


def sheet(s, top, dim=.60):
    """A sheet that rises over the screen it came from. Like the date, place and Settings sheets it ends at y 849, clear of the home indicator."""
    s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(T.rgba(GROUND, dim))); s.changed(); box = nav._sdf
    glass(s, 8, top, 386, 849 - top, RADIUS.sheet, sdf=lambda X, Y, W, H, rt, rb: box(X, Y, W, H, RADIUS.sheet, RADIUS.sheet_bottom))
    s.c.drawPath(capsule(201 - 18, top + 7, 36, 5), paint(WHITE, .38)); s.changed()


def text_button(s, label, cy, x=201):
    """The quiet way out under a white button: words alone, 44 of touch height."""
    put(s, label, x, cy + 6, 'body', WHITE, 'center', strong=True)


def finish(s, name): nav.report(); save(s, OUT + name)

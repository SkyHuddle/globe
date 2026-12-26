"""The passport, v9: a navy ground with a glow, the open page drawn as a book, a share button on every open page, the small flat world, the wall's stickers.
Ground, book, cloth and backing paper are in q_kit_book.py, the closed cover in q_kit_cover.py (reached by cover()); both come with this module.

    s = page8(n)          one open page (1 Overview, 2 Countries, 3 United States) with everything but its content; end8(s, name) finishes and saves it
    s = cover()           the closed book; put your words under it at LINE_Y, then end8(...)
    waiting_strip(...)    the "sticker is waiting" paper with its two lines; the sticker and the button are the caller's

A flow that brings its own ground by filling the screen with GROUND8 gets the real navy ground: page7() sees the flat fill and paints the glow over it.
Nothing drawn after the words may sit on the lifted corner: chrome(), toast() and every other piece of kit glass finish the page first (u_kit._finish)."""
from y_passport_common import *
import y_passport_common as Y7
from passport.util import ISO, CONT
OUT8 = '/mnt/project-files/mockups/v9/passport/'; SCR = '/home/user/v2/out/v9/passport/'
from q_kit_book import navy_ground, navy_pixels, cloth, open_book, page_shape, fold_shade, paper_strip, strip_shape, PAGE, PAPER, NAVY_FLAT, NAVY_EDGE, NAVY_GLOW, NAVY_SHADE, NAVY_DOT, NAVY_VEIL
VIOLET = NAVY_FLAT                                            # the old name, for scripts that still ask for it: the violet itself (1B1444) is gone
def dark_of(col, k=.24):
    """A continent's colour taken down until white type and the cobalt rim both hold on it."""
    r, g, b = [(col >> n & 255) for n in (16, 8, 0)]; return 0xFF000000 | int(r * k + 6) << 16 | int(g * k + 4) << 8 | int(b * k + 6)
NEWEST = dark_of(COL['NA'], .30)                               # Bahamas, Apr 2025: North America's coral
GROUND8 = NAVY_FLAT                                           # as one flat colour; the ground itself is navy_ground(s)
def cover(*a, **k): from q_kit_cover import cover as f; return f(*a, **k)

def share_button(s): round_button(s, 'export', 364, 84)

# ---------- the frame, put right after the strict audit (26 Dec): book 10 from both edges, header 10 above and below, one line of text under the book ----------
OUTER = (10, 114, 392, 707); LINE_Y = 754                     # LINE_Y: the baseline of whatever stands under the book (page links, a hint)
def page7(n):
    """An open page: ground, "Cover", the book, its header. It asks y_passport_common for ground, cover_button, header and pager, so a flow can still swap them."""
    s = new_screen(); Y7.ground(s); a = s.snapshot(); own = [int(v) for v in a[1300, 9, :3]]; s.changed()
    if 0xFF000000 | own[0] << 16 | own[1] << 8 | own[2] == GROUND8: navy_ground(s)
    Y7.cover_button(s); open_book(s, corner=n != 2, rule=(L, R, PY0 + 42, PY0 + 44), centre=(PX0 + PW * .56, PY0 + 440))
    Y7.header(s, NAMES3[n - 1], PY0 + 21); s.changed(); WORDS.clear(); COVERS.clear(); INKED.clear(); Y7.pager(s, n); return s
def pager(s, n):
    """Three dots in the middle; each side names the page it turns to (44 high, from the margin). VoiceOver says "page 2 of 3"."""
    m = LINE_Y - 5.4; x = 201 - (18 + 6 + 6 + 12) / 2
    for i in range(3): q = 18 if i == n - 1 else 6; s.c.drawPath(rrect(x, m - 3, q, 6, 3), paint(WHITE if i == n - 1 else NAVY_DOT)); x += q + 6
    s.changed()
    if n > 1: icon(s, 'caret-left', 20, m, 15, WHITE, weight='bold'); s.changed(); say(s, NAMES3[n - 2], 32, LINE_Y, 'caption', TEXT_2)
    if n < 3: icon(s, 'caret-right', 382, m, 15, WHITE, weight='bold'); s.changed(); say(s, NAMES3[n], 370, LINE_Y, 'caption', TEXT_2, 'right')
Y7.page7, Y7.pager, Y7.OUTER, Y7.LINE_Y = page7, pager, OUTER, LINE_Y

# ---------- the stickers on the wall: a folded corner means "this one has a photo" and nothing else (q_passport_flat.py makes the pictures) ----------
import c_passport_common as K_, b_stick_it_in_common as B_
HOLDS = {'portugal'}                                          # which stickers hold a photo in the sample data; empty it for a wall from before the first photo
@lru_cache(None)
def _art(f): return skia.Image.open(f).withDefaultMipmaps()
def flat_art(k, was=K_.body):
    if k in ('japan', 'united_states'): return _art(SCR + f'flat_{k}.png')
    return _art(SCR + 'fold_portugal.png') if k == 'portugal' and k in HOLDS else was(k)
K_.body = B_.body = flat_art

def page8(n, bg=None):
    bg = GROUND8 if bg is None else bg; keep = Y7.ground, Y7.cover_button
    def g(s): (navy_ground(s) if bg == GROUND8 else s.c.clear(bg)); s.changed()
    def both(s): keep[1](s); share_button(s)
    Y7.ground, Y7.cover_button = g, both
    try: return page7(n)
    finally: Y7.ground, Y7.cover_button = keep

def end8(s, name, folder=OUT8, dot=None):
    s.changed(); chrome(s, 2, dot=dot); status_bar(s); home_indicator(s); nav.report(); print(s.save(folder + name))

def waiting_strip(s, title, sub, tx=88, rect=(16, 719, 370, 60)):
    """One backing paper for whatever waits: 12 under the book, 12 above the bar. A bold line and a quiet one from tx. -> where the words end."""
    x, y, w, h = rect; end = tx + max(wide(title, 'caption', True), wide(sub, 'caption')); paper_strip(s, x, y, w, h, plain=(tx - 7, x + w)); m = y + h / 2
    say(s, title, tx, m - 4.6, 'caption', INK, strong=True); say(s, sub, tx, m + 15.4, 'caption', INK_2); return end

# ---------- the flat world, Robinson (Equal Earth pressed Greenland and Iceland flat at this size) ----------
_X = (1, .9986, .9954, .99, .9822, .973, .96, .9427, .9216, .8962, .8679, .835, .7986, .7597, .7186, .6732, .6213, .5722, .5322)
_Y = (0, .062, .124, .186, .248, .31, .372, .434, .4958, .5571, .6176, .6769, .7346, .7903, .8435, .8936, .9394, .9761, 1)
def flat(lon, lat):
    from scipy.interpolate import CubicSpline
    a = np.arange(0, 91, 5); return .8487 * np.radians(lon) * CubicSpline(a, _X)(np.abs(lat)), 1.3523 * np.sign(lat) * CubicSpline(a, _Y)(np.abs(lat))
@lru_cache(None)
def world_rings():
    d = json.load(open('/home/user/v2/node_modules/world-atlas/countries-50m.json')); (sx, sy), (tx, ty) = d['transform']['scale'], d['transform']['translate']
    arcs = [np.cumsum(np.array(a, float), 0) * (sx, sy) + (tx, ty) for a in d['arcs']]; back = {v: k for k, v in ISO.items()}; out = []
    for g in d['objects']['countries']['geometries']:
        if g.get('id') == '010': continue                     # Antarctica: nobody's colour here, and leaving it out gives the rest a third more room
        polys = g.get('arcs', []) if g['type'] == 'MultiPolygon' else [g['arcs']] if g['type'] == 'Polygon' else []
        for poly in polys:
            R_ = []
            for ring in poly:
                r = np.concatenate([arcs[i] if i >= 0 else arcs[~i][::-1] for i in ring]); r = r[np.r_[True, np.abs(np.diff(r, axis=0)).sum(1) > 0]]
                if len(r) > 3: lo = r[:, 0] - 360 * np.cumsum(np.r_[0, np.round(np.diff(r[:, 0]) / 360)]); R_.append(np.stack([lo, r[:, 1]], 1))      # unwrapped at the date line
            if R_ and R_[0][:, 0].mean() < (-168 if g.get('id') == '643' else -181): R_ = [r + (360, 0) for r in R_]
            if R_ and g.get('id') == '840' and R_[0][:, 0].mean() > 0: R_ = [r - (360, 0) for r in R_]
            if not R_: continue
            iso = back.get(g.get('id')); a = R_[0]
            if iso == 'NLD' and a[0, 1] < 40: iso = None
            if iso == 'FRA' and not (-6 < a[0, 0] < 11 and 40 < a[0, 1] < 52): iso = None      # French Guiana and the islands are not France's sticker
            if iso == 'USA' and (a[:, 0].mean() < -141 or (a[:, 0].mean() < -129.5 and a[:, 1].mean() > 54.5)): iso = 'USA+'      # Alaska and Hawaii are not among the 23 states, so they stay unlit like the rest
            out.append((iso, R_))
    return out
QUIET, SHORE = 0xFFC9BFA8, CREAM
def world(s, x0, x1, y0, visited, top=83.7, foot=-55.5, dots=('BHS',)):
    """Unvisited land one quiet paper tone, visited land in its continent's colour with thin paper borders. Returns its lower edge."""
    W0 = 2 * flat(np.array([180.]), np.array([0.]))[0][0]; k = (x1 - x0) / W0; yt = flat(np.array([0.]), np.array([top]))[1][0]; yf = flat(np.array([0.]), np.array([foot]))[1][0]; cx = (x0 + x1) / 2
    def path(R_):
        p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
        for r in R_: x, y = flat(r[:, 0], r[:, 1]); p.addPoly([skia.Point(float(cx + a * k), float(y0 + (yt - b) * k)) for a, b in zip(x, y)], True)
        return p
    L_ = [(iso if iso in visited else None, path(R_)) for iso, R_ in world_rings()]; e = lambda w: paint(SHORE, stroke=w)
    s.c.save(); s.c.clipRect(skia.Rect.MakeLTRB(PX0 + 14, y0 - 3, PX0 + PW - 3, y0 + 190))
    for iso, p in L_:
        if not iso: s.c.drawPath(p, paint(QUIET))
    for iso, p in L_:
        if not iso: s.c.drawPath(p, e(.4))
    big = lambda p: p.getBounds().width() > 9
    for iso, p in L_:
        if iso:
            s.c.drawPath(p, paint(COL[CONT[iso]]))
            if not big(p): s.c.drawPath(p, paint(COL[CONT[iso]], stroke=.9))      # islands and small countries a touch fuller, or they vanish
    for iso, p in L_:
        if iso and big(p): s.c.drawPath(p, e(.85))              # paper-coloured, so it shows only where land meets land
    s.c.restore()
    for iso in dots:
        if iso in visited: la, lo = {'BHS': (24.6, -76.6)}[iso]; x, y = flat(np.array([lo]), np.array([la])); a, b = cx + x[0] * k, y0 + (yt - y[0]) * k; s.c.drawCircle(a, b, 3.6, paint(SHORE)); s.c.drawCircle(a, b, 2.5, paint(COL[CONT[iso]]))
    s.changed(); return y0 + (yt - yf) * k

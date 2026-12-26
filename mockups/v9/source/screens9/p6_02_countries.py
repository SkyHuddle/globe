"""Passport booklet, page 2 of 3: Countries, the "Real vinyl" sticker collection. One page that scrolls inside the booklet.
python3 /home/user/v2/screens9/p6_02_countries.py          -> 02-page-countries.png, 02b-page-countries-scrolled.png, 02-countries-full.png
The content is drawn once, 322 pt wide, on a clear surface at 3x; each screen shows it through the page, faded at the header rule and the bottom margin.
Rule: rows of three (middle one dropped) alternate with rows of two that hold a round entry stamp; every row slides up until it is GAP pt from what is
above it. Latest visit first. Dates: passport/data.py (VISITS, their returns, STATE_VISITS, TRIPS)."""
import sys, os; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
from datetime import date, timedelta
from p4_booklet_common import *
from passport.data import STATE_VISITS, TRIPS
from scipy import ndimage as ndi
from PIL import Image
import vinyl

DIR = '/home/user/v2/out/v9/v3/booklet3/'; CACHE = '/home/user/v2/out/v3/p6/'
WIDE, M, Q = 322, 24, 3                                   # content width; side margin of the offscreen surface; pixels a point
KEY = dict(USA='united_states', CAN='canada', MEX='mexico', CRI='costa_rica', BHS='bahamas', COL='colombia', PER='peru', BRA='brazil', GBR='united_kingdom', FRA='france',
           ISL='iceland', ITA='italy', ESP='spain', PRT='portugal', NLD='netherlands', DEU='germany', GRC='greece', MAR='morocco', JPN='japan')
CONT = [('NA', 'North America', 'USA CAN MEX CRI BHS'), ('SA', 'South America', 'COL PER BRA'), ('EU', 'Europe', 'GBR FRA ISL ITA ESP PRT NLD DEU GRC'), ('AF', 'Africa', 'MAR'), ('AS', 'Asia', 'JPN')]
assert set(KEY) == set(VISITS) and sorted(KEY.values()) == sorted(vinyl.COUNTRIES)
MONTHS = 'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'.split()
def latest(k):
    v = VISITS[k]; d = [v['first_date']] + [r['date'] for r in v['returns']] + [t['start'] for t in TRIPS.values() if t['country'] == k]
    return max(d + [u['first_date'] for u in STATE_VISITS.values()] * (k == 'USA'))
def month(k): y, m, _ = latest(k).split('-'); return f'{MONTHS[int(m) - 1]} {y}'
def nice(iso): y, m, d = iso.split('-'); return f'{int(d)} {MONTHS[int(m) - 1]} {y}'
def reached(k, place):
    """First trip: its first date plus the nights slept before this place."""
    n = 0
    for p in VISITS[k]['places']:
        if p[3] == place: return nice((date.fromisoformat(VISITS[k]['first_date']) + timedelta(days=n)).isoformat())
        n += p[2]
GROUP = {q: sorted(v.split(), key=latest, reverse=True) for q, _, v in CONT}
TILT = [-4, 3, -2, 5, -5, 2, 4, -3]                       # the fixed rule: turn by place in the collection
GAP, DROP3, DROP2 = 7, 26, 20

def sticker(k, w, tilt):
    """The sticker as an image with room for its shadow, centred, at 3x; made once."""
    p = f'{CACHE}{KEY[k]}-{w}-{tilt}.png'; n = int(w * 1.9)
    if not os.path.exists(p):
        S = skia.Surface(n * Q, n * Q); c = S.getCanvas(); c.clear(0); c.scale(Q, Q); c.translate(n / 2, n / 2); c.rotate(tilt); vinyl.draw(c, KEY[k], 0, 0, w); S.makeImageSnapshot().save(p, skia.kPNG)
    im = skia.Image.open(p); a = im.toarray(); return im, a, n

class Pad:                                                # what put() and entry_stamp() need of a Screen
    def __init__(s, h): s.h = h; s.S = skia.Surface(int((WIDE + 2 * M) * Q), int(h * Q)); s.c = s.S.getCanvas(); s.c.clear(0); s.c.scale(Q, Q); s.c.translate(M, 0)
    def changed(s): pass

H = 2100
s = Pad(H); busy = np.zeros((H * Q, (WIDE + 2 * M) * Q), bool); names, art = [], []      # busy: ink so far; names: (what, mask box)
def solid(a): return a[..., 3] > 225
def stamp_mask(mask, x, y):
    h, w = mask.shape; return (slice(int(round(y * Q)), int(round(y * Q)) + h), slice(int(round((x + M) * Q)), int(round((x + M) * Q)) + w))
def clipd(busyarr, sl, mask):
    x0, x1 = sl[1].start, sl[1].stop; W_ = busyarr.shape[1]; l, r = max(0, -x0), mask.shape[1] - max(0, x1 - W_); return (sl[0], slice(x0 + l, x0 + r)), mask[:, l:r]

def place(row, y):
    """row: [(iso, cx, w, tilt, drop)]; y: tops start here. Slides down from y until clear of busy by GAP. Returns the pieces."""
    items = []
    for k, cx, w, t, drop in row:
        im, a, n = sticker(k, w, t); m = solid(a); yy, xx = np.nonzero(m); top = yy.min() / Q; bot = yy.max() / Q; items.append([k, cx, w, t, drop, im, m, n, top, bot, a])
    near = ndi.binary_dilation(busy, iterations=GAP * Q) if busy.any() else busy; dy = 0
    def hit(dy):
        for k, cx, w, t, drop, im, m, n, top, bot, a in items:
            sl, mm = clipd(busy, stamp_mask(m, cx - n / 2, y + dy + drop - top), m)
            if (near[sl] & mm).any(): return True
    while hit(dy): dy += 1
    out = []
    for k, cx, w, t, drop, im, m, n, top, bot, a in items: out.append(dict(k=k, cx=cx, cy=y + dy + drop - top + n / 2, w=w, t=t, im=im, m=m, n=n, half=bot - n / 2, a=a))
    return out

LOG, HEADS = [], {}
def lay(ps):
    c = s.c
    for p in ps:
        x, y, n = p['cx'] - p['n'] / 2, p['cy'] - p['n'] / 2, p['n']; x = round(x * Q) / Q; y = round(y * Q) / Q
        c.drawImageRect(p['im'], skia.Rect.MakeXYWH(x, y, n, n), skia.SamplingOptions(skia.FilterMode.kLinear)); full = np.zeros_like(busy); sl, mm = clipd(busy, stamp_mask(p['m'], x, y), p['m']); full[sl] = mm
        rgb = p['a'][..., :3].astype(int); inkm = p['m'] & (rgb.min(-1) < 225); low = np.zeros_like(inkm); lo = np.nonzero(p['m'])[0]; cut = int(lo.max() - .36 * (lo.max() - lo.min())); low[cut:] = inkm[cut:]
        for o in LOG:
            if o['name'].any() and (o['name'] & full).any(): print('   NAME ZONE of', o['k'], 'under', p['k'], (o['name'] & full).sum(), 'px')
        nm = np.zeros_like(busy); sl, l2 = clipd(busy, stamp_mask(low, x, y), low); nm[sl] = l2; LOG.append(dict(k=p['k'], name=nm, full=full)); busy[:] |= full
CAPS = []
def caption(p, dx=0, dy=0):
    """The latest month, flat cobalt ink, turned with the sticker."""
    a = math.radians(p['t']); t = month(p['k']); c = s.c; c.save(); c.translate(p['cx'], p['cy']); c.rotate(p['t'])
    # lowest solid row in the sticker's own frame, near its middle
    m = p['m']; ys, xs = np.nonzero(m); u, v = xs / Q - p['n'] / 2, ys / Q - p['n'] / 2; r = v * math.cos(a) - u * math.sin(a); q = u * math.cos(a) + v * math.sin(a); low = np.percentile(r[abs(q) < 34], 99.95); foot = q[r > low - 16]; dx = (np.percentile(foot, 1) + np.percentile(foot, 99)) / 2     # centred on the sticker's foot
    f = font(12, 105, 750); base = low + 5 + 12 * CAP; b = ink_bounds(t, f); put(s, t, dx, base + dy, f, COVER, 'c'); M_ = c.getTotalMatrix(); pts = M_.mapPoints([skia.Point(x, y) for x, y in ((dx - b.width() / 2, base + dy + b.top()), (dx + b.width() / 2, base + dy + b.top()), (dx + b.width() / 2, base + dy), (dx - b.width() / 2, base + dy))]); c.restore()
    im = Image.new('1', (busy.shape[1], busy.shape[0])); from PIL import ImageDraw; ImageDraw.Draw(im).polygon([(z.x(), z.y()) for z in pts], fill=1); w = np.array(im)
    for o in LOG:
        if (o['full'] & w).any(): print('   CAPTION', p['k'], 'over', o['k'])
    CAPS.append(w); busy[:] |= w

def head(q, name, n, y, x=0, right=False):
    """The Overview's continent chip, and the name beside it."""
    HEADS[q] = y; w, h = (WIDE - 36) / 7, 23; f = font(18, 110, 750); tw = ink_bounds(name, f).width(); x = WIDE - w - 10 - tw if right else x
    s.c.drawPath(rrect(x, y, w, h, 7), paint(COL[q])); put(s, str(n), x + w / 2, y + h / 2 + 15 * CAP / 2, font(15, 105, 800), INK, 'c'); put(s, name, x + w + 10, y + h / 2 + 18 * CAP / 2, f, INK)
    ratio('chip ' + q, INK, COL[q]); X0 = int((x + M) * Q); busy[int(y * Q):int((y + h) * Q), X0:X0 + int((w + 10 + tw) * Q)] = True; return y + h

def bottom(): return np.nonzero(busy.any(1))[0].max() / Q
def ring(cx, cy, *a): entry_stamp(s, cx, cy, a[0], a[1], a[2], 'ring', a[3], r=43)

def build():
    base = 30 * CAP; put(s, 'Countries', 0, base, font(30, 112.5, 800), INK, hang=.5); put(s, '19 countries · 5 continents', 0, 42, font(14, 100, 600), SOFT)
    ratio('title', INK, CREAM); ratio('quiet text', SOFT, CREAM); ratio('dates', COVER, CREAM); busy[:43 * Q, M * Q:M * Q + 210 * Q] = True
    A, Bm, i = 110, 117, [0]
    def tilt(): i[0] += 1; return TILT[(i[0] - 1) % 8]
    def three(ks, y, up=False):
        r = [(k, cx, A, tilt(), d) for k, cx, d in zip(ks, (A / 2 - 3, WIDE / 2, WIDE - A / 2 + 3), (DROP3, 0, DROP3) if up else (0, DROP3, 0))]; ps = place(r, y); lay([ps[1], ps[0], ps[2]]); [caption(p) for p in ps]; return ps
    def two(ks, y, stamp=None, flip=False):
        r = [(k, cx, Bm, tilt(), d) for k, cx, d in zip(ks, (Bm / 2 - 2, WIDE - Bm / 2 + 2), (DROP2, 0) if flip else (0, DROP2))]; ps = place(r, y); mid = (ps[0]['cy'] + ps[1]['cy']) / 2
        if stamp and len(stamp) == 7: entry_stamp(s, WIDE / 2 + stamp[4], mid + stamp[5], *stamp[:3], tilt=stamp[3], w=stamp[6])
        elif stamp: ring(WIDE / 2 + stamp[4], mid + stamp[5], *stamp[:4])
        lay(ps); [caption(p) for p in ps]; return ps
    na, sa, eu, af, as_ = (GROUP[q] for q in ('NA', 'SA', 'EU', 'AF', 'AS')); print(GROUP)
    y = head('NA', 'North America', 5, 57); mx, bh, cr, us, ca = na
    three([mx, cr, bh], y + 9); two([us, ca], y + 80, ('Chicago', nice(VISITS['USA']['first_date']), 'red', 8, 0, -6))   # Costa Rica stands between two suns
    y = head('SA', 'South America', 3, bottom() + 20); three(sa, y + 9, up=True)
    y = head('EU', 'Europe', 9, bottom() + 22)
    two(eu[:2], y + 9, ('London', reached('GBR', 'London'), 'blue', -8, 0, 0)); three(eu[2:5], y + 80)
    two(eu[5:7], y + 200, ('Amsterdam', reached('NLD', 'Amsterdam'), 'green', 7, 0, 4), flip=True); two(eu[7:], y + 330, ('Paris', reached('FRA', 'Paris'), 'red', -7, -2, 0, 82))
    y = head('AF', 'Africa', 1, bottom() + 28); mo = place([('MAR', WIDE - 66, 134, 3, 0)], y - 23)
    entry_stamp(s, 60, y + 47, 'Marrakech', nice(TRIPS['marrakech']['start']), 'red', tilt=-5, w=112); entry_stamp(s, 118, y + 104, 'Casablanca', reached('MAR', 'Casablanca'), 'green', 'ring', 8); lay(mo); caption(mo[0])
    y0 = bottom() + 26; y = head('AS', 'Asia', 1, y0, right=True); jp = place([('JPN', 66, 134, -3, 0)], y0)
    ring(200, y + 100, 'Tokyo', reached('JPN', 'Tokyo'), 'blue', -8); entry_stamp(s, 262, y + 48, 'Kyoto', reached('JPN', 'Kyoto'), 'black', tilt=5, w=108); lay(jp); caption(jp[0])
    return bottom()

def screens(img, total):
    lo, hi = CONTENT[1], CONTENT[3]; page = hi - lo; top = total + 6 - page
    for name, off in (('02-page-countries.png', 0), ('02b-page-countries-scrolled.png', HEADS['SA'] - 5)):
        print('scroll', off, 'of', top); z = new_screen(); page_frame(z, 2, 'United States', total=3); c = z.c; c.save(); c.clipRect(skia.Rect.MakeLTRB(X + 10, Y + 44, X + W, Y + H_ - 8), True); c.saveLayer()
        c.drawImageRect(img, skia.Rect.MakeXYWH(L - M, lo - off, WIDE + 2 * M, H), skia.SamplingOptions(skia.FilterMode.kLinear))
        t0, t1 = (Y + 43, Y + 44) if off == 0 else (Y + 45, Y + 59); b0, b1 = hi - 14, hi + 2; a, b = Y + 40, Y + H_
        g = skia.GradientShader.MakeLinear([skia.Point(0, a), skia.Point(0, b)], [0, 0, 0xFF000000, 0xFF000000, 0xA8000000, 0x28000000, 0, 0], [(v - a) / (b - a) for v in (a, t0, t1, b0, b0 + 6, b0 + 11, b1, b)])
        c.drawPaint(skia.Paint(Shader=g, BlendMode=skia.BlendMode.kDstIn)); c.restore(); c.restore(); WORDS.clear(); COVERS.clear(); INKED.clear(); finish(z, DIR + name)

if __name__ == '__main__':
    from p3_booklet_open import H as H_
    total = build(); print('content height', total); print('smallest type', sorted({(round(z, 1), t) for t, _, z in WORDS})[:2]); img = s.S.makeImageSnapshot(); screens(img, total)
    F = skia.Surface((WIDE + 2 * M) * Q, int((total + 2 * M) * Q)); c = F.getCanvas(); c.clear(CREAM); c.drawImage(img, 0, M * Q); im = Image.fromarray(F.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).convert('RGB'); im.resize((im.width * 2 // 3, im.height * 2 // 3), Image.LANCZOS).save(DIR + '02-countries-full.png'); print(im.size)

"""The Passport tab at rest: the closed booklet, finished.
python3 /home/user/v2/screens9/p4_00_cover.py [out.png] [option=value ...]      (the defaults are the chosen ones)
  title 0|1    the tab's own big title above the booklet       tilt  degrees, clockwise
  line  0|1    the small line under the name                   frame none|dark|pale   the inset line round the cover
  ring  0|1    a pale outline round the globe                  crop  path of the full-resolution crop of the booklet"""
import sys, os; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import math, functools, numpy as np
from PIL import Image, ImageFont
from scipy.spatial import ConvexHull
import p3_booklet_cover as OLD
from p3_booklet_cover import *                                 # colours, contrast log, kit, stickers, nav3
from passport.util import mona, CACHE
from passport.data import IDENTITY

FOLDER = '/home/user/v2/out/v9/v3/booklet/'
OPT = dict(title=0, tilt=0., line=1, frame='pale', ring=0, crop=FOLDER + '01-cover-crop.png')
WORDS, HINT = 0xFFFFFFFF, 0xFFB4B4BD
W, H, D = 341, 485, 9.                                         # the front cover (0.70, a real passport is 0.704) and the booklet's thickness
RO, RS = 17, 7                                                 # corners: the three cut sides, and the folded side
SPINE = 20                                                     # the strip that wraps the fold
SINCE = IDENTITY['record_begins'][:4]; assert SINCE == '2014'


# ---------- type: outlines with the font's own kerning, placed on their ink ----------
@functools.lru_cache(None)
def _pil(wd, wt): mona(wd, wt); return ImageFont.truetype(f'{CACHE}/Mona-{wd}-{wt}.ttf', 1000, layout_engine=ImageFont.Layout.RAQM)

AIR = {'RT': .014, 'AS': .008}                                 # wide caps the font sets a little tight, in em
def line_path(t, size, wd, wt, track=0.0):
    """The line as one outline at 0, 0; track in em between letters only."""
    f = font(1000, wd, wt); p = _pil(wd, wt); out = skia.Path(); fe = ['-liga', '-calt']
    for i, ch in enumerate(t):
        x = p.getlength(t[:i + 1], features=fe) - p.getlength(ch, features=fe) + track * 1000 * i + 1000 * sum(AIR.get(t[j:j + 2], 0) for j in range(i))
        g = f.getPath(f.textToGlyphs(ch)[0])
        if g is not None: out.addPath(g, x, 0)
    m = skia.Matrix(); m.setScale(size / 1000, size / 1000); q = skia.Path(); (skia.Simplify(out) or out).transform(m, q); return q

def set_line(s, t, cx, y, size, wd, wt, track, col, nudge=0.0):
    q = line_path(t, size, wd, wt, track); b = q.computeTightBounds(); q.offset(cx - b.centerX() + nudge, y); s.c.drawPath(q, paint(col)); return q.computeTightBounds()


# ---------- the booklet ----------
def sweep(path, t):
    """The outline a sheet leaves when it is t points thick, seen from the lower right: its hull with itself moved by (t, t)."""
    n = skia.PathMeasure(path, True, 4); L = n.getLength(); pts = np.array([[*n.getPosTan(L * i / 1600)[0]] for i in range(1600)])
    a = np.concatenate([pts, pts + (t, t)]); a = a[ConvexHull(a).vertices]; p = skia.Path(); p.addPoly([skia.Point(float(u), float(v)) for u, v in a], True); return p

def cover_shape(x, y): return rrect(x, y, W, H, (RS, RO, RO, RS))

def booklet(s, x, y, col, frame):
    c = s.c; front = cover_shape(x, y); hull = sweep(front, D)
    c.drawPath(hull, paint(dark(col, .46)))                                              # back cover and, at the lower left, the fold that joins the two
    leaf = rrect(x + 5, y + .7, W - 5.7, H - 1.4, (2, RO, RO, 3)); edge = T.mix(CREAM, INK, .34)   # the pages, trimmed a hair inside the covers
    for t, k in ((7.0, CREAM), (5.35, edge), (4.85, CREAM), (3.2, edge), (2.7, CREAM)): c.drawPath(sweep(leaf, t), paint(k))
    c.drawPath(sweep(front, 1.15), paint(dark(col, .46)))                                 # the front cover has a thickness too
    c.drawPath(front, paint(col))
    c.save(); c.clipPath(front, True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, SPINE, H), paint(dark(col, .20)))
    c.drawRect(skia.Rect.MakeXYWH(x + SPINE - 1, y, 1, H), paint(dark(col, .50)))         # the crease: one dark line, one light one where the board turns up
    c.drawRect(skia.Rect.MakeXYWH(x + SPINE, y, 2 / 3, H), paint(T.mix(col, WHITE, .045)))
    c.restore()
    if frame != 'none':
        i = 11; q = rrect(x + SPINE + i, y + i, W - SPINE - 2 * i, H - 2 * i, RO - 6)
        c.drawPath(q, paint(dark(col, .30) if frame == 'dark' else T.mix(col, WHITE, .24), stroke=1.33))
    return hull

def globe4(s, cx, cy, r, col, g=3.6, ring=False):
    """Belts stand for the 19 countries: what you see of each is exactly its share of the height, which on a sphere is also its share of the surface."""
    c = s.c; c.save(); q = skia.Path(); q.addCircle(cx, cy, r); c.clipPath(q, True); y = cy - r; u = (2 * r - 4 * g) / 19
    for k, n in SHARE: c.drawRect(skia.Rect.MakeLTRB(cx - r - 1, y - (2 if y < cy - r + 1 else 0), cx + r + 1, y + n * u + (2 if k == 'AS' else 0)), paint(COL[k])); y += n * u + g
    p = paint(col, stroke=g); c.drawLine(cx, cy - r - 4, cx, cy + r + 4, p)
    a, b = r * .58, r * 1.06; c.drawOval(skia.Rect.MakeLTRB(cx - a, cy - b, cx + a, cy + b), p); c.restore()                 # the meridians run past the pole, so they never clot there
    if ring: c.drawCircle(cx, cy, r + g + 1.4, paint(WHITE, stroke=2.8))


# ---------- stickers: the module's own art and die cut; only the shadow is laid here, so it falls on what is under it ----------
def silhouette(k, x, y, z, rot):
    """The sticker's white outline as an image, for its shadow."""
    q = 3; n = int(z * 1.5 * q); f = skia.Surface(n, n); e = f.getCanvas(); e.scale(q, q); stickers.draw(e, k, n / q / 2, n / q / 2, z, tilt_deg=rot, shadow=False); return f.makeImageSnapshot(), x - n / q / 2, y - n / q / 2, n / q

def cast(c, im, dy, blur, col, al):
    p = skia.Paint(AntiAlias=True, ImageFilter=skia.ImageFilters.Blur(blur, blur), ColorFilter=skia.ColorFilters.Blend(T.rgba(col, al), skia.BlendMode.kSrcIn))
    c.drawImageRect(im[0], skia.Rect.MakeXYWH(im[1] + dy * .35, im[2] + dy, im[3], im[3]), skia.SamplingOptions(skia.FilterMode.kLinear), p)

def stick(s, L, under):
    """under: the outline of the booklet. On it, and on the stickers below, the shadow is tight; past its edge there is only the deep ground."""
    c = s.c; full = skia.SamplingOptions(skia.FilterMode.kLinear); low = []
    for k, x, y, z, rot in L:
        im = silhouette(k, x, y, z, rot); c.saveLayer(None, None); cast(c, im, .5, .5, 0xFF080B2A, .34); cast(c, im, 3.0, 2.7, 0xFF080B2A, .42)
        c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kDstIn)); c.drawPath(under, paint(WHITE))             # keep it only where there is something close below
        for a in low: c.drawImageRect(a[0], skia.Rect.MakeXYWH(a[1], a[2], a[3], a[3]), full, skia.Paint())
        c.restore(); c.restore(); low.append(im); stickers.draw(c, k, x, y, z, tilt_deg=rot, shadow=False)

# key, centre from the cover's top left, size, angle; first one lies lowest
STICK = [('mexico_city', 28, 136, 92, -10), ('rio', 325, 391, 82, 10), ('lisbon', 319, 321, 86, 7), ('kyoto', 33, 379, 102, -8)]


def main(out=FOLDER + '01-cover.png', **o):
    o = {**OPT, **o}; tl = int(o['title']); col = COVER; s = Screen(bg=GROUND); c = s.c
    x = round((402 - W - D) / 2 * 3) / 3; y = 117 if tl else 82
    k = .95 if tl else 1.
    if tl: title(s)
    under = sweep(cover_shape(x, y), D); L = [(a, x + u, y + v, z, r) for a, u, v, z, r in STICK]
    c.save(); c.translate(201, y); c.scale(k, k); c.translate(-201, -y); c.rotate(float(o['tilt']), x + (W + D) / 2, y + (H + D) / 2)
    # one grounded shadow for the whole object, stickers included
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(15 * k * 3 / 3, 15 * k * 3 / 3), ColorFilter=skia.ColorFilters.Blend(T.rgba(T.BLACK, .85), skia.BlendMode.kSrcIn)))
    c.translate(3, 17); c.drawPath(under, paint(WHITE))
    for a in L: im = silhouette(*a); c.drawImageRect(im[0], skia.Rect.MakeXYWH(im[1], im[2], im[3], im[3]))
    c.restore()
    booklet(s, x, y, col, o['frame'])
    cx = x + SPINE + (W - SPINE) / 2                                                     # the middle of the front panel, right of the crease
    a = set_line(s, 'PASSPORT', cx, y + 73, 39, 122.5, 800, .045, WORDS)
    globe4(s, cx, y + 233, 96, col, ring=int(o['ring']))
    b = set_line(s, 'SKYLER', cx, y + 413, 24, 117.5, 750, .20, WORDS)
    if int(o['line']): d = set_line(s, f'TRAVELER SINCE {SINCE}', cx, y + 438, 12.5, 112.5, 650, .14, WORDS); print('small line', d)
    print('word', a, 'name', b, 'panel', x + SPINE, x + W)
    ratio('cover words', WORDS, col); ratio('cover on ground', col, GROUND)
    for q, _ in SHARE: ratio('globe ' + q, COL[q], col)
    stick(s, L, under); c.restore(); s.changed()
    bot = y + (H + D) * k
    f = font(14, 100, 650); hb = 622 if tl else bot + 37; put(s, 'Tap to open', 201, hb, f, HINT, 'c'); ratio('hint', HINT, GROUND)
    cb = hb + 76; c.save(); c.translate(0, cb - 98); counts(s); c.restore(); print('booklet', x, y, 'to', bot, 'hint', hb, 'counts', cb, cb + 20)
    nav3.tab_bar3(s, 2); add_button4(s); status_bar(s); home_indicator(s)
    print('contrast:', ', '.join(dict.fromkeys(P.RATIO))); print(s.save(out))
    if o['crop']:
        im = Image.open(out); im.crop((0, int((y - 14) * 3), 1206, int((bot + 22) * 3))).save(o['crop']); print(o['crop'])

if __name__ == '__main__':
    A = [a for a in sys.argv[1:] if '=' not in a]; main(*A, **dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a))

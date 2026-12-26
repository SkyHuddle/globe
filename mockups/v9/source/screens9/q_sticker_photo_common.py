"""One photo behind each sticker: the back of a sticker as one picture (die-cut photo, white vinyl rim, a strip of its backing paper), and the stage it
lies on. Sample data; every photo is a stand-in from assets/photos2.
    B = Back('portugal', W, photo='tram')        the sticker's own outline, mirrored, W points wide.  photo=None: whole backing paper, no photo yet
    B.lay(s, cx, cy)                             with its shadows
    stage(k)                                     the Countries page behind, sticker k lifted off it, out of focus and under plain navy darkening, so that the sticker and its photo are the only sharp things"""
import q_air                                                 # more air after a figure that ends in 1
from q_passport_common import *
import q_share_common as Q
from PIL import Image, ImageEnhance, ImageFilter
import y_passport_common as PC_, u_kit as UK_
from scenes import world_data as WD
from passport.util import CONT
OUTP = '/mnt/project-files/mockups/v9/sticker-photo/'; TMPP = '/home/user/v2/out/v9/sticker-photo/'; PHOTOS = '/home/user/v2/assets/photos2/'
PAPER, PRINT, NIGHT_ = 0xFFF7F5F0, COVER, NAVY_SHADE; TEX = 4.2          # texture pixels per point: finer than the screen's 3
SMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
NAME = dict(portugal='Portugal', japan='Japan', peru='Peru', france='France', germany='Germany', greece='Greece'); ISO3 = dict(portugal='PRT', japan='JPN', peru='PER', france='FRA', germany='DEU', greece='GRC')
def facts(k): C_ = [q for q in WD.cities() if q['country'] == ISO3[k]]; return min(q['first_year'] for q in C_), [q['name'] for q in C_]

def city_line(L_, room=262):
    """All the cities when they fit on one line; otherwise the first ones and how many are left."""
    t = ', '.join(L_); n = len(L_)
    while wide(t, 'caption') > room: n -= 1; t = ', '.join(L_[:n]) + f' and {len(L_) - n} more'
    return t

# stand-in pictures: file, and a mild grade (warmth, brightness, colour, contrast)
TRAM = '/home/user/v2/out/v9/sticker-photo/lisbon-tram'       # v9: the same stand-in street, lit again (softer sun, a lens instead of a glowing disc, a route board); source beside it in tram_src/
GATES = '/home/user/v2/out/v9/sticker-photo/japan-gates'         # v9: a path under vermilion shrine gates, drawn by the same path tracer; source in torii_src/
PIC = dict(tram=(TRAM, .012, 1.08, 1.12, 1.04), gates=(GATES, .0, 1.0, 1.0, 1.0), mountain=('recent-place', .0, 1.02, 1.12, 1.04), dusk=('viewpoint-dusk', .02, 1.22, 1.2, 1.0), cafe=('cafe-2025-12-24', .0, 1.06, 1.08, 1.02))
@lru_cache(None)
def picture_of(name):
    f, warm, br, sat, con = PIC[name]; im = Image.open((f if f[0] == '/' else PHOTOS + f) + '.png').convert('RGB'); im = ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(br)).enhance(sat)).enhance(con).filter(ImageFilter.UnsharpMask(2.2, 55, 2))
    a = np.clip(np.asarray(im).astype(np.float32) * np.array([1 + warm, 1, 1 - warm]), 0, 255).astype(np.uint8); return to_image(a)
def to_image(a, premul=False):
    if a.shape[2] == 3: a = np.dstack([a, np.full(a.shape[:2], 255, np.uint8)])
    return skia.Image.fromarray(np.ascontiguousarray(a), skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType if premul else skia.kUnpremul_AlphaType, None, True).withDefaultMipmaps()
def alpha_image(m): u = (np.clip(m, 0, 1) * 255 + .5).astype(np.uint8); return to_image(np.dstack([u] * 4), True)

@lru_cache(None)
def front_rgba(k): return np.asarray(Image.open(TMPP + f'hi_{k}.png').convert('RGBA'))

STAYS = 'Stays on your phone and in iCloud'
RIM = 8.5                                                     # the white vinyl left round the photo, for a sticker 338 wide
FIT = dict(portugal=('tram', .513, .566, 1.2), japan=('gates', .50, .52, 1.06), peru=('mountain', .52, .42, 1.12), france=('cafe', .52, .42, 1.25), germany=('dusk', .33, .50, 1.5), greece=('dusk', .40, .40, 1.3))      # photo, the point of it that lies in the middle of the window, its width over the sticker's

class Back:
    def __init__(b, k, W=338, photo=None, strip=86, fit=None, words=True, invite=False, rim=RIM):
        b.k, b.W, b.strip = k, W, strip; a = front_rgba(k)[:, ::-1]; pad = 6; tw = round(W * TEX); th = round(a.shape[0] * tw / a.shape[1]); A = np.asarray(Image.fromarray(a[..., 3]).resize((tw, th), Image.LANCZOS)).astype(np.float32) / 255
        A = np.pad(A, pad); b.A = A; b.H = th / TEX; b.pad = pad / TEX; b.w, b.h = A.shape[1] / TEX, A.shape[0] / TEX
        b.d = ndi.distance_transform_edt(A > .5).astype(np.float32); sm = ndi.gaussian_filter(b.d, 1.6 * TEX); b.rim = rim = rim * W / 338; b.sm = sm
        b.inner = np.clip((sm - rim * TEX) + .5, 0, 1); b.photo = photo; b.guide = bool(invite); b.fit = fit or FIT.get(k, (photo, .5, .5, 1.05)); b.year, b.cities = facts(k); b.mid = b.pad + (b.H - strip) * .56
        ys, xs = np.where(b.inner > .5); b.box = (xs.min() / TEX, ys.min() / TEX, xs.max() / TEX, ys.max() / TEX); b.cx = b.w / 2; b.set_words(words, invite); b.img = b.make(words, invite)
    # everything below is in points from the texture's top left corner
    def slit(b, dy=0): X0, X1 = -6, b.w + 6; y = b.pad + b.H - b.strip; return [(x, y + dy + 4.6 * math.sin((x - 10) / b.W * math.pi * 3.6) - (x / b.w - .5) * 7) for x in np.linspace(X0, X1, 110)]
    def path(b, pts, close=False): p = skia.Path(); p.addPoly([skia.Point(float(x), float(y)) for x, y in pts], close); return p
    def low(b): return b.path(b.slit() + [(b.w + 40, b.h + 40), (-40, b.h + 40)], True)
    def photo_rect(b):
        name, u, v, z = b.fit; im = picture_of(name); w = b.W * z; h = w * im.height() / im.width(); x0, y0, x1, _ = b.box; cx, cy = (x0 + x1) / 2, (y0 + b.pad + b.H - b.strip) / 2; return im, skia.Rect.MakeXYWH(cx - u * w, cy - v * h, w, h)
    def edge_path(b, inset):
        """The outline as a vector line, `inset` points inside the cut."""
        m = (b.sm > inset * TEX)[::3, ::3]; R_ = skia.Region(); rects = []
        for y in range(m.shape[0]):
            d = np.flatnonzero(np.diff(np.r_[0, m[y].astype(int), 0]))
            for i in range(0, len(d), 2): rects.append(skia.IRect.MakeLTRB(int(d[i]), y, int(d[i + 1]), y + 1))
        R_.setRects(rects); p = skia.Path(); R_.getBoundaryPath(p); pts = np.array([(q.x(), q.y()) for q in p.getPoints(p.countPoints())]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]; u = np.linspace(0, d[-1], 700, endpoint=False)
        q = np.stack([ndi.gaussian_filter1d(np.interp(u, d, pts[:, i]), 3.2, mode='wrap') for i in (0, 1)], 1) * 3 / TEX; return b.path(q, True)
    def paper(b, s, clip):
        """Backing paper: one ink, the cover's globe repeated on a slant."""
        c = s.c; c.save(); c.clipPath(clip, True); c.drawRect(skia.Rect.MakeWH(b.w, b.h), paint(PAPER)); q = paint(PRINT, .125, stroke=1.0)
        for j in range(-2, 20):
            for i in range(-2, 13):
                u, v = b.pad - 20 + i * 41 + (j % 2) * 20.5, b.pad - 10 + j * 29 + i * 3.0; g = 8.2
                if any(l - g - 3 < u < r + g + 3 and t - g - 2 < v < q_ + g + 2 for l, t, r, q_ in b.keep): continue      # no mark behind a word
                if b.guide and v < b.pad + b.H - b.strip - 4 and b.sm[min(max(int(v * TEX), 0), b.sm.shape[0] - 1), min(max(int(u * TEX), 0), b.sm.shape[1] - 1)] / TEX < b.rim + 3.5 + g + 3: continue      # nor across the dashed guide
                c.drawCircle(u, v, g, q); c.drawOval(skia.Rect.MakeLTRB(u - g * .5, v - g, u + g * .5, v + g), q); c.drawLine(u, v - g, u, v + g, q); c.drawLine(u - g * .87, v - g * .48, u + g * .87, v - g * .48, q); c.drawLine(u - g * .87, v + g * .48, u + g * .87, v + g * .48, q)
        c.restore(); s.changed()
    def make(b, words, invite):
        s = Screen(b.w, b.h, TEX, bg=0xFFFDFDFC); c = s.c; full = skia.Rect.MakeWH(b.w, b.h); ALL = skia.Path(); ALL.addRect(full); low = b.low(); lin = lambda p, q, cs, st: skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeLinear([skia.Point(*p), skia.Point(*q)], cs, st))
        if b.photo:
            c.drawRect(full, lin((0, 0), (b.w, b.h), [0x00FFFFFF, 0x00FFFFFF, 0x1A24283C], [0, .45, 1]))      # the rim: white vinyl, light from the upper left
            I = alpha_image(b.inner); groove = alpha_image(np.clip(np.exp(-((b.sm - b.rim * TEX) / (.55 * TEX)) ** 2), 0, 1) * .34)
            c.saveLayer(); im, r = b.photo_rect(); c.drawImageRect(im, r, SMP)
            for x, w, al in ((.30, .085, .13), (.42, .024, .15)):                                    # the same two streaks of gloss the fronts have
                X = b.w * x; W_ = b.w * w; t = b.h * .34; c.drawPath(b.path([(X + t, -4), (X + W_ + t, -4), (X + W_ - t * .55, b.h + 4), (X - t * .55, b.h + 4)], True), lin((0, 0), (0, b.h), [T.rgba(WHITE, al), T.rgba(WHITE, al * .55), 0x00FFFFFF], [0, .45, .8]))
            c.drawRect(full, lin((0, b.h * .4), (0, b.h), [0x00000000, 0x240A1228], [0, 1]))
            c.saveLayer(None, skia.Paint(BlendMode=skia.BlendMode.kDstIn)); c.drawImageRect(I, full, SMP); c.restore(); c.restore()
            c.drawImageRect(groove, full, SMP, skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xFF1E2234, skia.BlendMode.kSrcIn)))
            c.drawPath(b.path(b.slit(-1.5)), paint(NIGHT_, .42, stroke=9, blur=4.5)); c.drawPath(b.path(b.slit(-.4)), paint(NIGHT_, .5, stroke=2.4, blur=1.1)); s.changed()
            b.paper(s, low)
        else:
            b.paper(s, ALL); c.drawRect(full, lin((0, 0), (b.w, b.h), [0x00FFFFFF, 0x00FFFFFF, 0x12000000], [0, .5, 1])); c.save(); c.clipPath(low, skia.ClipOp.kDifference, True); c.drawPath(b.path(b.slit(1)), paint(0xFF1A1230, .42, stroke=5, blur=3.2)); c.restore()
        c.save(); c.clipPath(low, True); c.drawPath(low, paint(0xFFFFFFFF, .18)); c.drawPath(b.path(b.slit(3.4)), paint(0xFFFFFFFF, .95, stroke=5, blur=1.8)); c.drawPath(b.path(b.slit(17)), paint(0xFF1A1230, .07, stroke=11, blur=6)); c.restore()
        c.drawPath(b.path(b.slit()), paint(0xFF6E6885, .85 if not b.photo else .35, stroke=.9)); s.changed()
        edge = np.clip(1 - b.d / (2.4 * TEX), 0, 1) ** 1.6; L = ndi.gaussian_filter(b.A, 1.3 * TEX); sh = np.clip(L - ndi.shift(L, (2.2 * TEX, 1.6 * TEX), order=1), -1, 1)      # the rim turns away from the light at the lower right
        c.drawImageRect(alpha_image(np.clip(-sh, 0, 1) * 0 + np.clip(ndi.shift(L, (-1.6 * TEX, -1.1 * TEX), order=1, mode='nearest') * -1 + 1, 0, 1) * edge * .5), full, SMP, skia.Paint(ColorFilter=skia.ColorFilters.Blend(0xFF8F8AA0, skia.BlendMode.kSrcIn))); s.changed()
        b.dash = b.edge_path(b.rim + 3.5)
        if words: b.words(s)
        if invite: invite(b, s)
        s.changed(); a = s.snapshot().astype(np.float32); al = np.clip(b.A, 0, 1)[..., None]; h, w = al.shape[:2]; a = a[:h, :w, :3]; return to_image(np.dstack([a * al, al * 255]).round().astype(np.uint8), True)
    def set_words(b, words, invite):
        """Centred on the paper itself: country and first year, then the cities."""
        yb = b.pad + b.H; ys = b.strip; b.keep = []; row = b.A[int((yb - max(ys, 86) * .5) * TEX)]; x0, x1 = np.flatnonzero(row > .5)[[0, -1]] / TEX; b.cx = cx = (x0 + x1) / 2
        b.t = (f'{NAME[b.k]} \u00b7 {b.year}', city_line(b.cities)); w1, w2 = wide(b.t[0], 'headline'), wide(b.t[1], 'caption'); b.y1, b.y2 = b.middle(w1, w2)
        if words: b.keep += [(cx - w1 / 2, b.y1 - 19, cx + w1 / 2, b.y1 + 5), (cx - w2 / 2, b.y2 - 11, cx + w2 / 2, b.y2 + 3)]; print(b.t, round(w1), round(w2), 'paper', round(x1 - x0), 'off the middle', round(cx - b.w / 2, 1))
        if invite: q = wide(STAYS, 'caption') / 2 + 4; b.keep += [(cx - 110, b.mid - 84, cx + 110, b.mid + 50), (cx - q, b.mid + 50, cx + q, b.mid + 76)]
    def middle(b, w1, w2, step=22.5, one=False):
        """Baselines that leave as much paper above the first line's capitals as under the last line, measured over the words themselves: the paper's upper edge is a slant and its foot is the sticker's own outline."""
        cap = lambda st: TYPE[st]['size'] * CAP; up = lambda w: np.interp(np.linspace(b.cx - w / 2, b.cx + w / 2, 60), *np.array(b.slit()).T).mean(); last = w1 if one else w2
        X = [min(max(int(x * TEX), 0), b.A.shape[1] - 1) for x in np.linspace(b.cx - last / 2, b.cx + last / 2, 90)]; low = np.mean([np.flatnonzero(b.A[:, x] > .5)[-1] / TEX for x in X]); top = up(w1); tall = cap('headline') + (0 if one else step)
        g = (low - top - tall) / 2; y1 = top + g + cap('headline'); print('   paper', round(low - top, 1), 'above and under the words', round(g, 1)); return y1, y1 + step
    def words(b, s): say(s, b.t[0], b.cx, b.y1, 'headline', PRINT, 'center'); say(s, b.t[1], b.cx, b.y2, 'caption', PRINT, 'center')
    # ---- on a page
    def place(b, c, cx, cy, tilt=0, z=1., p=None, dx=0, dy=0): c.save(); c.translate(cx + dx, cy + dy); c.rotate(tilt); c.scale(z, z); c.drawImageRect(b.img, skia.Rect.MakeXYWH(-b.w / 2, -b.h / 2, b.w, b.h), SMP, p or skia.Paint(AntiAlias=True)); c.restore()
    def lay(b, s, cx, cy, tilt=0, z=1., deep=1., shade=NIGHT_, thick=1.4):
        for dx, dy, bl, a in ((3, 26, 22, .55), (1, 8, 7, .40), (0, 1.8, 1.4, .45)): b.place(s.c, cx, cy, tilt, z, skia.Paint(AntiAlias=True, ImageFilter=skia.ImageFilters.Blur(bl, bl), ColorFilter=skia.ColorFilters.Blend(T.rgba(shade, min(1, a * deep)), skia.BlendMode.kSrcIn)), dx, dy)
        b.place(s.c, cx, cy, tilt, z, skia.Paint(AntiAlias=True, ColorFilter=skia.ColorFilters.Blend(0xFFC9C4B6, skia.BlendMode.kSrcIn)), 0, thick); b.place(s.c, cx, cy, tilt, z); s.changed()

def invite(b, s):
    """The empty window: a dashed guide where the photo goes, a little blank print, one button."""
    c = s.c; c.save(); c.clipPath(b.low(), skia.ClipOp.kDifference, True); c.drawPath(b.dash, paint(PRINT, .55, stroke=1.6, dash=(6, 5.5))); c.restore(); s.changed()
    x0, y0, x1, _ = b.box; cx = b.cx; top = b.pad + b.H - b.strip; my = b.mid
    c.save(); c.translate(cx, my - 52); c.rotate(-6)                              # the print
    f = rrect(-31, -25, 62, 50, 7); c.save(); c.translate(0, 2.4); c.drawPath(f, paint(0xFF1A1230, .22, blur=3)); c.restore(); c.drawPath(f, paint(WHITE)); c.drawPath(f, paint(PRINT, stroke=2)); g = rrect(-25, -19, 50, 38, 3); c.save(); c.clipPath(g, True); c.drawPath(g, paint(PRINT, .10))
    c.drawCircle(10, -6, 5.2, paint(COL['EU'])); c.drawPath(b.path([(-30, 22), (-10, -5), (4, 12), (11, 4), (30, 24)], True), paint(PRINT)); c.restore(); c.restore(); s.changed()
    w = 206; primary_button(s, 'Add your photo', cx - w / 2, my - 3, w, on='paper'); say(s, STAYS, cx, my + 71, 'caption', SOFT, 'center')

# ---------- a sticker bent over ----------
def tex(im): return im.toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType).astype(np.float32) / 255
def front_tex(b):
    """The front, laid out like the back's texture but the right way round."""
    a = front_rgba(b.k); th, tw = b.A.shape[0] - 12, b.A.shape[1] - 12; p = a.astype(np.float32) / 255; p[..., :3] *= p[..., 3:]
    q = np.dstack([np.asarray(Image.fromarray(p[..., i]).resize((tw, th), Image.LANCZOS)) for i in range(4)]); q = np.clip(np.pad(q, ((6, 6), (6, 6), (0, 0))), 0, 1); q[..., :3] = np.minimum(q[..., :3], q[..., 3:]); return q
def bend(A, B, w, h, px, py, ang, r, room=60, ss=6, flat=1., cast=(5, 7, 9, .55)):
    """Side A lies flat; what is beyond the line through (px, py), on the side `ang` points to, rolls over a cylinder of radius r and shows side B
    (B in A's own layout). Points from the texture's corner. flat < 1 foreshortens what has come over. -> (RGBA premultiplied, its room round the texture)"""
    H, W = int((h + 2 * room) * ss), int((w + 2 * room) * ss); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); X = (X + .5) / ss - room; Y = (Y + .5) / ss - room; a = math.radians(ang); nx, ny = math.cos(a), math.sin(a); t = (X - px) * nx + (Y - py) * ny; k = A.shape[1] / w
    def look(S, d): sx, sy = (X + (d - t) * nx) * k - .5, (Y + (d - t) * ny) * k - .5; return np.dstack([ndi.map_coordinates(S[..., i], [sy, sx], order=1, cval=0) for i in range(4)])
    on = np.clip(t / r, 0, 1); th = np.arcsin(on); inside = np.clip((r - t) * ss + .5, 0, 1)[..., None]
    lo = look(A, np.where(t <= 0, t, r * th)) * inside; up = look(B, np.where(t <= 0, math.pi * r - t / flat, r * (math.pi - th))) * inside
    lo[..., :3] *= (1 - .55 * np.clip(th / 1.57, 0, 1) ** 1.2)[..., None]
    phi = np.where(t <= 0, math.pi, math.pi - th); sh = .50 + .50 * np.clip((phi - 1.57) / 1.2, 0, 1) ** .7; sh = sh * (1 - .10 * np.exp(-((t + r * .9) / (r * .8)) ** 2)); up[..., :3] *= sh[..., None]
    gl = np.exp(-((t - r * .34) / (r * .20)) ** 2) * .42; up[..., :3] += gl[..., None] * up[..., 3:] * (1 - up[..., :3])
    dx, dy, bl, al = cast; s_ = ndi.shift(ndi.gaussian_filter(up[..., 3], bl * ss), (dy * ss, dx * ss), order=1) * al + ndi.shift(ndi.gaussian_filter(up[..., 3], 1.6 * ss), (1.2 * ss, .5 * ss), order=1) * .30
    lo[..., :3] = lo[..., :3] * (1 - np.clip(s_, 0, .85))[..., None] + np.array([2, 8, 20]) / 255 * (np.clip(s_, 0, .85) * lo[..., 3])[..., None] * .6
    out = up + lo * (1 - up[..., 3:]); return to_image((np.clip(out, 0, 1) * 255 + .5).astype(np.uint8), True), room
def toward(b, ang, depth):
    """A point on the line that cuts `depth` points off the outline's furthest corner in the direction `ang` (texture's own layout)."""
    ys, xs = np.where(b.A > .5); a = math.radians(ang); v = xs * math.cos(a) + ys * math.sin(a); i = int(v.argmax()); return xs[i] / TEX - depth * math.cos(a), ys[i] / TEX - depth * math.sin(a)
class Bent:
    """A bent sticker, laid like a Back."""
    place, lay = Back.place, Back.lay
    def __init__(q, b, A, B, room=60, **kw): q.img, _ = bend(A, B, b.w, b.h, room=room, **kw); q.w, q.h, q.H, q.W, q.cx = b.w + 2 * room, b.h + 2 * room, b.H, b.W, b.cx
def with_corner(b, ang=-52, depth=44, r=6):
    """At rest one corner has not lain down, so that the front looks out."""
    px, py = toward(b, ang, depth); return Bent(b, tex(b.img), front_tex(b)[:, ::-1], room=12, px=px, py=py, ang=ang, r=r, flat=.9, cast=(-2, 3, 4, .5))

# ---------- the stage ----------
VEIL, SOFT_ = .54, 7.                                         # how far the page steps back, and its blur in points: words and buttons stand on it, and no half-covered name may compete with them
@lru_cache(None)
def _stage(k, dim):
    import q_stickers_page as SP
    keep = PC_.pager; PC_.pager = lambda *_: None              # nothing to turn to while a sticker is up: the line under the book belongs to its hint
    try: s = page8(2)
    finally: PC_.pager = keep
    SP.countries(s, 19, skip=(k,)); chrome(s, 2); s.changed(); a = s.snapshot(); f = a[..., :3].astype(np.float32)      # blurred at half size, four times faster; darkened with navy, so that the cream paper turns to dusk blue and not to grey
    h = np.asarray(Image.fromarray(a[..., :3].copy()).resize((603, 1311), Image.BOX)).astype(np.float32); h = np.dstack([ndi.gaussian_filter(h[..., i], SOFT_ * 1.5, mode='nearest') for i in range(3)])
    f = np.dstack([np.asarray(Image.fromarray(h[..., i]).resize((f.shape[1], f.shape[0]), Image.BICUBIC)) for i in range(3)]); v = np.array([NAVY_VEIL[0] >> n & 255 for n in (16, 8, 0)], np.float32)
    f = f * (1 - dim) * np.array([.85, .95, 1.09], np.float32) + v * dim + np.random.default_rng(2).random(f.shape[:2] + (1,)) - .5; return np.dstack([np.clip(f + .5, 0, 255).astype(np.uint8), np.full(f.shape[:2], 255, np.uint8)])
def stage(k, dim=VEIL): s = Screen(); s.blit(_stage(k, dim)); s.changed(); return s
def navy_button(s, label, x, y, w):
    """quiet_button in the page's own navy: over the dimmed cream it would look at the paper and turn grey."""
    glass(s, x, y, w, HEIGHT.button, tone=UK_._GL.NAVY, up=.07); UK_._label(s, label, x, y, w, WHITE, None)
def turn_back(s, cx, y, words='Tap to turn back'):
    w = wide(words, 'caption'); x = cx - (w + 22) / 2; icon(s, 'arrow-u-up-left', x + 7.5, y - 5.4, 15, WHITE, weight='bold'); s.changed(); say(s, words, x + 22, y, 'caption', WHITE)
def finish(s, name, folder=OUTP): s.changed(); status_bar(s); home_indicator(s); nav.report(); p = s.save(folder + name); print(p); return p

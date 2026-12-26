"""The pictures of our own that stand where the fanned white prints stood.
world_strip(s, ...)      a flat strip of the world in the map tiles' own look, every visited country in its continent's colour; returns project
offer_art(s, x, y, w, h) three photos turning, one step further each, into the app's teardrop and landing on that map
what_we_read(s, ...)     one photo, asleep, with the only two things we read lifted out of it"""
from q_photos_common import *


def world_strip(s, x, y, w, h, lon=-14, lat=16, k=1.42, r=(28, 28, 0, 0), melt=0, ground_=TILE, line=.9, dim=0.):
    S = 3; W_, H_ = int(w * S), int(h * S)
    proj = lambda la, lo: (w / 2 + (lo - lon) * k, h / 2 - (la - lat) * k)
    def make():
        def cover_(ids, stroke=None):
            a = np.zeros((H_, W_, 4), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W_, H_, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, W_ * 4); c = f.getCanvas(); c.scale(S, S)
            P = skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)
            if stroke: P.setStyle(skia.Paint.kStroke_Style); P.setStrokeWidth(stroke); P.setStrokeJoin(skia.Paint.kRound_Join)
            for i in ids:
                p = skia.Path(); p.setFillType(skia.PathFillType.kEvenOdd)
                for poly in MT.world().get(i) or []:
                    if np.ptp(poly[0][:, 0]) > 300 or MT._area(poly[0]) < .25 or (i == '250' and poly[0][:, 0].mean() < -30): continue
                    for q in poly: a_, b_ = proj(q[:, 1], q[:, 0]); p.addPoly([skia.Point(float(u), float(v)) for u, v in zip(a_, b_)], True)
                c.drawPath(p, P)
            f.flushAndSubmit(); del f; return a[..., 3].astype(np.float32) / 255
        mine = {MT._WID[MT._ISO[c]]: c for c in MT._ISO if c != 'australia'}; allw = [i for i in MT.world() if i != '010']; L = cover_(allw); sm = lambda a, r_: ndi.gaussian_filter(a, r_ * S, mode='nearest')
        t = (np.clip(sm(L, 3) * 1.25, 0, 1) * .55 + np.clip(sm(L, 8) * 1.1, 0, 1) * .45)[..., None]; deep, mid, shoal = map(MT._rgb, (MT.SEA, MT.SHELF, MT.SHOAL))
        img = np.where(t < .5, deep + (mid - deep) * t * 2, mid + (shoal - mid) * (t * 2 - 1)); rest = [i for i in allw if i not in mine]; R = cover_(rest)[..., None]
        img = img * (1 - R) + MT.slate() * R; e = (cover_(rest, .5) * .16)[..., None]; img = img * (1 - e) + MT._rgb('#C6D2D6') * e; M = cover_(mine)
        sh = np.clip(ndi.shift(sm(M, 1.4), (1.4 * S, 0), order=1, mode='nearest'), 0, 1)[..., None] * .34 * (1 - M[..., None]); img = img * (1 - sh) + MT._rgb('#04101F') * sh
        for q in 'NA SA EU AF AS'.split():
            a = cover_([i for i, c in mine.items() if MT._CONT[MT._ISO[c]] == q])[..., None]; img = img * (1 - a) + MT._rgb('#%06X' % (COL[q] & 0xFFFFFF)) * a
        e = (cover_(mine, line) * .95)[..., None]; img = img * (1 - e) + e
        if melt:
            py = (np.arange(H_) + .5) / 3; t = np.clip((py - (h - melt)) / melt, 0, 1); t = (t * t * (3 - 2 * t))[:, None, None]; img = img * (1 - t) + MT._rgb('#%06X' % (ground_ & 0xFFFFFF)) * t
        return np.clip(img, 0, 1)
    im = MT._cached(('world', f'-q{w:g}x{h:g}', lon, lat, k, melt, ground_, line, 5), make); c = s.c; c.save(); c.clipPath(rrect(x, y, w, h, r), True)
    c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True)); 
    if dim: c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(T.rgba(ground_, dim)))
    c.restore(); s.changed(); return lambda la, lo: (x + proj(la, lo)[0], y + proj(la, lo)[1])


def morph(r, sharp, tip=STEM):
    """A photo's rounded square that is growing the teardrop's point: sharp 0 = a photo, 1 = the marker. Its tip is at 0, 0; r = half its width."""
    hy = -r * (1 + (tip - 1) * sharp); rad = r * (.30 + .70 * sharp); b = skia.Path(); b.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-r, hy - r, r, hy + r), rad, rad))
    if sharp > .02: a = np.radians(33); u, v = r * np.cos(a), r * np.sin(a); k = r * .62 * sharp; q = skia.Path(); q.moveTo(-u, hy + v); q.quadTo(-u + np.sin(a) * k, hy + v + np.cos(a) * k, 0, 0); q.quadTo(u - np.sin(a) * k, hy + v + np.cos(a) * k, u, hy + v); q.close(); b = skia.Op(b, q, skia.kUnion_PathOp)
    return b, hy


def turning(s, x, y, r, sharp, picture, col, ring=3., turn=0, wash=0.):
    """One photo on its way: the picture inside the shape, the continent's colour closing in round it."""
    p, hy = morph(r, sharp); c = s.c; c.save(); c.translate(x, y); c.rotate(turn); c.drawPath(p, paint(T.BLACK, .55, blur=6)); c.drawPath(p, paint(col, stroke=ring * 2)) if ring else None
    c.save(); c.clipPath(p, True); c.drawPath(p, paint(col)); im = pic(picture); R_ = r * 1.02
    c.drawImageRect(im, skia.Rect.MakeLTRB(-R_, hy - R_, R_, hy + R_), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True))
    if wash: c.drawPath(p, paint(col, wash))
    if not ring: c.drawPath(p, paint(WHITE, .5, stroke=1.6))
    c.restore(); c.restore(); s.changed()


def path_dots(s, a, b, bend, n=7, col=WHITE):
    """The way it falls: dots that grow toward the map."""
    for i in range(1, n):
        t = i / n; mx, my = (a[0] + b[0]) / 2 + bend[0], (a[1] + b[1]) / 2 + bend[1]; u = (1 - t) ** 2 * a[0] + 2 * t * (1 - t) * mx + t * t * b[0]; v = (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * my + t * t * b[1]
        s.c.drawCircle(u, v, 1.5, paint(col, .35 + .55 * t))
    s.changed()


def tag(s, x, y, words, mark, h=36):
    """What we lift out of a photo: a light label with its mark."""
    w = wide(words, 'body', True) + 50; p = capsule(x, y, w, h); s.c.drawPath(p, paint(T.BLACK, .5, blur=7)); s.c.drawPath(p, paint(WHITE)); s.changed(); mark(x + 20, y + h / 2); put(s, words, x + 35, y + h / 2 + 6.1, 'body', INK, strong=True); return w


def asleep(s, name, x, y, w, r=20, a=.5):
    """A photo we do not look at: grey and sunk, so only its labels are lit."""
    s.c.saveLayer(None, skia.Paint(ColorFilter=skia.ColorFilters.Matrix([.24, .5, .08, 0, 0] * 3 + [0, 0, 0, 1, 0]))); photo(s, name, x, y, w, r=r, line=0); s.c.restore()
    p = rrect(x, y, w, w, r); s.c.drawPath(p, paint(0xFF1B1C20, a)); s.c.save(); s.c.clipPath(p, True); s.c.drawPath(p, paint(WHITE, .2, stroke=1.6)); s.c.restore(); s.changed()

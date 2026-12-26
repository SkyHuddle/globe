"""Three app icons at 1024, from things the app already owns, and one sheet. python3 p_store_icons.py [a|b|c|sheet ...]"""
from p_store_lib import *
from kit.canvas import Screen, paint, rrect, capsule, linear
from kit import tokens as T
from scipy import ndimage as ndi
from scenes.globe2 import _topo, _polys, vec
import math
COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF, OC=0xFFFF7AB8); COBALT, INK, WHITE, VINK = 0xFF2838B4, 0xFF14161B, 0xFFFFFFFF, 0xFF1C1B3A; N = 1024
hx = lambda v: np.array([(v >> 16) & 255, (v >> 8) & 255, v & 255], np.float32) / 255
def canvas(bg): s = Screen(N, N, 1, bg=bg); return s
def grad(x, y, r, cols, stops): return skia.Paint(AntiAlias=True, Dither=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, cols, stops))
def circle(x, y, r): p = skia.Path(); p.addCircle(x, y, r); return p


def striped(c, cx, cy, R, line, g, bands=(('NA', 26), ('SA', 20), ('EU', 33), ('AS', 21)), wide_=.56):
    """The cover's ball with four fat belts and fat joints; its belts are drawn for the eye here, not counted."""
    c.save(); c.clipPath(circle(cx, cy, R), True); c.drawPaint(paint(line)); tot = sum(n for _, n in bands); y = cy - R; h = 2 * R - g * (len(bands) - 1)
    for k, n in bands: c.drawRect(skia.Rect.MakeLTRB(cx - R - 2, y - (4 if y < cy - R + 1 else 0), cx + R + 2, y + h * n / tot + (4 if k == bands[-1][0] else 0)), paint(COL[k])); y += h * n / tot + g
    q = paint(line, stroke=g); c.drawOval(skia.Rect.MakeLTRB(cx - R * wide_, cy - R * 1.10, cx + R * wide_, cy + R * 1.10), q); c.restore()


def tear(x, y, r, stem=2.05, e=0.):
    import q_globe as G; return G._tear(x, y, r, stem, e)
def pin(c, x, y, r, stem=2.1):
    c.save(); c.translate(x, y); c.rotate(26); c.drawOval(skia.Rect.MakeLTRB(-r * .3, -r * .22, r * 1.9, r * .26), paint(0xFF020812, .42, blur=r * .16)); c.restore()
    c.drawPath(tear(x + r * .10, y + r * .12, r, stem), paint(0xFF020812, .34, blur=r * .16)); c.drawPath(tear(x, y, r, stem), paint(WHITE)); c.drawCircle(x, y - r * stem, r * .42, paint(INK))


def a():
    s = canvas(COBALT); c = s.c; c.drawRect(skia.Rect.MakeWH(N, N), skia.Paint(Dither=True, Shader=linear(0, 0, 0, N, [0xFF3A4CD6, 0xFF2230A2], [0, 1]))); striped(c, 512, 512, 372, 0xFF2B3ABB, 34)
    s.changed(); return s
def continent(r):
    x, y = r[:, 0].mean(), r[:, 1].mean()
    if x < -30: return 'NA' if y > 12.6 or (x < -77.2 and y > 7) or x < -100 else 'SA'
    if y < -12 and x > 110 or (y < 0 and x > 131): return 'OC'
    if x < 45 and y > 36.2 and not (x > 26 and y < 42) or (x > 26 and y > 47): return 'EU'
    if x < 52 and y < 37 and not (x > 34.2 and y > 12.6): return 'AF'
    return 'AS'
def b():
    """The lit globe, close: whole continents in their colours (no country lines: they would be hairs at 60 px), one lamp from the upper left, one marker."""
    S_ = 2; M = N * S_; R, cx, cy, la0, lo0 = 640. * S_, 500. * S_, 742. * S_, -2., -62.; f = vec(np.array([la0]), np.array([lo0]))[0]; e = vec(np.array([0.]), np.array([lo0 + 90.]))[0]; u = np.cross(f, e); u = u if u @ vec(np.array([la0 + 1.]), np.array([lo0]))[0] > 0 else -u
    d, arcs = _topo('world-atlas/countries-110m.json'); lay = {k: np.zeros((M, M), np.uint8) for k in COL}
    for g in d['objects']['countries']['geometries']:
        if g.get('id') == '010': continue
        polys = [[np.concatenate([arcs[i] if i >= 0 else arcs[~i][::-1] for i in r]) for r in p] for p in _polys(g)]; big = max((p[0] for p in polys), key=len); own = continent(big)
        for p in polys:
            r = p[0]; k = own if abs(r[:, 0].mean() - big[:, 0].mean()) < 60 else continent(r); a_ = np.linspace(0, 1, 9)[:-1]; q = np.concatenate([r[i] + (r[(i + 1) % len(r)] - r[i]) * a_[:, None] for i in range(len(r))]) if np.ptp(r[:, 0]) < 180 else r
            P = vec(q[:, 1], q[:, 0]); z = P @ f; n = np.where(z < 0, 1 / np.maximum(np.hypot(P @ e, P @ u), 1e-6), 1.); X, Y = cx + R * (P @ e) * n, cy - R * (P @ u) * n      # what lies behind is pressed to the rim
            if (z > 0).sum() < 3: continue
            m = np.zeros((M, M), np.uint8); q_ = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(M, M), m, M); p_ = skia.Path(); p_.addPoly([skia.Point(float(v), float(w)) for v, w in zip(X, Y)], True); q_.getCanvas().drawPath(p_, paint(WHITE)); q_.flushAndSubmit(); del q_; lay[k] = np.maximum(lay[k], m)
    yy, xx = np.mgrid[0:M, 0:M].astype(np.float32); nx, ny = (xx - cx) / R, -(yy - cy) / R; rr = np.hypot(nx, ny); nz = np.sqrt(np.clip(1 - rr ** 2, 0, 1)); lamp = np.array([-.50, .62, .60]); lamp /= np.linalg.norm(lamp); l = nx * lamp[0] + ny * lamp[1] + nz * lamp[2]; on = np.clip((l + .35) / 1.15, 0, 1); on = on * on * (3 - 2 * on); day = (.42 + .62 * on)[..., None]
    soft = {}
    for k, m in lay.items():                                 # islands and bays too small for an icon go; every corner is round
        m = m > 127; ed = ndi.distance_transform_edt; r = 13 * S_; m = ed(ed(~m) <= r) > r; r = 9 * S_; m = ed(~(ed(m) > r)) <= r; lab, n = ndi.label(m); ar = np.bincount(lab.ravel()); m &= ~np.isin(lab, [i for i in range(1, n + 1) if ar[i] < 5200 * S_ * S_]); soft[k] = np.clip((ndi.gaussian_filter(m.astype(np.float32), 6 * S_) - .5) * 9 + .5, 0, 1)
    land = np.clip(sum(soft.values()), 0, 1); near = np.clip(ndi.gaussian_filter(land, 26 * S_) * 1.3, 0, 1)[..., None]; img = hx(0xFF1C58B8) + (hx(0xFF2E93DC) - hx(0xFF1C58B8)) * near
    sh = ndi.shift(ndi.gaussian_filter(land, 9 * S_), (12 * S_, 7 * S_), order=1)[..., None]; img = img * (1 - .40 * sh)
    for k, m in soft.items(): img = img * (1 - m[..., None]) + hx(COL[k]) * m[..., None]
    img = img * day; rim = np.exp(-np.clip(1 - rr, 0, None) / .022) * np.clip((nx * -.6 + ny * .8 + .15), 0, 1); img = img + (hx(0xFFBFE2FF) - img) * (.75 * rim)[..., None]
    g = (yy / M)[..., None]; sky = hx(0xFF173A86) * (1 - g) + hx(0xFF0A1436) * g; out = np.clip(rr - 1, 0, None); sky = sky + (hx(0xFF6FB4FF) - sky) * (np.exp(-out / .06) * .55 * np.clip(-nx * .5 + ny * .8 + .2, 0, 1))[..., None]
    k = np.clip((1 - rr) * R / 1.5 + .5, 0, 1)[..., None]; img = np.clip(sky * (1 - k) + img * k, 0, 1); img = (img[::2, ::2] + img[1::2, ::2] + img[::2, 1::2] + img[1::2, 1::2]) / 4; s = canvas(COBALT); s.blit((img * 255 + .5).astype(np.uint8), 0, 0); s.changed()
    pin(s.c, 560, 668, 168); s.changed(); return s
def c_():
    """The ball as one vinyl sticker, its lower right corner lifting off its sunflower ground: printed face, white edge, cream back."""
    s = canvas(COL['EU']); c = s.c; c.drawRect(skia.Rect.MakeWH(N, N), skia.Paint(Dither=True, Shader=linear(0, 0, 0, N, [0xFFFFD257, 0xFFFFB92A], [0, 1]))); cx = cy = 512; R = 414; rim = 58; f = R * .64; ang = 45; n = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))      # the fold runs across at distance f from the middle
    half = skia.Path(); half.addPoly([skia.Point(cx + n[0] * f - n[1] * 2000, cy + n[1] * f + n[0] * 2000), skia.Point(cx + n[0] * f + n[1] * 2000, cy + n[1] * f - n[0] * 2000), skia.Point(cx - n[0] * 3000 + n[1] * 2000, cy - n[1] * 3000 - n[0] * 2000), skia.Point(cx - n[0] * 3000 - n[1] * 2000, cy - n[1] * 3000 + n[0] * 2000)], True)
    disc = circle(cx, cy, R); kept = skia.Op(disc, half, skia.PathOp.kIntersect_PathOp); mx = skia.Matrix(); mx.setAll(1 - 2 * n[0] ** 2, -2 * n[0] * n[1], 2 * n[0] * (n[0] * cx + n[1] * cy + f), -2 * n[0] * n[1], 1 - 2 * n[1] ** 2, 2 * n[1] * (n[0] * cx + n[1] * cy + f), 0, 0, 1)
    gone = skia.Op(disc, half, skia.PathOp.kDifference_PathOp); flap = skia.Path(gone); flap.transform(mx); whole = skia.Op(kept, flap, skia.PathOp.kUnion_PathOp)
    for dx, dy, bl, al in ((14, 40, 34, .34), (5, 14, 10, .34)): c.save(); c.translate(dx, dy); c.drawPath(whole, paint(0xFF5A2A00, al, blur=bl)); c.restore()
    c.save(); c.translate(3, 9); c.drawPath(kept, paint(0xFFD9CFBE)); c.restore(); c.drawPath(kept, paint(WHITE)); c.save(); c.clipPath(half, True); c.drawCircle(cx, cy, R - rim, paint(VINK)); striped(c, cx, cy, R - rim - 24, VINK, 30); c.restore()
    c.save(); c.clipPath(kept, True)
    for u, w, al in ((-300, 120, .26), (-130, 44, .18)): p = skia.Path(); p.addPoly([skia.Point(cx + u + v + sg * 190, cy - sg * 500) for v, sg in ((0, 1), (w, 1), (w, -1), (0, -1))], True); c.drawPath(p, paint(WHITE, al))
    c.save(); c.translate(-10, -6); c.drawPath(flap, paint(0xFF1C1230, .50, blur=24)); c.restore(); c.restore()
    a_, b_ = (cx + n[0] * f, cy + n[1] * f), (cx + n[0] * (2 * f - R), cy + n[1] * (2 * f - R)); c.drawPath(flap, skia.Paint(AntiAlias=True, Dither=True, Shader=skia.GradientShader.MakeLinear([skia.Point(*a_), skia.Point(*b_)], [0xFFCFC3AF, 0xFFFFFFFF, 0xFFF3ECDF, 0xFFE3D9C8], [0, .30, .62, 1]))); s.changed(); return s
FN = dict(a=a, b=b, c=c_)


def masked(im, z):
    """The icon at z px inside iOS's rounded square."""
    k = 4; m = Screen(z, z, k, bg=0xFF000000); m.c.drawPath(rrect(0, 0, z, z, z * .2237, .32), paint(WHITE)); m.changed(); al = Image.fromarray(np.asarray(m.snapshot())[..., 0].copy()).resize((z, z), Image.LANCZOS); return im.resize((z, z), Image.LANCZOS), al
def sheet_():
    from PIL import ImageDraw, ImageFilter
    G, Z, H = 60, 900, 460; w2 = (Z - 40) // 2; S = Image.new('RGB', (3 * Z + 4 * G, 1700), (11, 12, 14))
    for i, k in enumerate('abc'):
        im = Image.open(OUT9 + f'icon-{k}.png').convert('RGB'); x = G + i * (Z + G); cap_(S, 'ABC'[i], x, 88); q, m = masked(im, Z); S.paste(q, (x, 124), m)
        for j, (t, u) in enumerate((((18, 26, 48), (52, 34, 84)), ((190, 211, 236), (244, 222, 200)))):
            X, Y = x + j * (w2 + 40), 124 + Z + 60; g = np.linspace(0, 1, w2)[:, None, None]; W = Image.fromarray((np.array(t) * (1 - g) + np.array(u) * g + np.zeros((w2, w2, 3)) + .5).astype(np.uint8)); y = w2 // 2
            for z, cx in ((180, 116), (120, 286), (60, 384)):
                q, m = masked(im, z); at = (cx - z // 2, y - z // 2)
                if j: d = Image.new('L', W.size); d.paste(m, (at[0], at[1] + 5)); d = d.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * .22)); W.paste((20, 25, 40), (0, 0), d)
                W.paste(q, at, m)
            _, mm = masked(W, w2); r = Image.new('L', (w2 * 2, w2 * 2)); ImageDraw.Draw(r).rounded_rectangle((0, 0, w2 * 2 - 1, w2 * 2 - 1), 72, fill=255); S.paste(W, (X, Y), r.resize((w2, w2), Image.LANCZOS))
    S = S.crop((0, 0, S.width, 124 + Z + 60 + w2 + G)); S.save(OUT9 + 'icons.png'); print(S.size)
if __name__ == '__main__':
    for k in sys.argv[1:] or ('a', 'b', 'c', 'sheet'):
        if k == 'sheet': sheet_()
        else: FN[k]().save(OUT9 + f'icon-{k}.png'); print(k)

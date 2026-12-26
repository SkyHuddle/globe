"""Lay stickers edge to edge like a laptop lid: rims may overlap, art hardly, names never. Simulated annealing on small masks.
    pack(name, keys, region=(x0,y0,x1,y1), seed, ...) -> [(key, cx, cy, width, tilt)] bottom first, in 1080 x 1920 px; saved as out/v9/share/pack_<name>.json"""
import sys, json, math, os, functools, numpy as np
from PIL import Image
from scipy import ndimage as ndi
D = '/home/user/v2/out/v9/share/'; Q = 6; FACES = True
NAME_H = dict(costa_rica=.42, united_kingdom=.34, mexico=.44)          # share of the height that is the word (default .27)

FACE = dict(iceland=(.05, .24, .5, .5), peru=(.05, .02, .45, .3), brazil=(.38, .2, .85, .5), costa_rica=(.05, .1, .65, .4), bahamas=(.4, 0, .8, .25), canada=(.28, .3, .75, .62), united_states=(.2, .1, .8, .45),
            morocco=(.72, .15, 1, .45), united_kingdom=(.35, .05, .6, .4), germany=(.25, .05, .7, .4), italy=(.35, 0, 1, .4), mexico=(.3, .05, .8, .35))      # what a sticker is about: do not cover it

WHOLE = False                                                # True: no sticker may cover another. Everything inside the white rim weighs the same, so only rims may touch or lie on each other
RIM = .034                                                    # the white rim, as a share of a sticker's width

@functools.lru_cache(None)
def _src(k):
    a = np.asarray(Image.open(D + f'st_{k}.png')).astype(np.float32) / 255; h, w = a.shape[:2]; al = a[..., 3]
    if WHOLE: return Image.fromarray((al * 255).astype(np.uint8)), Image.fromarray(((ndi.distance_transform_edt(np.pad(al > .5, 2))[2:-2, 2:-2] > w * RIM) * 6.).astype(np.float32)), w, h
    er = ndi.distance_transform_edt(np.pad(al > .5, 2))[2:-2, 2:-2] > w * .036
    white = a[..., :3].min(-1) > .93; W = np.where(er, np.where(white, .35, 1.), 0); nh = NAME_H.get(k, .27)
    W[int(h * (1 - nh)):] = np.where(er[int(h * (1 - nh)):], 5, 0)
    if FACES and k in FACE: x0, y0, x1, y1 = FACE[k]; q = W[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]; q[q > 0] = np.maximum(q[q > 0], 3)
    return Image.fromarray((al * 255).astype(np.uint8)), Image.fromarray(W.astype(np.float32)), w, h

@functools.lru_cache(4000)
def _mask(k, wq, t):                                          # width in quarter small-pixels, whole degrees
    A, W, w, h = _src(k); f = wq / 4 / w; n = (max(8, round(w * f)), max(8, round(h * f)))
    a = A.resize(n, Image.BOX).rotate(-t, Image.BICUBIC, expand=True); b = W.resize(n, Image.BOX).rotate(-t, Image.BILINEAR, expand=True)
    return np.asarray(a) > 128, np.asarray(b).copy()

@functools.lru_cache(4000)
def _sides(k, wq, t): xs = np.nonzero(_mask(k, wq, t)[0].any(0))[0]; return int(xs[0]), int(xs[-1]) + 1

def _put(k, x, y, w, t, H, Wd):
    a, b = _mask(k, int(round(w * 4)), int(round(t))); h, n = a.shape; X, Y = int(round(x - n / 2)), int(round(y - h / 2))
    sx, sy = max(0, -X), max(0, -Y); ex, ey = min(n, Wd - X), min(h, H - Y)
    return (slice(Y + sy, Y + ey), slice(X + sx, X + ex)), a[sy:ey, sx:ex], b[sy:ey, sx:ex], b.sum()

def pack(name, keys, region, seed=1, steps=26000, fill=1.10, rng_w=(.86, 1.18), tilt=8, big=(), rows=None, gapw=1.0, fixed=None, edge=.6, wover=1.0, guard=0., init=None, heat=1., sides=0., size={}):
    f = D + f'pack_{name}.json'
    if os.path.exists(f): return [tuple(q) for q in json.load(open(f))]
    R = np.random.default_rng(seed); x0, y0, x1, y1 = [v / Q for v in region]; Wd, H = 180, 320
    inside = np.zeros((H, Wd), bool); inside[int(y0):int(y1), int(x0):int(x1)] = True; area = inside.sum(); above = np.zeros((H, Wd), bool); above[:int(y0)] = above[int(y1) + 2:] = True
    ar = sum((np.asarray(_src(k)[0]) > 128).sum() / _src(k)[2] ** 2 for k in keys); base = math.sqrt(area * fill / ar); n = len(keys)
    cols = max(1, round(math.sqrt(n * (x1 - x0) / (y1 - y0) * 1.1))); rows = rows or math.ceil(n / cols); st = []; i = 0; per = [n // rows + (r < n % rows) for r in range(rows)]; R.shuffle(per)
    for r, m in enumerate(per):
        for c in range(m): st.append([keys[i], x0 + (x1 - x0) * (c + .5) / m, y0 + (y1 - y0) * (r + .5) / rows, base * (1.12 if keys[i] in big else R.uniform(.95, 1.03)) * size.get(keys[i], 1), float(R.integers(-tilt, tilt + 1))]); i += 1
    if init: st = [[k, x / Q, y / Q, w / Q, float(a)] for k, x, y, w, a in init]; base = sum(q[3] for q in st) / n
    want = {q[0]: q[3] for q in st}
    def cost(S):
        U = np.zeros((H, Wd), bool); C = 0.; spill = 0
        for k, x, y, w, t in reversed(S):
            sl, a, b, tot = _put(k, x, y, w, t, H, Wd); C += (b[U[sl]]).sum() * wover + (tot - b.sum()) * edge + b[~inside[sl]].sum() * 2.5; spill += (a & ~inside[sl]).sum(); C += guard * (a & above[sl]).sum(); U[sl] |= a; C += .35 * abs(w / want[k] - 1) * 400 * .2
        if sides:                                            # how far any rim stands past the region's left or right side: a sticker is inside or it is not
            for k, x, y, w, t in S: q = int(round(w * 4)), int(round(t)); l, r = _sides(k, *q); X = int(round(x - _mask(k, *q)[0].shape[1] / 2)); C += sides * (max(0, x0 - X - l) + max(0, X + r - x1))
        d = ndi.distance_transform_edt(~U); d[~inside] = 0; C += gapw * ((d > 0) * .55 + np.minimum(d, 12) ** 1.6 * .16).sum() + spill * .5; return C
    cur = cost(st); best, bc = [list(q) for q in st], cur; T0, T1 = area * .006 * heat, area * .0002
    for it in range(steps):
        T = T0 * (T1 / T0) ** (it / steps); S = [list(q) for q in st]; z = (.15 + .85 * (1 - it / steps)) * (1 if heat == 1 else .5); m = R.random(); i = int(R.integers(n)); q = S[i]
        if m < .55: q[1] += R.normal() * 9 * z; q[2] += R.normal() * 9 * z
        elif m < .70: q[3] = float(np.clip(q[3] * math.exp(R.normal() * .06 * z), base * rng_w[0] * size.get(q[0], 1), base * rng_w[1] * size.get(q[0], 1)))
        elif m < .82: q[4] = float(np.clip(q[4] + round(R.normal() * 4 * z), -tilt, tilt))
        elif m < .92 or heat < 1: j = int(R.integers(n)); S.insert(j, S.pop(i))
        else: j = int(R.integers(n)); S[i][1:3], S[j][1:3] = S[j][1:3], S[i][1:3]
        q[1] = min(max(q[1], x0), x1); q[2] = min(max(q[2], y0), y1); c = cost(S)
        if c < cur or R.random() < math.exp((cur - c) / T): st, cur = S, c
        if cur < bc: best, bc = [list(q) for q in st], cur
    out = [(k, x * Q, y * Q, w * Q, t) for k, x, y, w, t in best]; json.dump(out, open(f, 'w')); print(name, 'cost', round(bc), 'of area', area, 'base', base * Q); return out


def covered(L, k=1.):
    """How much of each sticker's drawing (all of it inside the white rim) lies under another one, in per cent of the drawing. L is bottom first; 1080 x 1920 px."""
    U = np.zeros((960, 540), bool); out = {}
    for n, x, y, w, t in reversed(L):
        a = Image.open(D + f'st_{n}.png').getchannel('A'); q = np.asarray(a) > 128; e = ndi.distance_transform_edt(np.pad(q, 2))[2:-2, 2:-2] > a.width * RIM; z = (max(1, round(w / 2)), max(1, round(a.height * w / a.width / 2)))
        A, E = (np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize(z, Image.BOX).rotate(-t, Image.BILINEAR, expand=True)) > 128 for m in (q, e)); X, Y = round(x / 2 - A.shape[1] / 2), round(y / 2 - A.shape[0] / 2)
        F, G = np.zeros_like(U), np.zeros_like(U); ys, xs = np.nonzero(A); ok = (ys + Y >= 0) & (ys + Y < 960) & (xs + X >= 0) & (xs + X < 540); F[ys[ok] + Y, xs[ok] + X] = True
        ys, xs = np.nonzero(E); ok = (ys + Y >= 0) & (ys + Y < 960) & (xs + X >= 0) & (xs + X < 540); G[ys[ok] + Y, xs[ok] + X] = True; out[n] = round(100 * (G & U).sum() / E.sum(), 2); U |= F
    return out


def fill(name, L, region, seed=1, steps=30000, tilt=8, even=2.0, gap=0.):
    """For a few large stickers: grow them as far as they go. No rim leaves the region and no drawing lies under another sticker; within that, as wide as possible and about alike.
    gap: how much the widest bare patch between them counts, so that they spread evenly.
    L: a rough hand arrangement in 1080 x 1920 px; kept as pack_<name>.json like pack()."""
    global WHOLE
    f = D + f'pack_{name}.json'
    if os.path.exists(f): return [tuple(q) for q in json.load(open(f))]
    WHOLE = True; _src.cache_clear(); _mask.cache_clear(); R = np.random.default_rng(seed); x0, y0, x1, y1 = [v / Q for v in region]; H, Wd = 330, 190; n = len(L); S = [[k, x / Q, y / Q, w / Q, float(t)] for k, x, y, w, t in L]
    def lay(q):
        k, x, y, w, t = q; a, b = _mask(k, int(round(w * 4)), int(round(t))); h, m = a.shape; X, Y = int(round(x - m / 2)), int(round(y - h / 2)); ys, xs = np.nonzero(a); out = np.maximum(0, x0 - X - xs).sum() + np.maximum(0, X + xs + 1 - x1).sum() + np.maximum(0, y0 - Y - ys).sum() + np.maximum(0, Y + ys + 1 - y1).sum()
        F, G = np.zeros((H, Wd), bool), np.zeros((H, Wd), bool); ys, xs = ys + Y, xs + X; ok = (ys >= 0) & (ys < H) & (xs >= 0) & (xs < Wd); F[ys[ok], xs[ok]] = True; ys, xs = np.nonzero(b > 3); ys, xs = ys + Y, xs + X; ok = (ys >= 0) & (ys < H) & (xs >= 0) & (xs < Wd); G[ys[ok], xs[ok]] = True; return F, G, float(out)
    P = [lay(q) for q in S]
    def cost(S, P):
        C = np.zeros((H, Wd), np.uint8)
        for p in P: C += p[0]
        U1, c = C > 1, 0.                                    # a sticker's drawing lies wholly in its own shape, so where two shapes meet is where it may be covered
        for p in P: c += p[2] * .5 + np.count_nonzero(p[1] & U1) * .5
        lw = np.log([q[3] * q[3] * _src(q[0])[3] / _src(q[0])[2] for q in S]) / 2
        if gap: U = np.logical_or.reduce([p[0] for p in P])[::3, ::3]; d = ndi.distance_transform_edt(~U)[int(y0 / 3):int(y1 / 3), int(x0 / 3):int(x1 / 3)] * 3; e = np.sort(d.ravel())[-40:].mean(); c += gap * e
        return c - 60 * lw.mean() + even * 60 * lw.std()
    cur = cost(S, P); best, bc = [list(q) for q in S], cur
    for it in range(steps):
        T = 6. * (.02 / 6.) ** (it / steps); z = .1 + .9 * (1 - it / steps); i = int(R.integers(n)); q = list(S[i]); m = R.random()
        if m < .5: q[1] += R.normal() * 7 * z; q[2] += R.normal() * 7 * z
        elif m < .85: q[3] *= math.exp(R.normal() * .05 * z)
        else: q[4] = float(np.clip(q[4] + round(R.normal() * 4 * z), -tilt, tilt))
        p = lay(q); S2, P2 = S[:i] + [q] + S[i + 1:], P[:i] + [p] + P[i + 1:]; c = cost(S2, P2)
        if c < cur or R.random() < math.exp((cur - c) / T): S, P, cur = S2, P2, c
        if cur < bc: best, bc = [list(q) for q in S], cur
    out = [(k, x * Q, y * Q, w * Q, t) for k, x, y, w, t in best]; json.dump(out, open(f, 'w')); print(name, 'cost', round(bc, 1), [(k, round(w), t) for k, x, y, w, t in out], flush=True); return out


def refine(name, L, region, avoid=(), badges={}, seed=1, steps=24000, tilt=10, room=1.0, small=.82, big=1.1, gap=2.):
    """The last pass over a finished arrangement: afterwards not one pixel of a drawing lies under another sticker, only white rims may meet. Kept as pack_<name>.json.
    region: (x0, y0, x1, y1), no rim outside it.  avoid: shapes no rim may enter, in 1080 x 1920 px: ('disc', x, y, r) or ('box', x0, y0, x1, y1).
    badges: {key: (dx, dy, width, height, tilt)}: a tag on that sticker (offsets in its own width and height): nothing else may lie under it.
    small, big: how far a sticker may shrink or grow; room: how much a larger sticker is worth. gap: rims keep this many px apart where they can."""
    import skia
    f = D + f'pack_{name}.json'
    if os.path.exists(f): return [tuple(q) for q in json.load(open(f))]
    Z = 3; H, W = 640, 360; R = np.random.default_rng(seed); x0, y0, x1, y1 = [v / Z for v in region]
    def raster(draw): a = np.zeros((H, W), np.uint8); c = skia.Surface.MakeRasterDirect(skia.ImageInfo.MakeA8(W, H), a, W).getCanvas(); c.scale(1 / Z, 1 / Z); draw(c); return a > 127
    out = np.ones((H, W), bool); out[math.ceil(y0):int(y1), math.ceil(x0):int(x1)] = False
    for q in avoid: out |= raster(lambda c: c.drawCircle(q[1], q[2], q[3], skia.Paint(AntiAlias=True)) if q[0] == 'disc' else c.drawRect(skia.Rect.MakeLTRB(*q[1:]), skia.Paint(AntiAlias=True)))
    @functools.lru_cache(None)
    def src(k): a = np.asarray(Image.open(D + f'st_{k}.png').getchannel('A')) > 128; e = ndi.distance_transform_edt(np.pad(a, 2))[2:-2, 2:-2] > a.shape[1] * RIM; return Image.fromarray((a * 255).astype(np.uint8)), Image.fromarray((e * 255).astype(np.uint8)), a.shape[1], a.shape[0]
    def lay(q):
        k, x, y, w, t = q; A, E, sw, sh = src(k); n = (max(1, round(w / Z)), max(1, round(sh * w / sw / Z))); r = []
        for m in (A, E):
            b = np.asarray(m.resize(n, Image.BOX).rotate(-t, Image.BILINEAR, expand=True)) > 128; F = np.zeros((H, W), bool); X, Y = round(x / Z - b.shape[1] / 2), round(y / Z - b.shape[0] / 2); ys, xs = np.nonzero(b); ys, xs = ys + Y, xs + X; ok = (ys >= 0) & (ys < H) & (xs >= 0) & (xs < W); F[ys[ok], xs[ok]] = True; r.append(F); lost = (~ok).sum() if m is A else lost
        T_ = np.zeros((H, W), bool)
        if k in badges:
            dx, dy, bw, bh, bt = badges[k]; a = math.radians(t); u, v = dx * w, dy * sh * w / sw; cx, cy = x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)
            def d(c): c.translate(cx, cy); c.rotate(bt); c.drawRoundRect(skia.Rect.MakeXYWH(-bw / 2, -bh / 2, bw, bh), bh / 2, bh / 2, skia.Paint(AntiAlias=True))
            T_ = raster(d)
        return (*r, T_, float((r[0] & out).sum() + (T_ & out).sum() + lost))
    S = [[k, float(x), float(y), float(w), float(t)] for k, x, y, w, t in L]; S0 = [list(q) for q in S]; P = [lay(q) for q in S]; n = len(S)
    def pair(i, j, P):                                         # i lies over j
        a, b = P[i], P[j]; return 6. * np.count_nonzero(a[0] & b[1]) + .25 * np.count_nonzero(a[0] & b[0]) + 6. * np.count_nonzero(a[2] & b[0]) + 6. * np.count_nonzero(b[2] & a[0])
    M = np.zeros((n, n))
    for i in range(n):
        for j in range(i): M[i, j] = pair(i, j, P)
    own = lambda q, p, o: 5. * p[3] + .0012 * ((q[1] - o[1]) ** 2 + (q[2] - o[2]) ** 2) / Z - room * 90 * math.log(q[3] / o[3])
    cur = sum(own(q, p, o) for q, p, o in zip(S, P, S0)) + M.sum(); best, bc = [list(q) for q in S], cur
    for it in range(steps):
        T = 14. * (.05 / 14.) ** (it / steps); z = .08 + .92 * (1 - it / steps); i = int(R.integers(n)); q = list(S[i]); m = R.random()
        if m < .55: q[1] += R.normal() * 16 * z; q[2] += R.normal() * 16 * z
        elif m < .82: q[3] = float(np.clip(q[3] * math.exp(R.normal() * .035 * z), S0[i][3] * small, S0[i][3] * big))
        else: q[4] = float(np.clip(q[4] + round(R.normal() * 3 * z), -tilt, tilt))
        p = lay(q); P2 = P[:i] + [p] + P[i + 1:]; row = [pair(i, j, P2) for j in range(i)]; col = [pair(j, i, P2) for j in range(i + 1, n)]
        c = cur - own(S[i], P[i], S0[i]) - M[i].sum() - M[:, i].sum() + own(q, p, S0[i]) + sum(row) + sum(col)
        if c < cur or R.random() < math.exp((cur - c) / T): S[i], P, cur = q, P2, c; M[i, :i] = row; M[i + 1:, i] = col
        if cur < bc: best, bc = [list(q) for q in S], cur
    res = [(k, x, y, w, t) for k, x, y, w, t in best]; h = hidden(res); json.dump(res, open(f, 'w')); print(name, 'cost', round(bc, 1), 'drawing hidden, px:', h, [(k, round(q[3] / o[3], 2)) for (k, *_), q, o in zip(S0, best, S0)], flush=True); return res


def hidden(L):
    """Pixels of each sticker's drawing (what lies inside its white rim) under another sticker, at the picture's full 1080 x 1920. {} is what we want."""
    U = np.zeros((1920, 1080), bool); out = {}
    for n, x, y, w, t in reversed(L):
        a = np.asarray(Image.open(D + f'st_{n}.png').getchannel('A')) > 128; e = ndi.distance_transform_edt(np.pad(a, 2))[2:-2, 2:-2] > a.shape[1] * RIM; z = (round(w), round(a.shape[0] * w / a.shape[1])); F = []
        for m in (a, e): b = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize(z, Image.BOX).rotate(-t, Image.BILINEAR, expand=True)) > 128; X, Y = round(x - b.shape[1] / 2), round(y - b.shape[0] / 2); ys, xs = np.nonzero(b); ys, xs = ys + Y, xs + X; ok = (ys >= 0) & (ys < 1920) & (xs >= 0) & (xs < 1080); G = np.zeros_like(U); G[ys[ok], xs[ok]] = True; F.append(G)
        q = int((F[1] & U).sum()); U |= F[0]
        if q: out[n] = q
    return out

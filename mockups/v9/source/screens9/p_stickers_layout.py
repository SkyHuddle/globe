"""The wall with air: twenty stickers in five rows, every rim clear of its neighbours. p_stickers_layout.py name top bottom side gap -> out/v9t/stickers/cache/<name>.json [[key, cx, cy, width, tilt]]"""
import sys, json, math; import numpy as np; from PIL import Image; from functools import lru_cache; from scipy import ndimage as ndi
from concurrent.futures import ProcessPoolExecutor
D = '/home/user/v2/out/v9t/stickers/cache/'; Q = 2; N = 290
KEYS = 'mexico iceland portugal peru france costa_rica united_states morocco canada greece japan brazil spain united_kingdom bahamas germany italy colombia netherlands australia'.split()
@lru_cache(None)
def src(k): a = np.asarray(Image.open(D + f'st_{k}.png'))[..., 3] > 200; return Image.fromarray((a * 255).astype(np.uint8)), a.sum() / 600 ** 2
@lru_cache(None)
def m(k, w, t, g):
    n = round(w * 1.5 * Q); im = src(k)[0].rotate(-t, Image.BICUBIC).resize((n, n), Image.BOX); a = np.asarray(im) > 127; o = np.zeros((N, N), bool); f = (N - n) // 2
    if f >= 0: o[f:f + n, f:f + n] = a
    else: o = a[-f:-f + N, -f:-f + N].copy()
    return (ndi.distance_transform_edt(~o) <= g * Q / 2).astype(np.float32), o
def solve(a):
    seed, top, bot, side, gap, iters = a; R = np.random.default_rng(seed); x0, x1 = 33, 375.5; H, W = 900 * Q, 560 * Q; it = []; O = 80
    lo, hi = top + 47, bot - 53
    for i, k in enumerate(KEYS):
        r, c = divmod(i, 4); w = round(side / math.sqrt(src(k)[1]), 1); it.append([k, x0 + (x1 - x0) * (c + .5) / 4, lo + (hi - lo) * r / 4 + (3, -4, 4, -3)[c] * (1 if r % 2 == 0 else -1) * .9, w, int(R.integers(3, 6)) * (1 if (r + c) % 2 else -1)])
    home = [(q[1], q[2]) for q in it]; M = np.zeros((H, W), np.float32); out = np.ones((H, W), np.float32); out[int(top * Q):int(bot * Q), int((x0 + O) * Q):int((x1 + O) * Q)] = 0
    def win(q): y, x = int(round(q[2] * Q)) - N // 2, int(round((q[1] + O) * Q)) - N // 2; return slice(y, y + N), slice(x, x + N)
    def add(q, s): M[win(q)] += s * m(q[0], q[3], q[4], gap)[0]
    def e(q, j): d, o = m(q[0], q[3], q[4], gap); w = win(q); return (d * M[w]).sum() + 3 * (o * out[w]).sum() + .02 * ((q[1] - home[j][0]) ** 2 + (q[2] - home[j][1]) ** 2) + 1.5 * max(0, abs(q[4]) - 5) ** 2 + 2 * max(0, 2 - abs(q[4])) ** 2
    for q in it: add(q, 1)
    for n in range(iters):
        z = 1 - n / iters; T = 25 * z ** 2 + .01; j = int(R.integers(20)); q = it[j]; add(q, -1); a_ = e(q, j); s = 5 * z + .6
        w = [q[0], q[1] + R.normal(0, s), q[2] + R.normal(0, s), q[3], q[4] if R.random() < .7 else int(np.clip(q[4] + R.integers(-2, 3), -8, 8))]; b = e(w, j)
        if b < a_ or R.random() < math.exp((a_ - b) / T): it[j] = w
        add(it[j], 1)
    tot = 0
    for j, q in enumerate(it): add(q, -1); d, o = m(q[0], q[3], q[4], gap); tot += (o * M[win(q)]).sum() / Q ** 2 + 3 * (o * out[win(q)]).sum() / Q ** 2; add(q, 1)
    return tot, sum(m(q[0], q[3], q[4], gap)[1].sum() for q in it), it
if __name__ == '__main__':
    name, top, bot, side, gap = sys.argv[1], *map(float, sys.argv[2:6]); it = int(sys.argv[6]) if len(sys.argv) > 6 else 30000
    with ProcessPoolExecutor(4) as p: R = sorted(p.map(solve, [(s, top, bot, side, gap, it) for s in range(8)]), key=lambda a: a[0])
    print([round(r[0]) for r in R]); json.dump(sorted(R[0][2], key=lambda q: q[2], reverse=True), open(D + name + '.json', 'w')); print([(q[0], round(q[1]), round(q[2]), q[3], q[4]) for q in R[0][2]])

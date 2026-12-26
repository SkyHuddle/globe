"""Finds the hand-placed wall: equal-area stickers, rows on a loose grid, only die-cut borders touching, no name covered.
usage: python b_stick_it_in_layout.py wall|scroll  -> out/v5/stick-it-in/<name>.json   [[key, cx, cy, width, tilt], ...] in drawing order"""
import sys, json, os; sys.path[:0] = ['/home/user/v2/screens9']
from c_passport_common import *
from PIL import Image
SC5 = '/home/user/v2/out/v5/stick-it-in/'
import c_passport_common as K
def src(k): return (SC5 if k == 'australia' else K.SC) + f'st_{k}.png'
def mask0(k):
    p = src(k)
    if not os.path.exists(p): p = K.SC + 'st_bahamas.png'
    return Image.open(p).split()[3].point(lambda v: 255 if v > 200 else 0)
KEYS = 'mexico iceland portugal peru france costa_rica united_states morocco canada greece japan brazil spain united_kingdom bahamas germany italy colombia netherlands australia'.split()
A = {k: (np.asarray(mask0(k)) > 0).sum() / 600 ** 2 for k in KEYS}                          # area in widths squared
TILTS = range(-9, 10)
NAME = dict(united_kingdom=.44, costa_rica=.47, mexico=.44)
N = 72                                                                                      # half window, pt
@lru_cache(None)
def m(k, w, t):
    im = mask0(k).rotate(-t, Image.BICUBIC); s = round(900 / 600 * w); im = im.resize((s, s), Image.BOX); o = np.zeros((2 * N, 2 * N), np.float32); a = np.asarray(im, np.float32) / 255; f = N - s // 2
    if f >= 0: o[f:f + s, f:f + s] = a
    else: o[:] = a[-f:-f + 2 * N, -f:-f + 2 * N]
    core = ndimage.grey_erosion(o, size=(7, 7)); ys = np.nonzero(o.max(1) > .5)[0]; y0 = ys[-1] - NAME.get(k, .37) * (ys[-1] - ys[0]); nm = core.copy(); nm[:int(y0)] = 0
    return o, core, nm
def solve(rows, box, side, seed, pitch, top, iters=26000, fixed_rows=()):
    rng = np.random.default_rng(seed); x0, y0, x1, y1 = box; items = []
    for r, row in enumerate(rows):
        for i, k in enumerate(row):
            w = round(side / math.sqrt(A[k])); items.append([k, x0 + (x1 - x0) * (i + .5) / len(row), top + pitch * r + (5, -7, 6, -5)[i % 4] + float(rng.normal(0, 1.5)), w, int(rng.integers(3, 7)) * (1 if (i + r) % 2 else -1)])
    H, Wd = int(y1) + 200, 402 + 200; O = 100
    home = [(a[1], a[2]) for a in items]; maps = [np.zeros((H + 200, Wd), np.float32) for _ in range(3)]
    def win(x, y): return slice(int(round(y)) - N + O, int(round(y)) + N + O), slice(int(round(x)) - N + O, int(round(x)) + N + O)
    def add(it, sg):
        for M, a in zip(maps, m(it[0], it[3], it[4])): M[win(it[1], it[2])] += sg * a
    out = np.ones((H + 200, Wd), np.float32); out[O + int(y0):O + int(y1), O + int(x0):O + int(x1)] = 0
    def e(it, j):
        o, co, nm = m(it[0], it[3], it[4]); w = win(it[1], it[2]); hx, hy = home[j]
        return (o * maps[0][w]).sum() * .35 + (o * maps[1][w]).sum() + (co * maps[0][w]).sum() + 40 * ((o * maps[2][w]).sum() + (nm * maps[0][w]).sum()) + 9 * (o * out[w]).sum() + .35 * ((it[1] - hx) ** 2 + (it[2] - hy) ** 2) + 2.2 * (abs(it[4]) - 5) ** 2
    for it in items: add(it, 1)
    for n in range(iters):
        T0 = 60 * (1 - n / iters) ** 2 + .01; j = int(rng.integers(len(items))); it = items[j]; add(it, -1); a = e(it, j); s = 7 * (1 - n / iters) + 1
        nw = [it[0], it[1] + rng.normal(0, s), it[2] + rng.normal(0, s), it[3], it[4] if rng.random() < .6 else int(np.clip(it[4] + rng.integers(-2, 3), -9, 9))]; b = e(nw, j)
        if b < a or rng.random() < math.exp((a - b) / T0): items[j] = nw
        add(items[j], 1)
    tot = nm = 0
    for j, it in enumerate(items):
        add(it, -1); o, co, n_ = m(it[0], it[3], it[4]); w = win(it[1], it[2]); tot += np.minimum(o * maps[0][w], 1).sum() / o.sum(); nm += (n_ * np.minimum(maps[0][w], 1)).sum(); add(it, 1)
    print('seed', seed, 'mean overlap %.1f%%' % (100 * tot / len(items)), 'name px under a neighbour %.0f' % nm, 'paper left %.0f' % (((maps[0] < .5) * (1 - out)).sum())); return nm * 3 + tot * 100, items
def order(items): return sorted(items, key=lambda a: -a[2])                                 # upper ones lie on lower ones
R20 = [KEYS[i:i + 4] for i in range(0, 20, 4)]
if __name__ == '__main__':
    mode = sys.argv[1]; side = float(sys.argv[2]) if len(sys.argv) > 2 else 80
    if mode == 'wall': best = min((solve(R20, (32, 230, 375, 716), side, sd, 95.5, 280) for sd in range(3)), key=lambda a: a[0])
    else:
        P5 = [['colombia', 'united_kingdom', 'mexico'], ['costa_rica', 'netherlands', 'peru', 'canada'], ['iceland', 'spain', 'italy'], ['australia', 'morocco', 'bahamas', 'france'], ['japan', 'portugal', 'united_states'], ['germany', 'greece', 'brazil']]
        best = min((solve(P5, (32, 160, 375, 860), side, sd, 101, 222) for sd in range(3)), key=lambda a: a[0])
    json.dump(order(best[1]), open(SC5 + mode + (sys.argv[3] if len(sys.argv) > 3 else '') + '.json', 'w')); print(best[0])

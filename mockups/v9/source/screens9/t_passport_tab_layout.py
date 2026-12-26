"""Fits the hand-placed wall to the booklet3 page (foot y 702). Same solver as v5, new box, smaller stickers.
usage: python t_passport_tab_layout.py wall|scroll [seeds]  -> out/v6/passport-tab/<name>.json  [[key, cx, cy, width, tilt], ...] in drawing order"""
import sys; from b_stick_it_in_layout import *
import b_stick_it_in_layout as BL
SC6 = '/home/user/v2/out/v6/passport-tab/'
X0, X1 = 32, 375
def big(it):
    out = []
    for a in m(it[0], it[3], it[4]):
        M = np.zeros((1300, 700), np.float32); r, q = int(round(it[2])) + 100 - N, int(round(it[1])) + 100 - N; M[r:r + 2 * N, q:q + 2 * N] = a; out.append(M > .5)
    return out
def ext(b): ys, xs = np.nonzero(b.any(1))[0] - 100, np.nonzero(b.any(0))[0] - 100; return xs[0], ys[0], xs[-1], ys[-1]
def settle(W, top, foot, steps=80):
    """Small pushes, then the order (who lies on whom) that leaves every name free."""
    n = len(W)
    for step in range(steps):
        for w in W:
            a, b, c_, d = ext(big(w)[0]); w[1] += max(0, X0 - a) - max(0, c_ - X1); w[2] += (max(0, top - b) if top else 0) - max(0, d - foot)
        B = [big(i) for i in W]; C = np.zeros((n, n)); NM = np.zeros((n, n))
        for i in range(n):
            for j in range(n):
                if i != j and abs(W[i][1] - W[j][1]) + abs(W[i][2] - W[j][2]) < 220: NM[i, j] = (B[i][0] & B[j][2]).sum(); C[i, j] = 8 * NM[i, j] + (B[i][0] & B[j][1]).sum()
        o = sorted(range(n), key=lambda i: -W[i][2]); f = lambda q: sum(C[q[v], q[u]] for u in range(n) for v in range(u + 1, n)); go = True; cur = f(o)
        while go:
            go = False
            for a in range(n):
                for b in range(n):
                    p = o[:]; p.insert(b, p.pop(a)); z = f(p)
                    if z < cur - 1e-6: o, cur, go = p, z, True
        pos = {i: p for p, i in enumerate(o)}; bad = [(i, j, NM[i, j]) for i in range(n) for j in range(n) if i != j and pos[i] > pos[j] and NM[i, j] > 0]
        if not bad: break
        for i, j, _ in bad:
            dx, dy = W[i][1] - W[j][1], W[i][2] - W[j][2]; d = math.hypot(dx, dy); q = .6
            for w, g in ((W[i], 1), (W[j], -1)): w[1] += g * dx / d * q; w[2] += g * dy / d * q * .5
    E = [ext(b[0]) for b in B]
    print('steps', step, 'names touched', [(W[i][0], W[j][0], int(v)) for i, j, v in bad], 'box', min(e[0] for e in E), min(e[1] for e in E), max(e[2] for e in E), max(e[3] for e in E), 'art under a neighbour', int(cur)); return cur + 1000 * len(bad), [W[i] for i in o]
if __name__ == '__main__':
    mode = sys.argv[1]; SIDE = float(sys.argv[3]) if len(sys.argv) > 3 else 80; seeds = range(int(sys.argv[2]) if len(sys.argv) > 2 else 3); best = (1e9, None)
    P5 = [['germany', 'peru', 'netherlands', 'japan'], ['costa_rica', 'canada', 'spain', 'united_kingdom'], ['portugal', 'brazil', 'mexico', 'iceland'], ['bahamas', 'united_states', 'france', 'colombia'], ['greece', 'morocco', 'italy', 'australia']]
    for sd in seeds:
        if mode == 'wall': _, W = solve(R20, (32, 226, 375, 690), SIDE, sd, 90.5, 270)
        else: _, W = solve(P5, (32, 160, 375, 676), SIDE, sd, 92, 226)
        r = settle(W, 226 if mode == 'wall' else 0, 690 if mode == 'wall' else 668); best = min(best, r, key=lambda a: a[0])
    json.dump(best[1], open(SC6 + mode + '.json', 'w')); print(best[0])

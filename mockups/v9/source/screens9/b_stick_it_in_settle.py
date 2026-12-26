"""Final pass on a solved wall: ease it under the heading, then choose who lies on whom so that no name is covered. usage: in.json out.json [top_shift] [scale]"""
import sys; A_ = sys.argv; from b_stick_it_in_layout import *
W = json.load(open(SC5 + A_[1])); sh, sc = float(A_[3]), float(A_[4]); ys = [w[2] for w in W]; lo, hi = min(ys), max(ys)
W = [[k, x, y + sh * (1 - (y - lo) / (hi - lo)), round(w * sc), t] for k, x, y, w, t in W]
def big(it):
    out = []
    for a in m(it[0], it[3], it[4]):
        M = np.zeros((1200, 700), np.float32); r, q = int(round(it[2])) + 100 - N, int(round(it[1])) + 100 - N; M[r:r + 2 * N, q:q + 2 * N] = a; out.append(M > .5)
    return out
def keep_in():
    for w, b in zip(W, [big(i) for i in W]):
        xs, ys_ = np.nonzero(b[0].any(0))[0] - 100, np.nonzero(b[0].any(1))[0] - 100; w[1] += max(0, 32 - xs[0]) - max(0, xs[-1] - 375)
        if len(A_) > 5: w[2] += max(0, 226 - ys_[0]) - max(0, ys_[-1] - 717)
for step in range(60):                                                                 # small pushes until nothing but paper edge is shared near a name
    keep_in(); B = [big(i) for i in W]; n = len(W); C = np.zeros((n, n)); 
    for i in range(n):
        for j in range(n):
            if i != j and abs(W[i][1] - W[j][1]) + abs(W[i][2] - W[j][2]) < 220: C[i, j] = 6 * (B[i][0] & B[j][2]).sum() + (B[i][0] & B[j][1]).sum()      # cost if i lies on j
    order_ = sorted(range(n), key=lambda i: -W[i][2]); best = True
    while best:
        best = False
        for a in range(n - 1):
            for b in range(a + 1, n):
                o = order_[:]; o.insert(b, o.pop(a)); f = lambda q: sum(C[q[v], q[u]] for u in range(n) for v in range(u + 1, n))
                if f(o) < f(order_) - 1e-6: order_ = o; best = True
    pos = {i: p for p, i in enumerate(order_)}; bad = [(i, j, (B[i][0] & B[j][2]).sum()) for i in range(n) for j in range(n) if i != j and pos[i] > pos[j] and (B[i][0] & B[j][2]).sum() > 0]
    if not bad: break
    for i, j, _ in bad:
        dx, dy = W[i][1] - W[j][1], W[i][2] - W[j][2]; d = math.hypot(dx, dy); q = .5
        W[i][1] += dx / d * q; W[j][1] -= dx / d * q; W[i][2] += dy / d * q * .4; W[j][2] -= dy / d * q * .4
tops = {W[i][0]: int(np.nonzero(B[i][0].any(1))[0][0]) - 100 for i in range(n)}; bots = max(int(np.nonzero(b[0].any(1))[0][-1]) - 100 for b in B); L_ = min(int(np.nonzero(b[0].any(0))[0][0]) - 100 for b in B); R_ = max(int(np.nonzero(b[0].any(0))[0][-1]) - 100 for b in B)
print('steps', step, 'names touched', [(W[i][0], W[j][0], int(v)) for i, j, v in bad], 'top', sorted(tops.items(), key=lambda t: t[1])[:4], 'bottom', bots, 'left', L_, 'right', R_)
json.dump([W[i] for i in order_], open(SC5 + A_[2], 'w'))

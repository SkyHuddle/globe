"""01 The Map with a message, at the largest ordinary text size."""
from q_large_common import *
from q_globe import CAMERA, picture, groups, drop, marker, wheel_icon

BIG_PIN = 1.18                                               # the markers grow with the text, and find their places at that size


def message(s, title, sub, a, b):
    """The same message, re-flowed: words first, the two actions side by side underneath, 52 high."""
    h = 142; x, y = MARGIN, FLOAT_BOTTOM - h; glass(s, x, y, W, h, RADIUS.toast); put(s, title, x + 16, y + 35, 'body', strong=True); put(s, sub, x + 16, y + 63, 'caption', T.rgba(WHITE, .84)); w = (W - 20 - 8) / 2
    for i, t in enumerate((a, b)): xx = x + 10 + i * (w + 8); s.c.drawPath(capsule(xx, y + h - 62, w, 52), paint(WHITE, .16)); s.changed(); put(s, t, xx + w / 2, y + h - 62 + 33.2, 'caption', align='center', strong=True)
    return y


if __name__ == '__main__':
    s = Screen(); grow(); R_, cx, cy = 184, 201, 418; g, px = picture(dict(CAMERA, cx=cx * 3, cy=cy * 3, radius=R_ * 3)); s.blit(px, 0, 0); K.space(s); s.globe = g      # the globe of map-tab/01, a little higher and smaller
    G = groups(g, box=(6, 396, 128, 786), zoom=BIG_PIN); mx, my = (float(v) / 3 for v in g.project(25.687, -100.316)[:2])      # Monterrey, as in pull-a-pin/05: one more in the marker beside it
    i = min(range(len(G)), key=lambda i: np.hypot(G[i][0] - mx, G[i][1] - my)); G[i] = (*G[i][:2], G[i][2] + 1); print(G, 'sum', sum(q[2] for q in G))
    for x, y, n in G:
        s.c.save(); s.c.translate(x, y); s.c.scale(BIG_PIN, BIG_PIN); s.c.translate(-x, -y); (drop(s, x, y, n) if n > 1 else marker(s, x, y, 16)); s.c.restore(); s.changed()
    for i, (n, w) in enumerate(((19, 'countries'), (23, 'states'), (165, 'cities'))): xx = 201 + (i - 1) * 124; new = i == 2; put(s, n, xx, 109, 'display', COL['NA'] if new else WHITE, 'center'); put(s, w, xx, 137, 'caption', COL['NA'] if new else T.rgba(WHITE, .9), 'center')
    glass(s, 334, 152, 52, 52); s.changed(); wheel_icon(s, 360, 178, scale=52 / 44); print('message top', message(s, 'Monterrey added', 'Mexico · 11 cities', 'Add date', 'Undo'), 'ball', cy - R_, cy + R_); chrome_(s, 0); save(s, OUT + '01-map-large.png')

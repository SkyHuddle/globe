"""Pull a pin 2b, on the way: the pin is held at the left edge, so the ball turns west under it and grows as it goes. Home has moved to the right, Japan and Australia
are coming over the horizon on the left. No place is named while it turns."""
from q_pull_a_pin_common import *


def main():
    g, img = globe(CROSSING); x, y = 70, 470; yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32) / 3
    glow = np.exp(-(xx / 30) ** 1.3 - ((yy - y + 26) / 130) ** 2) * .34; img = img + (np.float32([190, 222, 255]) - img) * glow[..., None]         # the edge wakes up beside the pin
    s = on(img, g); tokyo(s); [drop(s, *q) for q in G.groups(g, skip='JPN')]; place_title(s, 'Turn the globe', 'Keep holding at the edge', T.rgba(WHITE, .86)); H = 46; hy = head_y(y - 13, H)
    for k, a in ((0, 1.), (1, .66), (2, .36)):               # the way it turns, brightest at the edge
        X = 10 + 12 * k; p = skia.Path(); p.moveTo(X + 7, hy - 10); p.lineTo(X, hy); p.lineTo(X + 7, hy + 10)
        for col, w in ((T.rgba(INK, .45 * a), 6), (T.rgba(WHITE, a), 3.2)): s.c.drawPath(p, paint(col, stroke=w))
    s.changed(); finger(s, x + 6, y + 48); pin(s, x, y - 13, h=H, ground=(x, y)); cancel_target(s); save(s, OUT + '02b-turn-the-globe.png')


if __name__ == '__main__': main()

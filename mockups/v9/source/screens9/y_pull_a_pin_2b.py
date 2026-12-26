"""Pull a pin 2b, holding at the edge: keep the pin at the side of the screen and the globe turns that way under it. Same dimmed globe as 2; no place is named while it turns."""
from y_pull_a_pin_common import *


def main():
    b = globe_screen(counts=None, markers=None); img = b.snapshot()[..., :3].astype(np.float32); G0 = np.array([11, 12, 14], np.float32); f = G0 + (img - G0) * .62
    x, y = 66, 470; yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32) / 3; glow = np.exp(-(xx / 34) ** 1.3 - ((yy - y + 16) / 150) ** 2) * .46; f += (255 - f) * glow[..., None]      # the edge wakes up beside the pin
    s = Screen(); s.blit(np.clip(f + .5, 0, 255).astype(np.uint8)); s.globe = b.globe; s.changed()
    place_title(s, 'Turn the globe', 'Keep holding at the edge', T.rgba(WHITE, .86))
    for k, a in ((0, 1.), (1, .66), (2, .36)):                                                       # the way it turns, brightest at the edge
        X = 11 + 12 * k; p = skia.Path(); p.moveTo(X + 7, y - 31); p.lineTo(X, y - 21); p.lineTo(X + 7, y - 11)
        for col, w in ((T.rgba(INK, .45 * a), 6), (T.rgba(WHITE, a), 3.2)): q = paint(col, stroke=w); s.c.drawPath(p, q)
    s.changed(); finger(s, x + 5, y + 42); pin(s, x, y, h=34); cancel_target(s); save(s, OUT + '02b-turn-the-globe.png')


if __name__ == '__main__': main()

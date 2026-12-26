"""Pull a pin 3, let go: the pin is planted. One wave runs out from it over sea and land; the pink arrives behind it, brightest at its front, already calm at the pin."""
from q_pull_a_pin_common import *
WAVE, FILL = 20.0, 16.0                                      # degrees from Sydney: the wave's front, and how far the colour has come


def wave(g, rest, lit, m, line):
    x0, y0, x1, y1 = g._ground()['box']; other = np.zeros((2622, 1206), np.float32); other[y0:y1, x0:x1] = g._ground()['land']; other = other * (1 - np.clip(ndi.gaussian_filter(m, 3) * 4, 0, 1))      # New Zealand, New Guinea and all the rest: the wave passes over them, its colour does not stay
    d = arc(g, *SYDNEY); yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); ox, oy = g.project(*SYDNEY)[:2]; an = np.arctan2(yy - oy, xx - ox)
    edge = FILL * (1 + .045 * np.sin(an * 3 + 1.2) + .035 * np.sin(an * 5 + 2.1) + .018 * np.sin(an * 9 + .4)); on_ = 1 / (1 + np.exp(np.clip((d - edge) / .42, -30, 30))); inside = d < 179
    f = rest.copy(); sea = 1 - m; behind = np.clip(WAVE - d, 0, None); wash = np.exp(-behind / 9.) * (d < WAVE) * inside
    f = f + (LIFT - f) * (wash * sea * (1 - other) * .26)[..., None]        # the water it has crossed keeps some of its light
    f = f + (255 - f) * (wash * other * .14)[..., None]     # other land catches a little plain light as it goes by, no colour
    f = f + (LIFT * .90 - f) * (np.exp(-np.clip(d - edge, 0, None) / 1.9) * m * .70)[..., None]      # the land just ahead of the colour is already warm
    f = f + (lit - f) * (on_ * np.clip(ndi.gaussian_filter(m, 9) * 3, 0, 1))[..., None]                       # Australia as it will stay, with its border and its shade on the sea
    f = f + (np.float32([255, 236, 246]) - f) * (np.exp(-np.abs(d - edge) / np.where(d < edge, 2.3, .55)) * m * .78)[..., None]      # its bright front
    run = 1 / (1 + np.exp(np.clip((d - WAVE) / .5, -30, 30))); f = f + (PALE - f) * (line * run * (1 - on_) * .95)[..., None]             # the wave draws the shoreline as it passes
    # light() adds, it does not paint
    side = .72 + .28 * np.cos(an + 2.3)                      # a little brighter toward the lamp, like everything on this ball
    f = light(f, np.exp(-((d - WAVE + .5) / 1.9) ** 2) * .50 * side * inside * (1 - other), (255, 150, 200)); f = light(f, np.exp(-((d - WAVE) / .46) ** 2) * .90 * side * inside * (1 - .45 * other), (255, 236, 246))
    near = np.exp(-(d / 3.0) ** 2) * .34; return f + (255 - f) * (near * (.45 + .55 * m))[..., None]


def main():
    g, rest = globe(LANDED); g, lit = globe(LANDED, 'AUS'); m, line = masks(g, line=2.8); s = on(wave(g, rest, lit, m, line), g)
    tokyo(s); x, y, _ = at(s, *SYDNEY); marker(s, x, y, 33); fade_globe(s, 690, 780); news(s); save(s, OUT + '03-let-go.png')


if __name__ == '__main__': main()

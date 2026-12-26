"""3 A year filling in, 19 August 2022. Peru is in since May; Brazil pours in from Rio de Janeiro while the year's wedge fills below it."""
from q_year_wheel_common import *
from y_pull_a_pin_common import arc, masks
from q_globe import *                                       # again last: that module brings older versions of the kit's names
from q_year_wheel_common import *
Y, NEWEST, PIN, FRONT, FILL = 2022, 'BRA', 'Rio de Janeiro', 23., 17.5      # degrees on the ball
LON, LAT = -41, 2


def wave(g, rest, lit, m, line, at, front, colour, lift, pale, ring):
    """pull-a-pin/03's one lit wave (q_pull_a_pin_3.wave), here in the colour of the year's continent. front: how far the wave has run; colour: how far the
    colour has come behind it; both in degrees on the ball from `at`. rest and lit are pictures as seen on GROUND."""
    WAVE, FILL = front, colour; d = arc(g, *at); yy, xx = np.mgrid[0:2622, 0:1206].astype(np.float32); ox, oy = g.project(*at)[:2]; an = np.arctan2(yy - oy, xx - ox)
    edge = FILL * (1 + .045 * np.sin(an * 3 + 1.2) + .035 * np.sin(an * 5 + 2.1) + .018 * np.sin(an * 9 + .4)); on_ = 1 / (1 + np.exp(np.clip((d - edge) / .55, -30, 30))); inside = d < 179
    day = np.clip(lit.max(-1) / 225, .25, 1)                  # this ball is seen whole: its shaded side stays shaded
    toward = lambda f, c, k: f + (np.float32(c) * day[..., None] - f) * k[..., None]
    f = rest.copy(); sea = 1 - m; behind = np.clip(WAVE - d, 0, None); wash = np.exp(-behind / 9.) * (d < WAVE) * inside
    f = f + (np.float32(lift) - f) * (wash * sea * .22)[..., None]        # the water it has crossed keeps some of its light
    f = toward(f, np.float32(lift) * .90, np.exp(-np.clip(d - edge, 0, None) / 2.4) * m * .70)      # the land just ahead of the colour is already warm
    f = f + (lit - f) * (on_ * np.clip(ndi.gaussian_filter(m, 6) * 3, 0, 1))[..., None]        # the country as it will stay
    f = toward(f, ring, np.exp(-np.abs(d - edge) / np.where(d < edge, 3.0, .7)) * m * .72)      # its bright front
    run = 1 / (1 + np.exp(np.clip((d - WAVE) / .6, -30, 30))); f = f + (np.float32(pale) - f) * (line * run * (1 - on_) * .95)[..., None]      # the wave draws the shoreline and the border as it passes
    light = lambda f, k, col: 255 - (255 - f) * (1 - np.float32(col) / 255 * k[..., None]); side = .72 + .28 * np.cos(an + 2.3)
    f = light(f, np.exp(-((d - WAVE + .6) / 2.2) ** 2) * .48 * side * inside, lift); f = light(f, np.exp(-((d - WAVE) / .62) ** 2) * .90 * side * inside, ring)
    near = np.exp(-(d / 3.4) ** 2) * .30; return f + (255 - f) * (near * (.45 + .55 * m))[..., None]


def scene():
    old = [k for k in ORDER if YEAR[k] < Y] + ['PER']; st = states_by(Y); cs = cities_by(Y - 1) + [c for c in CITIES if c['first_year'] == Y and (c['country'] == 'PER' or c['name'] == PIN)]
    c = next(c for c in CITIES if c['name'] == PIN); keep = {}
    def img(g, px):
        rest, lit = QG.seen(px), QG.seen(picture(cam(LON, LAT), old + [NEWEST], st)[1]); m, ln = masks(g, NEWEST, 2.4); x, y, *_ = g.project(c['lat'], c['lon']); keep['p'] = (x / 3, y / 3)
        f = wave(g, rest, lit, m, ln, (c['lat'], c['lon']), FRONT, FILL, (90, 235, 160), (226, 255, 238), (232, 255, 242)); g0 = np.float32([11, 12, 14])
        return np.clip((f - g0) * 255 / (255 - g0) + .5, 0, 255).astype(np.uint8)      # planet_screen calls space() after the blit
    s = planet_screen(old, st, cs, LON, LAT, img=img, skip=(PIN,)); marker(s, *keep['p'], 27); return s, [totals(Y - 1)[0] + 2, len(st), len(cs)]


if __name__ == '__main__':
    s, n = scene(); assert n[:2] == [13, 23]; print(n); counts_row(s, n); dial(s, YEARS.index(Y), slots(), level=.5); line(s, [(NAME[k], 1) for k in new_in(Y)], over=f'New in {Y}'); key(s, on=True); closer(s); done(s, '03-a-year-filling.png')

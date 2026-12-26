"""Change 1, alone: unvisited land in the globe's slate. United States, Australia, Settings; and the first two again on the bright sea."""
from p_places_kit import *
import p_places_kit as K_
from q_places_list_common import heading, AIR, BLOCK, latest


def us(sea):
    s = newscreen(); y = Y0; (sea_card if sea else O.us_ground)(s, y); s.c.save(); s.c.clipPath(rrect(X, y, W, 900, RADIUS.card), True); (us_top if sea else O.us_top)(s, y); s.c.restore(); O.edge(s, y)
    O.far_states(s, X + 14, y + 228); head(s, 'united_states', y, '66 cities · 2014 to 2026'); O.count_line(s, 23, 50, 'states', TXT, y + 312); py = y + 324
    for j, k in enumerate(STATES):
        if py + j * ROW > 790: break
        O.state_line(s, k, py + j * ROW, line=j > 0)
    header(s); return s, (742, 789)


def au(sea):
    C_ = tile_cities('australia'); s = newscreen(); Q.bar(s, latest()[-1], Y0); y = Y0 + BAR_H + AIR; heading(s, y, 'No date yet', '1 country'); y += BLOCK; up_ = 12; B = 389 + 138 + 8 - up_
    (region_page if sea else O.region_page)(s, 'australia', y, box=(30, 88, 340, 334), h=372 - up_, been=('NS',), facts='1 city', ends=(346 - up_, 370 - up_), bottom=B)
    O.count_line(s, 1, 8, 'states and territories', TXT, y + 377 - up_); O.region_open(s, 'australia', 'NS', y + 389 - up_, C_, (244, 48, 344, 128)); header(s); return s, (776, 789)


def end(t, name): s, f = t; fade_bottom(s, *f); chrome(s, 1); save(s, OUT + name)


if __name__ == '__main__':
    import q_settings_common as S
    use(False); end(us(False), 'after-06-united-states.png'); end(au(False), 'after-03-australia.png'); s = S.page('Settings'); MT._HILL = .4; r0 = MT._ramp; MT._ramp = lambda v, a, b: (lambda t: t ** 3 * (t * (6 * t - 15) + 10))(np.clip((262 - v) / (262 - 84), 0, 1)); S.draw_settings(s); MT._HILL = 1.; MT._ramp = r0; save(s, OUT + 'after-01-settings.png')
    sheet('ba-unvisited-us.png', 'places-tab/06-united-states.png', 'after-06-united-states.png'); sheet('ba-unvisited-australia.png', 'places-tab/03-australia.png', 'after-03-australia.png'); sheet('ba-unvisited-settings.png', 'settings/01-settings.png', 'after-01-settings.png')
    use(True); bright_tiles(); end(us(True), 'after-06-united-states-with-sea.png'); end(au(True), 'after-03-australia-with-sea.png')

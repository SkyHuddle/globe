"""03 The United States opened: the map with all fifty, then the 23 states on the same navy."""
from y_places_open_common import *
if __name__ == '__main__':
    s = newscreen(); n = ORDER.index('united_states'); bar(s, ORDER[n - 1], Y0); y = Y0 + TILE_H + TILE_GAP; us_ground(s, y)
    s.c.save(); s.c.clipPath(rrect(X, y, W, 900, RADIUS.card), True); us_top(s, y); s.c.restore(); far_states(s, X + 14, y + 226); head(s, 'united_states', y, '23 of 50 states · 66 cities'); py = y + 288
    for j, k in enumerate(STATES):
        if py + j * ROW > 790: break
        state_line(s, k, py + j * ROW, line=j > 0)
    header(s); finish(s, '03-united-states.png', (735, 787)); print('AK' in US, 'HI' in US)

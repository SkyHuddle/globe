"""Places 03: the United States opened. It lists the 23 states, not the 66 cities."""
from w_places_open_common import *


def passport_row(s, y):
    glass(s, PX, y, W - 20, 44); icon(s, 'passport', PX + 29, y + 22, 21, WHITE, weight='fill'); put(s, 'See the states map in your passport', PX + 52, y + 27.6, 'caption'); chevron(s, PX + W - 20 - 20, y + 22, col=WHITE)


if __name__ == '__main__':
    s = newscreen(); n = ORDER.index('united_states'); tile_bar(s, ORDER[n - 1], Y0); y = Y0 + TILE_H + TILE_GAP
    us_map(s, y, 900, (16, 82, W - 14, 262)); head(s, 'united_states', y, '23 of 50 states · 66 cities')
    yy = y + 270; passport_row(s, yy); py = yy + 52; panel(s, PX, py, W - 20, 900)
    for j, k in enumerate(STATES):
        if py + j * ROW > 790: break
        state_row(s, k, PX, py + j * ROW, W - 20, line=j > 0)
    header(s); done(s, '03-united-states.png', fade=(735, 787))

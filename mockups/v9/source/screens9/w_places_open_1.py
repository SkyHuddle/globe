"""Places 02: the United Kingdom opened in place, between Morocco and Brazil."""
from w_places_open_common import *
if __name__ == '__main__':
    s = newscreen(); C = by_latest(tile_cities('united_kingdom')); assert len(C) == 8
    n = ORDER.index('united_kingdom'); tile_bar(s, ORDER[n - 1], Y0); y1, *_ = uk(s, Y0 + TILE_H + TILE_GAP, C, UK_FACTS.format(8))
    tile_bar(s, ORDER[n + 1], y1 + TILE_GAP); tile_bar(s, ORDER[n + 2], y1 + 2 * TILE_GAP + TILE_H); print('card ends', y1)
    header(s); done(s, '02-country-open.png')

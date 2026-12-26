"""Changes 2, 3 and 6: the list and an opened country on one bright sea; the list with a rhythm; the round globe button."""
from p_places_kit import *
from q_places_list_common import base, header as big_header, heading, blocks, by_year, many, BLOCK, AIR, LIST
TALL = 128


def end(s, name, f=(762, 789)): fade_bottom(s, *f); chrome(s, 1); save(s, OUT + name)


def lead(s, country, y, h=TALL, size=108):
    """The newest country: the same tile, 128 high, its sticker 108 (74 in the others), its name one step larger."""
    cx = X + 16 + size / 2 - 2; tx = X + 16 + size + 14 - 2; facts = facts_line(country); map_tile(s, country, y, h, words=max(wide(tile_name(country), 'headline'), wide(facts, 'caption')), tx=tx - X)
    m = y + h / 2; sticker(s, country, cx, m, size); put(s, tile_name(country), tx, m - 2, 'headline'); put(s, facts, tx, m + 23, 'caption'); return y + h


def rhythm(year='title', tall=True):
    s = base(); big_header(s, 'Latest first'); y = LIST; up_, block = dict(title=(37, 49), headline=(33, 43), row=(27, 38))[year]
    for n, (words, col, L) in enumerate(by_year()):
        y += AIR + 6 if n else 0
        if y > 780: break
        text(s, words, MARGIN, y + up_, color=WHITE, **TYPE[year]); s.changed(); put(s, many(len(L), 'country', 'countries'), RIGHT, y + up_, 'caption', TEXT_2, 'right'); y += block
        for c in L:
            if y > 790: break
            if tall and c == L[0] and n == 0: y = lead(s, c, y) + GAP
            else:
                if y + BAR_H / 2 > 785: map_tile(s, c, y); sticker(s, c, X + SX, y + BAR_H / 2, 74)      # a name that the bar would cut is not begun
                else: Q.bar(s, c, y)
                y += BAR_H + GAP
        y -= GAP
    return s


if __name__ == '__main__':
    use(True); bright_tiles()
    s = base(); big_header(s, 'Latest first'); blocks(s, by_year()); end(s, 'after-01-list.png')
    s, y, b, py, P = uk_page(UK); header(s); end(s, 'after-05-country-open.png')
    end(rhythm(), 'after-01-list-rhythm.png'); end(rhythm('headline'), 'after-01-list-rhythm-26.png')
    sheet('ba-tiles-list.png', 'places-tab/01-list.png', 'after-01-list.png'); sheet('ba-tiles-open.png', 'places-tab/05-country-open.png', 'after-05-country-open.png'); sheet('ba-list-rhythm.png', 'places-tab/01-list.png', 'after-01-list-rhythm.png'); sheet('ba-list-rhythm-26.png', 'places-tab/01-list.png', 'after-01-list-rhythm-26.png')

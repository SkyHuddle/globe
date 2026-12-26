"""02 The Places list, at the largest ordinary text size."""
from q_large_common import *
H = 128


def big_tile(s, c, y):
    N = tile_name(c).split() if c.startswith('united') else [tile_name(c)]; F = facts_line(c).split(' · '); map_w = max(wide(t, 'row') for t in N) + 8; Q.TX, keep = 112, Q.TX; Q.map_tile(s, c, y, h=H, words=map_w); Q.TX = keep
    sticker(s, c, X + 57, y + H / 2, 88); lead, l2 = 30, 25; tot = len(N) * lead + len(F) * l2; b = y + (H - tot) / 2 + 23
    for t in N: put(s, t, X + 112, b, 'row'); b += lead
    b -= 3
    for t in F: text(s, t, X + 112, b, color=T.rgba(WHITE, .94), **TYPE['caption']); s.changed(); b += l2


if __name__ == '__main__':
    s = base(); grow(); put(s, 'Places', X, 101, 'title'); put(s, '19 countries', X, 136, 'caption', TEXT_2); put(s, '164 cities', X, 161, 'caption', TEXT_2)
    s.changed(); glass(s, RIGHT - 52, 58, 52, 52); icon(s, 'magnifying-glass', RIGHT - 26, 84, 25, WHITE, weight='bold'); pill(s, 'Latest first', RIGHT, 118)
    y = 178; put(s, '', X, y); text(s, '2026', X, y + 34, color=WHITE, **TYPE['row']); put(s, '6 countries', RIGHT, y + 34, 'caption', TEXT_2, 'right'); y += 48
    for c in latest():
        if y > 780: break
        big_tile(s, c, y); y += H + GAP
    fade_bottom(s, 764, 786); chrome_(s, 1); save(s, OUT + '02-places-large.png')

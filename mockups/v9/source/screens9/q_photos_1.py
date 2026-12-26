"""01 The offer, some days later in Places: photos that turn into our markers and land on our map."""
from q_photos_art import *
AH = 132
TILE = 0xFF12264A                                            # the card is navy like the light it stands in, not the kit's charcoal


def art(s, x, y, w=CONTENT_W, h=AH, melt=12, r=(28, 28, 0, 0), ground_=TILE):
    pr = world_strip(s, x, y, w, h, lon=16, lat=25.3, k=1.30, melt=melt, r=r, ground_=ground_); peru, lisbon, tokyo = pr(-10, -74.5), pr(39.2, -8), pr(36, 138)
    A, C = (x + 109, y + 38), (x + 268, y + 36)                # two photos still in the air, the third is already half a marker
    path_dots(s, (A[0] - 12, A[1] + 22), (peru[0] + 3, peru[1] - 24), (-4, 8), 5); path_dots(s, (C[0] + 24, C[1] - 2), (tokyo[0] - 6, tokyo[1] - 22), (8, -16), 5)
    turning(s, A[0], A[1] + 23, 21.5, 0, 'terraces', WHITE, ring=0, turn=-7); turning(s, *lisbon, 12.5, .8, 'tram', COL['EU'], ring=1.8); turning(s, C[0], C[1] + 21, 21, 0, 'dusk', WHITE, ring=0, turn=6)
    teardrop(s, *peru, 8.6, COL['SA']); teardrop(s, *tokyo, 8.6, COL['AS']); return pr


def screen():
    s = Screen(); header(s, '19 countries · 6 cities'); y, h = 184 + QP.GAP, AH + 123      # 8 under the field, as between the tiles
    s.c.drawPath(rrect(MARGIN, y, CONTENT_W, h, RADIUS.card), paint(TILE)); s.changed()
    art(s, MARGIN, y)
    t = y + AH; put(s, 'Find places in my photos', INSET, t + 20, 'row', max_w=338); put(s, 'Photos stay on your phone', INSET, t + 42, 'caption', TEXT_2)
    w = wide('Not now', 'body', True) + 40; quiet_button(s, 'Not now', INSET, t + 57, w); primary_button(s, 'Look in my photos', INSET + w + 8, t + 57, CONTENT_W - 32 - w - 8)
    y = bars(s, y + h + QP.GAP, [('united_states', '23 states · 3 cities', True), ('italy', '1 city'), ('mexico', '2 cities')])
    y = bars(s, heading(s, y, 'No cities yet', '16 countries'), [k for k in DAY_ONE if k not in ('italy', 'mexico')][:2]); return s


if __name__ == '__main__':
    s = screen(); fade_bottom(s, 738, 784); chrome(s, 1); finish(s, '01-offer.png')

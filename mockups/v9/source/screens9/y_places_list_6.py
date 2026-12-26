"""12 The latest-first list near its end, in the FIRST WEEK: the person of year-wheel/05, not the 164-city sample. Three countries have a year; the other
sixteen wait in one last group, A to Z."""
from y_places_list_common import *
DATED = [('mexico', 2026, '2 cities · 2026'), ('brazil', 2022, 'No cities yet · 2022'), ('italy', 2018, '1 city · 2018')]      # as on the wheel: Mexico City and Oaxaca, no city in Brazil, Rome
if __name__ == '__main__':
    s = base(); W_ = sorted((c for c in ALL if c not in [d[0] for d in DATED]), key=tile_name); assert len(W_) == 16; print(W_)
    y = 134; bar(s, 'mexico', y - AIR - TILE_H, DATED[0][2])                      # its year has scrolled away under the header
    for c, n, f in DATED[1:]: heading(s, y, str(n), '1 country'); bar(s, c, y + BLOCK, f); y += BLOCK + TILE_H + AIR
    heading(s, y, 'No date yet', '16 countries'); y += BLOCK
    for c in W_:
        if y > 790: break
        bar(s, c, y, 'Add a year'); print(c, y, y + TILE_H); y += TILE_H + TILE_GAP
    s.c.drawRect(skia.Rect.MakeWH(402, 104), paint(GROUND)); s.c.drawRect(skia.Rect.MakeLTRB(0, 104, 402, 122), paint(shader=linear(0, 104, 0, 122, [GROUND, T.rgba(GROUND, 0)]))); s.changed()
    Y.header(s); done(s, '12-no-date-yet.png', (762, 789))

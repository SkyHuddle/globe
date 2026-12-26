"""11 The latest-first list near its end, in the FIRST WEEK: the person of year-wheel/05, not the 164-city sample. Three countries have a year; the other
sixteen wait in one last group, A to Z."""
from q_places_list_common import *
DATED = [('mexico', 2026, '2 cities · 2026'), ('brazil', 2022, 'No cities yet · 2022'), ('italy', 2018, '1 city · 2018')]      # as on the wheel: Mexico City and Oaxaca, no city in Brazil, Rome
if __name__ == '__main__':
    s = base(); W_ = sorted((c for c in ALL if c not in [d[0] for d in DATED]), key=tile_name); assert len(W_) == 16; print(W_)
    y = 134; bar(s, 'mexico', y - AIR - BAR_H, DATED[0][2])                      # its year has scrolled away under the header
    for c, n, f in DATED[1:]: heading(s, y, str(n), '1 country'); bar(s, c, y + BLOCK, f); y += BLOCK + BAR_H + AIR
    heading(s, y, 'No date yet', '16 countries'); y += BLOCK
    for c in W_:
        if y > 790: break
        bar(s, c, y, 'Add date'); print(c, y, y + BAR_H); y += BAR_H + GAP
    under_header(s)
    Y.header(s); done(s, '11-no-date-yet.png', (778, 789))

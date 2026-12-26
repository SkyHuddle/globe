"""02 Canada opened: five of thirteen, lit from the cities that are already there. Nothing to tick."""
from q_places_open_common import *
CAN = {}
for q in by_latest(tile_cities('canada')): CAN.setdefault(R.IN[q['name']], []).append(q)
LAST = {k: max(max(q['years']) for q in v) for k, v in CAN.items()}
KEYS = sorted(CAN, key=lambda k: (-LAST[k], -len(CAN[k]), k)); FACTS = '8 cities · 2014 to 2022'; assert len(KEYS) == 5, KEYS
names = lambda k: ', '.join({'Québec': 'Québec City'}.get(q['name'], q['name']) for q in CAN[k])      # the province is Quebec, its city Québec City
MAP = dict(box=(26, 76, 344, 342), h=372, been=tuple(sorted(CAN)), facts=FACTS, ends=(336, 368))
if __name__ == '__main__':
    s = newscreen(); y = Y0; region_page(s, 'canada', y, **MAP); print(KEYS, LAST)
    count_line(s, 5, 13, 'provinces and territories', TXT, y + 377); py = y + 389; globe_button(s, py)      # the map's own corner, above the list
    for j, k in enumerate(KEYS): region_line(s, 'canada', k, py + j * 52, names(k), LAST[k], line=j > 0)
    header(s); finish(s, '02-canada.png', (748, 789))
    # 04: Ontario unfolded, the map scrolled away under the header
    s = newscreen(); y = Y0; b = y + BAR_H + 190 + 5 * 52 + 12; us_ground(s, y, b - y); edge(s, y, b - y); head(s, 'canada', y, FACTS)
    yy = y + BAR_H; yk = 0
    for k in KEYS:
        if k == 'ON': yy = region_open(s, 'canada', k, yy + 4, CAN[k], (226, 40, 346, 176), LAST[k]) + 4; yk = 0; continue
        region_line(s, 'canada', k, yy, names(k), LAST[k], line=yk > 0); yy += 52; yk += 1
    hairline(s, NAME_X, END + 6, yy); icon(s, 'plus', MARK, yy + 30, 18, WHITE, weight='bold'); put(s, 'Add a city in Canada', NAME_X, yy + 36, 'body'); globe_button(s, b)      # the map has scrolled away: the card's own corner
    n = ORDER.index('canada'); bar(s, ORDER[n + 1], b + GAP); header(s); finish(s, '04-province.png', (756, 789)); print('card ends', b, ORDER[n - 1:n + 3])

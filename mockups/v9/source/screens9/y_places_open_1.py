"""02 The United Kingdom opened in place, and 11 its "..." menu."""
from y_places_open_common import *
if __name__ == '__main__':
    s, y, b, py, P = uk_page(UK); print('card ends', b); header(s); finish(s, '02-country-open.png')
    s, y, b, py, P = uk_page(UK); header(s); fade_bottom(s, 762, 789); chrome(s, 1); dim(s); head(s, 'united_kingdom', y, UK_FACTS.format(8), more=True)
    w = 220; print(menu(s, RIGHT - 10 - w, y + MORE[1] + 13 + 14, w, [('Show on map', 'globe-hemisphere-west', False, WHITE), ('Add a city', 'plus', False, WHITE), None, ('Remove country', 'trash', False, RED)])); save(s, OUT + '11-country-menu.png')

"""05 The United Kingdom opened in place, and 09 its "..." menu."""
from q_places_open_common import *
if __name__ == '__main__':
    s, y, b, py, P = uk_page(UK); print('card ends', b); header(s); finish(s, '05-country-open.png')
    s, y, b, py, P = uk_page(UK); header(s); fade_bottom(s, 762, 789); chrome(s, 1); dim(s, .26); Q._d(s, MORE[0], y + MORE[1], 'dots-three', lit=True)      # a quarter, evenly; only the pressed button is lit
    w = 220; print(menu(s, RIGHT - 10 - w, y + MORE[1] + 18 + 8, w, [('Show on map', 'globe-hemisphere-west', False, WHITE), ('Add a city', 'plus', False, WHITE), None, ('Remove country', 'trash', False, RED)])); save(s, OUT + '09-country-menu.png')

"""10 The order menu."""
from q_places_list_common import *
from q_places_list_1 import draw
if __name__ == '__main__':
    s = draw(open_=True); fade_bottom(s, 762, 789); chrome(s, 1); dim(s, .26); order_button(s, 'Latest first', open_=True)
    menu(s, 166, 192, 220, [('Latest first', 'check', True, WHITE), ('By continent', None, False, WHITE), ('A to Z', None, False, WHITE)]); save(s, OUT + '10-order-menu.png')

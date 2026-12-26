"""06 The order menu. Three orders; it ends in the middle of a card."""
from y_places_list_common import *
from y_places_list_1 import draw
if __name__ == '__main__':
    s = draw(open_=True); fade_bottom(s, 752, 787); chrome(s, 1); dim(s); order_button(s, 'Latest first', open_=True)
    print(menu(s, 166, 192, 220, [('Latest first', 'check', True, WHITE), ('By continent', None, False, WHITE), ('A to Z', None, False, WHITE)])); save(s, OUT + '06-order-menu.png')

"""13 A city row swiped: it slides left and uncovers two round controls, a glass calendar ("Change date") and a red bin ("Remove Bath"). 13b the moment after."""
from q_places_open_common import *


def swiped():
    """The screen behind steps back by a quarter, as behind a menu: you are still in the list."""
    s, y, b, py, P = uk_page(UK); header(s); fade_bottom(s, 762, 789); chrome(s, 1); dim(s, .26)
    swiped_row(s, 'Bath', 2026, py + [q['name'] for q in UK].index('Bath') * ROW); save(s, OUT + '13-remove-a-place.png')


def removed():
    """The list ends with the opened card: the next tile would only look out between it and the message."""
    C = [q for q in UK if q['name'] != 'Bath']; s, y, b, py, P = uk_page(C); print('card ends', b); header(s); fade_bottom(s, b, b + .4); toast(s, 'Bath removed', action='Undo'); chrome(s, 1); save(s, OUT + '13b-removed.png')


if __name__ == '__main__': swiped(); removed()

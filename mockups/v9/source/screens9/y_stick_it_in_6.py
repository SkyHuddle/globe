"""6: three countries added in one go. Three spaces on the page, three stickers on one paper, the first on top;
the two behind are fanned so far that only their pictures look out, never a scrap of their names."""
from y_stick_it_in_common import *
NEW = ('australia', 'new_zealand', 'ireland')
if __name__ == '__main__':
    A = wall22(); s = page(22)
    def draw():
        for k, t, q, u in (('australia', 'Australia', 'OC', 0), ('new_zealand', ('New', 'Zealand'), 'OC', -15), ('ireland', 'Ireland', 'EU', -6)): space_for(s, *slot(A, k), t, q, u, dict(new_zealand=5, ireland=-2).get(k, 1))
        wall(s.c, A, NEW)
    scrolled(s, draw, (400, 270), top=True)
    card(s, '3 new', 'stickers', tx=101, button='Stick them all for me', stickers=(('ireland', 71, 749, 40, 88), ('new_zealand', 64, 741, 40, 82), ('australia', 44, 746, 47, -5))); end7(s, '06-three-waiting.png', dot=2, dot_color=WHITE)

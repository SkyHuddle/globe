"""6: three countries added in one go. Three spaces on the page, three stickers on one paper, side by side and whole, so that every name can be read; the first has its corner up."""
from q_stick_it_in_common import *
NEW = ('australia', 'new_zealand', 'ireland')
if __name__ == '__main__':
    A = wall22(); s = page(22)
    def draw():
        for k, t, q, u in (('australia', 'Australia', 'OC', 0), ('new_zealand', ('New', 'Zealand'), 'OC', -15), ('ireland', 'Ireland', 'EU', -6)): space_for(s, *slot(A, k), t, q, u, dict(new_zealand=5, ireland=-2).get(k, 1))
        wall(s.c, A, NEW)
    scrolled(s, draw, top=True)
    card(s, '3 stickers', 'are waiting', tx=133, button='Stick them all', stickers=(('ireland', 110.5, 749.5, 31, 4), ('new_zealand', 76, 749, 31, -3), ('australia', 39.5, 747.5, 37, -4))); end8(s, '06-three-waiting.png', dot=2, dot_color=WHITE)

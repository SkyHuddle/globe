"""Store 2: Every country is a sticker. No phone: the stickers alone, three times their size on the page, two across. Every upper one lies on the one below by its white edge only: no head and no name is covered. The last row runs off the picture. python3 q_store_2b.py"""
from q_store_common import *
L_ = (('iceland', 112, 288, 194, -5), ('costa_rica', 320, 303, 200, 5), ('peru', 111, 514, 190, 4), ('japan', 319, 519, 198, -4), ('united_states', 117, 727, 194, -4), ('portugal', 318, 731, 204, 4),
      ('canada', 190, 938, 176, 3), ('bahamas', 358, 934, 172, -4))      # the last two run off the foot of the picture: there are more
if __name__ == '__main__':
    s = page(COL['AS'], ('Every country', 'is a sticker.'))
    seam(s, 2)                                               # first: Mexico lies under the others, its name still free
    for a in reversed(L_): stick(s.c, *a)
    s.changed(); done(s, '02-every-country-is-a-sticker.png')

"""Store 2, proposed: no phone. Nine stickers at three times their size on the wall, two across, laid like the lid of a laptop: every upper one lies on the one below, so no name is covered."""
from p_store_1 import *
L = (('iceland', 114, 288, 192, -6), ('peru', 322, 300, 190, 6), ('brazil', 108, 466, 204, 4), ('japan', 320, 476, 200, -4), ('united_states', 112, 634, 200, -4), ('portugal', 322, 652, 208, 5), ('morocco', 171, 810, 174, -2), ('bahamas', 345, 824, 166, 4))
if __name__ == '__main__':
    s = page(COL['AS'], ('Every country', 'is a sticker.'))
    for a in reversed(L): stick(s.c, *a)
    seam(s, 2); s.changed(); s.save(OUT9 + 'after-store-2.png'); ba_sheet(NOW + 'app-store/02-every-country-is-a-sticker.png', OUT9 + 'after-store-2.png', 'ba-store-2.png')

"""08 By continent. Home comes first in its group, as in first launch; the rest latest first."""
from q_places_list_common import *
if __name__ == '__main__':
    words = Q.bar_words; Q.bar_words = lambda s, c, y, *a: words(s, c, y, *a) if y + BAR_H / 2 < 785 else sticker(s, c, X + SX, y + BAR_H / 2, 74)      # a tile whose name would be cut by the bar shows only its head
    s = base(); header(s, 'By continent'); L = latest(); blocks(s, [(CNAME[q], COL[q], sorted((c for c in L if CONT[c] == q), key=lambda c: c != 'united_states')) for q in ('NA', 'SA', 'EU', 'AF', 'AS')]); done(s, '08-by-continent.png')
    Q.bar_words = words; s = Screen(402, 1900, 2); ground(s)                      # a proof of all twenty tiles, for the eye only
    for i, c in enumerate([*ALL, 'australia']): bar(s, c, 10 + i * 96)
    s.save('/home/user/v2/out/v9/places-tab/all.png')

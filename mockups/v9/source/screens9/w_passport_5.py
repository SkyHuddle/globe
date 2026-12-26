"""5: page 3, United States. Every visited state a small vinyl sticker in its region's colour, the small ones as chips on the map."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import p6_03_united_states as U
from w_passport_common import *
from p2_passport_page import REGION, RCOL
from passport.data import STATES
s = page7(3); of_line(s, 23, 'of 50 states', BASE)
U.MY = 250; U.usmap(s); s.changed(); b = U.MY + 605 * U.K; y = b + 34; g = 8; w = (R - L - g) / 2; h = 62; tot = [0, 0]
for i, (r, col) in enumerate(RCOL.items()):
    al = [q for q in REGION[r].split() if q != 'DC']; n = sum(q in STATES for q in al); tot[0] += n; tot[1] += len(al); x, yy = L + (i % 2) * (w + g), y + (i // 2) * (h + g)
    s.c.drawPath(rrect(x, yy, w, h, 12), paint(col)); s.changed(); say(s, r, x + 14, yy + 27, 'body', INK, strong=True); say(s, f'{n} of {len(al)}', x + 14, yy + 47, 'caption', INK)
assert tot == [23, 50]; y += 2 * h + g; say(s, 'First state: Illinois · Jun 2014', L, y + 32, 'caption', SOFT); print('map to', b, 'blocks to', y); check(); end7(s, '05-united-states.png')

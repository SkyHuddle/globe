"""5: page 3, United States. Every visited state is a small vinyl sticker in North America's coral, whichever part of the country it is in.
The four regions are plain counts. Codes: one face, 12 to 14 pt; a state its code does not fit in gets it in the water beside it, or on a chip."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import p6_03_united_states as U
from y_passport_common import *
from p2_passport_page import REGION
from passport.data import STATES
U.FILL = {c: COL['NA'] for c in STATES}
U.S.code_font = lambda z, mar: art_font(z, 95 if mar >= .5 else 84, 760)
U.font = lambda z, w, g: art_font(z, max(88 if w == 90 else w, 84), g)      # no code narrower than this
_seat = U.S.seat; U.S.seat = lambda p, over, code, sizes: None if code in ('LA', 'FL', 'VA', 'SC') else _seat(p, over, code, sizes)      # placed by hand below
U.SIZES = ((14, 2.0), (13, 1.4), (12, 1.0), (12, .5), (12, .35), (12, .15))
U.CW = 23.6; U.COLX = R - U.CW / 2; U.CHIPS = {k: (U.COLX if x > 330 else x + (k == 'NH') * 1.6, yy) for k, (x, yy) in U.CHIPS.items()}      # room for "WV"
U.LEAD = 0xFFB4AC9A                                           # the lines to the chips step back
s = page7(3); of_line(s, 23, 'of 50 states', BASE)
say(s, 'First state: Illinois · Jun 2014', L, BASE + 24, 'caption', SOFT)
U.MY = 262; U.usmap(s); s.changed()
for q, x, yy, w_, g_, col in (('LA', 231, 445.5, 95, 760, INK), ('FL', 283, 445.5, 95, 760, INK), ('VA', 313.5, 361.5, 84, 600, U.CODE_Q), ('SC', 300, 392.5, 84, 600, U.CODE_Q)): art_put(s, q, x, yy + 12 * CAP / 2, art_font(12, w_, g_), col, 'c')      # LA and FL: in the water, beside their states
s.changed(); b = U.MY + 605 * U.K
y = b + 24; h = 45; tot = [0, 0]
for i, r in enumerate(('West', 'Midwest', 'South', 'Northeast')):
    al = [q for q in REGION[r].split() if q != 'DC']; n = sum(q in STATES for q in al); tot[0] += n; tot[1] += len(al); yy = y + i * h
    hairline(s, L, R, yy, 'paper'); say(s, r, L, yy + 28.5, 'body', INK, strong=True); say(s, f'{n} of {len(al)}', R, yy + 28.5, 'body', INK, 'right')
assert tot == [23, 50]; print('map to', b, 'rows to', y + 4 * h); check(); end7(s, '05-united-states.png')

"""5: page 3, United States. Every visited state is a small vinyl sticker in North America's coral, whichever part of the country it is in.
The four regions are plain counts. Codes: one face, 14 pt where it fits and 12 elsewhere; a state its code does not fit in gets it in the water beside it, or on a chip."""
import q_air                                                 # more air after a figure that ends in 1
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import p6_03_united_states as U
from q_passport_common import *
from p2_passport_page import REGION
from passport.data import STATES
U.FILL = {c: COL['NA'] for c in STATES}
U.S.code_font = lambda z, mar: art_font(z, 95 if mar >= .5 else 84, 760)
U.font = lambda z, w, g: art_font(z, max(88 if w == 90 else w, 84), g)      # no code narrower than this
_seat = U.S.seat; NUDGE = dict(KY=.67)
def seat8(p, over, code, sizes):
    got = None if code in ('LA', 'FL', 'VA', 'SC', 'ME', 'MS', 'NY') else _seat(p, over, code, sizes); return got and (got[0], got[1] + NUDGE.get(code, 0), got[2])
U.S.seat = seat8      # placed by hand below
U.SIZES = ((14, 2.0), (12, 1.0), (12, .5), (12, .35), (12, .15))
U.CW = 23.6; U.COLX = R - U.CW / 2; U.CHIPS = {k: (U.COLX if x > 330 else x + (k == 'NH') * 1.6, yy) for k, (x, yy) in U.CHIPS.items()}      # room for "WV"
U.LEAD = 0xFF9A917D                                           # the lines to the chips step back
s = page8(3); of_line(s, 23, 'of 50 states', BASE)
say(s, 'First state: Illinois · Jun 2014', L, BASE + 24, 'caption', SOFT)
U.MY = 262; U.HAND = dict(NC=(U.HAND['NC'][0] - 5, U.HAND['NC'][1] - 1.67)); U.usmap(s); s.changed()
m_ = skia.Path(); m_.moveTo(245.3, 413.3); m_.lineTo(253.7, 429); s.c.drawPath(m_, U.rounded(paint(U.LEAD, stroke=.8))); s.c.drawCircle(245.3, 413.3, 1.3, paint(U.LEAD)); s.changed()      # Mississippi's line, as West Virginia's
for q, x, yy, w_, g_, col in (('LA', 231, 445.5, 95, 760, INK), ('FL', 283, 445.5, 95, 760, INK), ('VA', 313.8, 362.8, 84, 600, U.CODE_Q), ('SC', 302, 392.8, 84, 600, U.CODE_Q), ('NY', 299.5, 308.7, 95, 760, INK), ('MS', 263.3, 436.2, 84, 600, U.CODE_Q), ('ME', 356.6, 311.2, 90, 600, U.CODE_Q)): art_put(s, q, x, yy + 12 * CAP / 2, art_font(12, w_, g_), col, 'c')      # LA, FL, NY, MS and ME: in the water, beside their states, 2 and more clear of every coast
s.changed(); b = U.MY + 605 * U.K
y = b + 24; h = 47; tot = [0, 0]
for i, r in enumerate(('West', 'Midwest', 'South', 'Northeast')):
    al = [q for q in REGION[r].split() if q != 'DC']; n = sum(q in STATES for q in al); tot[0] += n; tot[1] += len(al); yy = y + i * h
    hairline(s, L, R, yy, 'paper'); say(s, r, L, yy + 28.5, 'body', INK, strong=True); say(s, f'{n} of {len(al)}', R, yy + 28.5, 'body', INK, 'right')
assert tot == [23, 50]; print('map to', b, 'rows to', y + 4 * h); check(); end8(s, '05-united-states.png')

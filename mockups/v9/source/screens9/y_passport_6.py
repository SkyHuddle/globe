"""6: page 2 with Australia waiting. The count already says 20, its place is kept, and the sticker lies on its paper under the book.
Drawn with the stick-it-in set's own pieces, so this moment has one drawing in the app."""
from y_stick_it_in_common import *
A = wall20(); report(A, skip=('australia',)); s = page(20); space_for(s, *slot(A), 'Australia'); wall(s.c, A, ('australia',)); s.changed(); card(s, 'Australia', 'sticker is waiting')
PC.end7(s, '06-a-country-is-waiting.png', dot=2, dot_color=COL['OC'])

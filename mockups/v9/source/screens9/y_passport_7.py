"""7: Overview at the same moment. Every count has already moved (20, 165, 6 of 7) and Oceania is filled in; the same paper card waits under the book."""
from y_stick_it_in_common import *
import y_passport_2 as O
keep = PC.pager; PC.pager = lambda *_: None
s = O.overview(20, 165, list(SHARE) + [('OC', 1)]); PC.pager = keep; card(s, 'Australia', 'sticker is waiting')
PC.end7(s, '07-overview-while-it-waits.png', dot=2, dot_color=COL['OC'])

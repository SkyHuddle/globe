import sys
import p_book_kit as BK
from p_book_kit import *
import p_book_cover as CV, q_passport_2 as Q2, q_passport_3 as Q3
which = sys.argv[1:] or ['violet', 'navy']
for w in which:
    use(w); CV.cover(OUTB + f'after-01-cover-{w}.png'); done(Q2.overview(), f'after-02-overview-{w}.png'); done(Q3.countries(), f'after-03-countries-{w}.png')

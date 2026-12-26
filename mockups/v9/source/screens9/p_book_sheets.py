from p_book_sheet import *
O = '/home/user/v2/out/v9t/book/'; P = NOW + 'passport/'; A, B = 'Violet, tinted glass', 'Navy'
for k, f in (('cover', '01-cover'), ('overview', '02-overview'), ('countries', '03-countries')): sheet(O + f'ba-ground-{k}.png', [('Now', P + f + '.png'), (A, O + f'after-{f}-violet.png'), (B, O + f'after-{f}-navy.png')])
sheet(O + 'ba-open-book.png', [('Now', P + '02-overview.png'), ('Proposed', O + 'after-02-overview-open-book.png')])
sheet(O + 'ba-cover-gold.png', [('Now', P + '01-cover.png'), ('Proposed', O + 'after-01-cover-one-light.png')])
sheet(O + 'ba-backing-paper.png', [('Now', P + '06-a-country-is-waiting.png'), ('Proposed', O + 'after-06-a-country-is-waiting.png')])
T3 = [NOW + 'map-tab/01-home.png', NOW + 'places-tab/01-list.png']
rows(O + 'three-tabs.png', [('Now', T3 + [P + '01-cover.png']), (A, T3 + [O + 'after-01-cover-violet.png']), (B, T3 + [O + 'after-01-cover-navy.png'])], 2 / 3)

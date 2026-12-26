"""05 Places, grouped by continent."""
from y_places_list_common import *
if __name__ == '__main__':
    s = base(); header(s, 'By continent'); L = latest()
    G = [(CNAME[q], COL[q], [c for c in L if CONT[c] == q]) for q in ('NA', 'SA', 'EU', 'AF', 'AS')]
    blocks(s, G); done(s, '05-by-continent.png', (746, 787))

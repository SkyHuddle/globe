"""Places, grouped by continent.  python3 w_places_list_3.py"""
from w_places_list_common import *


def main():
    s = base(); header(s, 'By continent'); L = latest()
    G = [(CNAME[q], COL[q], [c for c in L if CONT[c] == q]) for q in ('NA', 'SA', 'EU', 'AF', 'AS')]
    blocks(s, G, facts=lambda c: f"{many(len(tile_cities(c)), 'city', 'cities')} · {YEAR[c]}"); done(s, '05-by-continent.png')


if __name__ == '__main__': main()

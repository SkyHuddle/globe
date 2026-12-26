"""01 The list at rest."""
from q_places_list_common import *
def draw(open_=False): s = base(); header(s, 'Latest first', open_=open_); blocks(s, by_year(), first_count=not open_); return s
if __name__ == '__main__': done(draw(), '01-list.png', (762, 789))

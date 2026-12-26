"""Places, the list at rest, latest visit first, in blocks by year.  python3 w_places_list_1.py"""
from w_places_list_common import *


def draw(open_=False): s = base(); header(s, 'Latest first', open_=open_); blocks(s, by_year()); return s


if __name__ == '__main__': done(draw(), '01-stack.png')

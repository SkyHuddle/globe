"""Places, the list at rest, latest visit first, in blocks by year.  python3 y_places_list_1.py"""
from y_places_list_common import *


def draw(open_=False):
    s = base(); header(s, 'Latest first', open_=open_); blocks(s, by_year(), first_count=not open_)           # an open menu covers the first count: no letter scraps beside it
    return s


if __name__ == '__main__': done(draw(), '01-stack.png')

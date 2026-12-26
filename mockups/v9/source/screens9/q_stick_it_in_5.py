"""5a: day one. Eighteen are in, the home country's is yours. 5b: more than twenty, the page scrolls inside the book."""
from q_stick_it_in_common import *
def day_one():
    Q8.HOLDS.clear()                                          # the first day: no photo behind anything yet, so no fold
    A = wall20(); out = ('australia', 'united_states'); report(A, skip=out); s = page(19); space_for(s, *slot(A, 'united_states'), 'USA', 'NA'); wall(s.c, A, out); s.changed()
    for i, t in enumerate(('We stuck', 'the other', '18 in', 'for you')): say(s, t, 333, 618 + 19 * i, 'caption', SOFT, 'center')      # in the free place at the foot of the page: the rows need not move for it
    card(s, 'This one is yours', 'Drag it to its spot', stickers=(('united_states', 49, 745, 54, -4),), fold=(.17, -.25, -40)); end8(s, '05a-day-one.png', dot=2, dot_color=COL['NA'])
def many():
    """At rest at the top. From the twenty-first country on, the rows stand a little further apart, so that the last one is cut by the page's foot: there is more below."""
    A = [[k, x, 222 + (y - 222) * 1.145, w, t] for k, x, y, w, t in wall20()]; report(A); s = page(32, footer=True); scrolled(s, lambda: wall(s.c, A), foot=True); end8(s, '05b-more-than-twenty.png')
if __name__ == '__main__': {'a': day_one, 'b': many}[sys.argv[1]]()

"""5a: day one. Eighteen are in, the home country's is yours. 5b: more than twenty, the page scrolls inside the book."""
from y_stick_it_in_common import *
def day_one():
    A = wall20(); out = ('australia', 'united_states'); report(A, skip=out); s = page(19); space_for(s, *slot(A, 'united_states'), ('United', 'States'), 'NA'); wall(s.c, A, out); s.changed()
    for i, q in enumerate(('We stuck the other', '18 in for you')): say(s, q, R, 191 + 19 * i, 'caption', SOFT, 'right')
    card(s, 'This one is yours', 'Drag it to its spot', stickers=(('united_states', *ON_PAPER),)); end7(s, '05a-day-one.png', dot=2, dot_color=COL['NA'])
def many():
    A = [[k, x, 276.5 + (y - 276.5) * 1.155, w, t] for k, x, y, w, t in wall20()]; report(A); s = page(32, footer=True); scrolled(s, lambda: wall(s.c, A), (232, 278), foot=True); end7(s, '05b-more-than-twenty.png')
if __name__ == '__main__': {'a': day_one, 'b': many}[sys.argv[1]]()

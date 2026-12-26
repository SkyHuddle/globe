"""1: the page already counts 20; a dashed space with Australia's name waits, and the sticker lies on its paper under the book."""
from y_stick_it_in_common import *
if __name__ == '__main__':
    A = wall20(); report(A, skip=('australia',)); s = page(20); space_for(s, *slot(A), 'Australia'); wall(s.c, A, ('australia',)); s.changed(); card(s, 'Australia', 'sticker is waiting'); end7(s, '01-it-arrives.png', dot=2)

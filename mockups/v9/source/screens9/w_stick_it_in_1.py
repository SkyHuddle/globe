"""1: the page already counts 20; a dashed space with Australia's name waits, and the sticker lies on its paper under the book."""
from w_stick_it_in_common import *
if __name__ == '__main__':
    A = load('wall'); report(A, skip=('australia',)); s = page(20); space_for(s, *slot(A), 'Australia'); wall(s.c, A, ('australia',)); s.changed(); card(s)
    say(s, 'Australia is new', 80, 743, 'body', INK, strong=True); say(s, 'Drag it to its spot', 80, 763, 'caption', INK_2); primary_button(s, 'Stick it for me', 226, 721, 151, on='paper'); end7(s, '01-it-arrives.png', dot=2)

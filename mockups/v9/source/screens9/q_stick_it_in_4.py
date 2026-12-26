"""4: moving a sticker later. Peru is up, its place waits, everything else stays. Nothing to finish: it ends when the finger lifts."""
from q_stick_it_in_common import *
from q_stick_it_in_3 import landed
if __name__ == '__main__':
    A = landed(wall20()); s = page(20, bare=True); space_for(s, *slot(A, 'peru'), q='SA'); wall(s.c, A, ('peru',))
    say(s, 'Put it anywhere you like', 201, PC.LINE_Y, 'caption', TEXT_2, 'center')
    def hand(c): held(c, 'peru', 306, 326, 114, 5, fold=(.20, -.12, -30), high=.62, r=.09, stop=150)
    end8(s, '04-move-it-later.png', over=hand)

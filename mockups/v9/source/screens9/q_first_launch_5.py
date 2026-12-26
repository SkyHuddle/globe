"""First launch 5, the end: the ball has pulled back until all of it is in view, exactly where the Map keeps it; Brazil, the last to land, still glows.
5a: two seconds later the bar and the plus have come up and the Passport asks for its first sticker. 5b: the next time, the message points at the plus; the sticker still waits, so the dot stays.  [a | b]"""
from q_first_launch_common import *
from q_sticker_toast import sticker_toast                 # home's own sticker on its paper: the same message as for every new country

BRIGHT = dict(halo=.62, glow=.060, rim=.92, sky=1.25)              # for this one moment the light round the ball is stronger; then it settles to the Map's own


def main(which=''):
    s = QG.globe_screen(counts=None, markers=None, **({} if which else BRIGHT)); g = s.globe
    if not which: land(s, g, 'BRA', SA, lift=.15, glow=.85, wide_=1.7, hills=(.88, 1.16))
    pin(s, g, 41.88, -87.63); tally(s, 19, 23, 1)
    if not which: put(s, 'Look where you’ve been', 201, 744, 'headline', align='center'); done(s, '05-ready.png')
    elif which == 'a': sticker_toast(s, 'united_states', 'Your passport is ready', 'One sticker is yours to stick in', 'chevron', tail_to=2); chrome(s, 0, dot=2, dot_color=COL['NA']); done(s, '05a-passport-waits.png')
    else: toast(s, 'Add a place', 'Tap the plus and type its name', tail_to=PLUS); chrome(s, 0, dot=2, dot_color=COL['NA']); done(s, '05b-then-the-plus.png')


if __name__ == '__main__': main(*sys.argv[1:])

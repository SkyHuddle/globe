"""7: the same page a moment later: two countries without a drawing, New Zealand and Ireland, on the wall in plain stickers."""
from y_stick_it_in_common import *
from y_stick_it_in_3 import landed
if __name__ == '__main__':
    A = landed(wall22()); s = page(22, footer=True); scrolled(s, lambda: wall(s.c, A), (400, 270), top=True); end7(s, '07-plain-sticker.png')

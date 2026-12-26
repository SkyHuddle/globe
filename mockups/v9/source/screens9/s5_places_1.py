"""Places style 5 (big type) 1: the list at rest, latest trip first.  python3 s5_places_1.py"""
from s5_places_common import *


def main():
    s = ground(); P = [(TOP + n * (BH + GAP), i) for n, i in enumerate(order()) if TOP + n * (BH + GAP) < 874]
    header(s, 'Latest first')
    for y, i in P: bar(s, y, i)
    for y, i in P: bar_sticker(s, y, i)
    finish(s, '5-big-type-stack.png')


if __name__ == '__main__': main()

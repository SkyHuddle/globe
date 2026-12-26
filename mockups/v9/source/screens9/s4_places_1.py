"""Style 4, map tiles: the Country stack at rest, latest trip first.  python3 s4_places_1.py"""
from s4_places_common import *


def main():
    s = ground(); L = order(); print(L); P = [(TOP + n * (BH + GAP), i) for n, i in enumerate(L) if TOP + n * (BH + GAP) < 874]
    header(s, 'Latest first')
    for y, i in P: bar(s, y, i)
    for y, i in P: bar_sticker(s, y, i)
    finish(s, '4-map-tiles-stack.png')


if __name__ == '__main__': main()

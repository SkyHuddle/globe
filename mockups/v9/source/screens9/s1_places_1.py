"""Places tab 1: the Country stack at rest, latest trip first.  python3 s1_places_1.py"""
from s1_places_common import *


def main():
    s = ground(); L = order(); print(L); P = [(TOP + n * (BH + GAP), i) for n, i in enumerate(L) if TOP + n * (BH + GAP) < 874]
    header(s, 'Latest first')
    for y, i in P: spill(s, y, CONT[i])
    for y, i in P: bar(s, y, i)
    for y, i in P: bar_sticker(s, y, i)
    nav.report(); finish(s, 'stack.png')


if __name__ == '__main__': main()

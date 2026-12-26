"""Country stack 1: the sheet at FULL, every country one bar, latest first.  python3 b_country_stack_1.py"""
from b_country_stack_common import *


def main():
    s = ground(); sheet(s, 'full'); field_row(s, 278, 'Latest first'); g = s.snapshot().copy(); L = order(); print(L)
    with clip_sheet(s, 'full'):
        ys = [334 + 1 + n * (BAR + GAP) for n in range(len(L))]
        for y, i in zip(ys, L):
            if y < 874: bar(s, y, i)
        for y, i in zip(ys, L):
            if y < 874: bar_sticker(s, y, i)
    fade(s, g, 828, 866); save(s, OUT + '01-stack.png')


if __name__ == '__main__': main()

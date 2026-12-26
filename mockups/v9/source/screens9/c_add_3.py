"""Concept: write a list. Names light up in their continent colour as you type; results group under their stickers.  python3 c_add_3.py"""
from c_add_common import *

L = dict(size=30, width='semiexpanded', weight='bold', tracking_em=-.018)
LINES = [[('Rome', EU), (',', 0), ('Florence', EU), (',', 0)], [('Venice', EU), (',', 0), ('Lisbon 2019', EU), (',', 0)], [('Utah', NA), (',', 0), ('Kyo', AS, 'to')]]
ROWS = [('italy', 'Italy', 'Rome, Florence, Venice', EU), ('portugal', 'Portugal', 'Lisbon, 2019', EU), ('united_states', 'United States', 'Utah', NA), ('japan', 'Japan', 'Kyoto', AS)]
KEY, KEY2, KB = 0xFF6B6D73, 0xFF46484E, 0xFF2A2B2F


def keyboard(s, y=560):
    c = s.c; c.drawPath(rrect(0, y, 402, 874 - y + 30, (26, 26, 0, 0)), paint(KB)); y += 12
    def key(x, w, t=None, ic=None, col=KEY, size=23):
        c.drawPath(rrect(x, y + 1.2, w, 43, 8), paint(T.BLACK, .45)); c.drawPath(rrect(x, y, w, 43, 8), paint(col))
        if t: text(s, t, x + w / 2, y + (29.5 if size > 18 else 27.5), size=size, align='center')
        if ic: icon(s, ic, x + w / 2, y + 21.5, 22, T.WHITE, weight='regular')
    kw, gp = 33.6, 6
    for t, x0 in (('qwertyuiop', 4), ('asdfghjkl', 23.8)):
        for i, ch in enumerate(t): key(x0 + i * (kw + gp), kw, ch)
        y += 54
    key(4, 44, ic='arrow-fat-up', col=KEY2)
    for i, ch in enumerate('zxcvbnm'): key(63.4 + i * (kw + gp), kw, ch)
    key(354, 44, ic='backspace', col=KEY2); y += 54
    key(4, 92, '123', col=KEY2, size=17); key(102, 198, 'space', size=17); key(306, 92, 'done', col=KEY2, size=17)
    icon(s, 'smiley', 38, 833, 27, 0xFFD5D7DB, weight='regular'); icon(s, 'microphone', 364, 833, 26, 0xFFD5D7DB, weight='regular')


def main():
    s = Screen(bg=GROUND); c = s.c
    dark_glass(s, 16, 62, 44, 44); icon(s, 'x', 38, 84, 20, T.WHITE)
    text(s, 'Write where you’ve been', 183, 90, size=17, weight='semibold', align='center')
    dark_glass(s, 306, 62, 80, 44); text(s, 'Add 5', 346, 90, size=17, weight='semibold', align='center')
    # what you type: every place it knows gets its continent's colour, in the line itself
    y = 122; h = 42
    for line in LINES:
        x = 16
        for part in line:
            t, col = part[:2]
            if not col: text(s, t, x + 1, y + 32, color=QUIET, **L); x += 15; continue
            ghost = part[2] if len(part) > 2 else ''; w = measure(t, **L); wg = measure(t + ghost, **L); bw = wg + 20
            if ghost: c.drawPath(rrect(x + 1, y + 1, bw - 2, h - 2, 10), paint(col, stroke=2))
            else: c.drawPath(rrect(x, y, bw, h, 11), paint(col))
            text(s, t, x + 10, y + 31.5, color=T.WHITE if ghost else INK, optical=False, **L)
            if ghost: text(s, ghost, x + 10 + w, y + 31.5, color=T.rgba(T.WHITE, .62), optical=False, **L); c.drawPath(capsule(x + 10 + w - 1.2, y + 6, 2.4, 30), paint(T.WHITE))
            x += bw + 1
        y += h + 7
    y += 5
    for key, name, places, col in ROWS:
        rh = 66; cy = y + rh / 2; c.drawRect(skia.Rect.MakeXYWH(88, y, 298, 1 / 3), paint(T.WHITE, .22))
        sticker(s, key, 46, cy, 50)
        w = text(s, name, 88, cy - 2, size=20, **BIG)
        if key in ('portugal', 'japan'): text(s, 'New country', 88 + w + 9, cy - 2.6, size=14, weight='semibold', color=col if col != AS else 0xFFB9AEFF)
        text(s, places, 88, cy + 19, size=15, color=QUIET)
        c.drawCircle(372, cy, 14 if key != 'japan' else 13, paint(col, stroke=None if key != 'japan' else 2)); check(s, 372, cy, 6, INK if key != 'japan' else col, 2.8); y += rh
    print('rows end', y); s.changed(); keyboard(s); s.changed()
    status_bar(s); home_indicator(s); print(s.save(OUT + '03-write-a-list.png'))


if __name__ == '__main__': main()

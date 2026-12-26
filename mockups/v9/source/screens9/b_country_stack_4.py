"""Country stack 4: searching for 'ba', keyboard up.  python3 b_country_stack_4.py"""
from b_country_stack_common import *
from b_country_stack_3 import SN
NB = '\u00a0'
Q, KEY1, KEY2, KB = 'ba', 0xFF6B6D73, 0xFF46484E, 0xFF2A2B2F


def keyboard(s, y=576):
    """c_add_3's keyboard, with the search key."""
    c = s.c; c.drawPath(rrect(0, y, 402, 874 - y + 30, (26, 26, 0, 0)), paint(KB)); y += 11
    def key(x, w, t=None, ic=None, col=KEY1, size=23, ink=WHITE):
        c.drawPath(rrect(x, y + 1.2, w, 43, 8), paint(T.BLACK, .45)); c.drawPath(rrect(x, y, w, 43, 8), paint(col))
        if t: text(s, t, x + w / 2, y + (29.5 if size > 18 else 27.5), size=size, align='center', color=ink)
        if ic: icon(s, ic, x + w / 2, y + 21.5, 22, T.WHITE, weight='regular')
    kw, gp = 33.6, 6
    for t, x0 in (('qwertyuiop', 4), ('asdfghjkl', 23.8)):
        for i, ch in enumerate(t): key(x0 + i * (kw + gp), kw, ch)
        y += 53
    key(4, 44, ic='arrow-fat-up', col=KEY2)
    for i, ch in enumerate('zxcvbnm'): key(63.4 + i * (kw + gp), kw, ch)
    key(354, 44, ic='backspace', col=KEY2); y += 53
    key(4, 92, '123', col=KEY2, size=17); key(102, 198, 'space', size=17); key(306, 92, 'search', col=0xFFF4F4F6, size=17, ink=INK)
    icon(s, 'smiley', 38, 830, 27, 0xFFD5D7DB, weight='regular'); icon(s, 'microphone', 364, 830, 26, 0xFFD5D7DB, weight='regular'); s.changed()


def hit(t): return next((i for i, ch in enumerate(plain(t)) if plain(t).startswith(Q, i) and (i == 0 or not plain(t)[i - 1].isalpha())), None)   # word starts only


def marked(s, t, x, y, size=21):
    """The name with the typed letters underlined."""
    f = font(size, 112.5, 700); i = hit(t); b0 = ink_bounds(t, f).left()
    big(s, t, x, y, size); a, b = f.measureText(t[:i]), f.measureText(t[:i + len(Q)])
    s.c.drawRect(skia.Rect.MakeLTRB(x + a - (b0 if i == 0 else 0), y + 4, x + b - b0 - .8, y + 6.4), paint(INK))


def main():
    s = ground(); sheet(s, 'full', title='', subtitle=None, passport=False, plus=False); c = s.c; y = 206
    c.drawPath(rrect(X, y, 318, 44, 22), paint(T.WHITE, .13)); c.drawPath(rrect(X + .75, y + .75, 316.5, 42.5, 21.25), paint(T.WHITE, .55, stroke=1.5)); s.changed()
    icon(s, 'magnifying-glass', 38, y + 22, 19, WHITE, weight='bold'); w = mid(s, Q, 56, y + 28.4, 18, WHITE, 'semibold')
    c.drawRect(skia.Rect.MakeXYWH(56 + w + 2, y + 11, 2, 22), paint(COL['EU'])); c.drawCircle(312, y + 22, 9.5, paint(T.WHITE, .62)); icon(s, 'x', 312, y + 22, 9.5, 0xFF14161B)
    c.drawCircle(364, y + 22, 22, paint(T.WHITE, .17)); s.changed(); icon(s, 'x', 364, y + 22, 18, WHITE)
    N = [(i, n, ncity(len(BY[i]))) for i, n in NAME.items() if hit(n) is not None]
    M = sorted((q for q in cities() if hit(q['name']) is not None), key=lambda q: (hit(q['name']) > 0, -max(q['years']), q['name']))        # names that begin with it, then later words
    print([n for _, n, _ in N], [(q['name'], q['country'], q['years']) for q in M])
    y0, h, gp = 260, 46, 4; g = s.snapshot().copy(); R_ = [(i, n, 'Country', sub.replace(' ', NB)) for i, n, sub in N] + [(q['country'], q['name'], SN[q['state']] if q['state'] else NAME[q['country']], str(max(q['years']))) for q in M]
    ys = [y0 + j * (h + gp) for j in range(len(R_))]
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 250, 402, 522))
    for yy, (i, n, a, b) in zip(ys, R_):
        c.drawPath(rrect(X, yy, W, h, 18), paint(COL[CONT[i]])); marked(s, n, 84, yy + 29.6)
        mid(s, f'{a}, {b}' if a != 'Country' else f'Country, {b}', X + W - 18, yy + 29.6, 15.5, weight='semibold', align='right')
    for yy, (i, *_) in zip(ys, R_): sticker(s, i, 50, yy + h / 2, 47, TILT.get(i, -4), maxw=54)
    c.restore(); fade(s, g, 508, 522.4); yy = 524         # Add stays put above the keyboard; the list scrolls under it
    c.drawPath(rrect(X, yy, W, h, 18), paint(T.WHITE, .13)); c.drawCircle(50, yy + h / 2, 16, paint(WHITE)); s.changed(); icon(s, 'plus', 50, yy + h / 2, 17, INK)
    w = mid(s, 'Add “Ba…', 84, yy + 30, 17, WHITE, 'semibold'); mid(s, '” as a new place', 84 + w + .6, yy + 30, 17, WHITE, 'semibold', optical=False)   # in two, or the quote slides over the dots; icon(s, 'caret-right', X + W - 22, yy + h / 2, 13, WHITE); print('ends', yy + h)
    keyboard(s); save(s, OUT + '04-search.png')


if __name__ == '__main__': main()

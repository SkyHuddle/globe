"""The message for a NEW COUNTRY: its real sticker on the Passport's cream backing paper, in the toast's own place. Used by map-tab/05, pull-a-pin/03 and 04, first-launch/05a.

    from q_sticker_toast import sticker_toast           # import q_globe FIRST in your script, as always; this module changes no name of yours
    x, y, w, h = sticker_toast(s, 'australia', 'Sydney added', 'Australia sticker is waiting', ('Add date', 'Undo'))
    chrome(s, 0, dot=2, dot_color=PINK)                  # the message does not draw the bar: do it after, with the dot on the Passport tab

ONLY for a country that is new. A new city in a country you already have keeps the plain dark toast() of u_kit.

WHAT YOU SEE   one strip of backing paper, x 16..386, bottom y 779, 100 high (the box of a toast with two lines and two actions); small globes printed on it, which step back
               behind the words; the top right corner turned up; at the left the sticker with one corner already lifting; the words in ink; the actions at the right."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import skia
__all__ = ['sticker_toast']


def sticker_toast(s, country, title, sub=None, actions=('Add date', 'Undo'), tail_to=None, h=100, w_sticker=80, tilt=-5, centre=None, tx=None):
    """Draw the message on the Screen s, over whatever is there, and return its box (x, y, w, h).

    country    the sticker's key: 'australia', 'brazil', 'united_states' ... (any of the twenty in stickers9)
    title      the bold line: 'Sydney added'
    sub        the quiet line, a string (it is broken in two when it does not fit beside the actions) or a tuple of lines
    actions    ('Add date', 'Undo'): two buttons stacked at the right, the first in solid ink, the second quiet
               'chevron': one arrow at the right, the whole message is the button      'Any words': one button      None: words only
    tail_to    None, or a tab's number (2 = Passport), as in toast(): the paper points down at that tab
    h          the paper's height; it grows upwards from y 779. Leave it, unless there are three lines under the title
    w_sticker, tilt, centre=(x, y), tx      the sticker's width, its lean, its middle, and where the words start. The defaults fit every sticker."""
    import u_kit as U, q_kit_book as BK, q_stick_it_in_common as ST
    from kit.canvas import paint, rrect
    INK, INK2, RED_ = U.INK, U.INK_2, U.WHITE; c = s.c; s.changed(); x, w = U.MARGIN, U.CONTENT_W; y = U.FLOAT_BOTTOM - h; r = x + w; cut, rad = 11, 20
    tx = x + 98 if tx is None else tx; cx, cy = centre or (x + 49, y + h / 2)
    m = skia.Matrix(); m.setRotate(tilt); p = skia.Path(ST.outline(country, w_sticker)); p.transform(m); b = p.computeTightBounds(); k = min(1., (h - 8) / b.height()); w_sticker *= k      # the sticker stays on its paper, seen middle on middle
    if not centre: cx, cy = cx - b.centerX() * k, cy - b.centerY() * k
    # how much room the words have
    two = actions if isinstance(actions, (tuple, list)) else None; one = actions if isinstance(actions, str) and actions != 'chevron' else None
    if two: pw = max(U.wide(a, 'caption', True) for a in two) + 28; edge = r - 10 - pw - 8
    elif one: pw = max(68, U.wide(one, 'caption', True) + 32); edge = r - 14 - pw - 8
    else: edge = r - 42 if actions == 'chevron' else r - 20
    room = edge - tx; sub = () if not sub else (sub,) if isinstance(sub, str) else tuple(sub)
    if len(sub) == 1 and U.wide(sub[0], 'caption') > room and ' ' in sub[0]:      # two lines, as even as the words allow
        W = sub[0].split(' '); sub = min(((' '.join(W[:i]), ' '.join(W[i:])) for i in range(1, len(W))), key=lambda q: max(U.wide(v, 'caption') for v in q))
    lines = [(title, 'body', INK, True)] + [(q, 'caption', INK2, False) for q in sub]; end = max(tx + U.wide(q, st, b) for q, st, _, b in lines)
    for q, st, _, b in lines:
        if U.wide(q, st, b) > room: print(f'   STICKER TOAST TOO LONG by {U.wide(q, st, b) - room:.0f} pt, shorten the words: "{q}"')
    # the paper. It floats over a map, so it throws the toast's wide shadow as well as the strip's own
    flat, _ = BK.strip_shape(x, y, w, h, rad, cut); c.save(); c.clipPath(flat, skia.ClipOp.kDifference, True)
    for dy, b, a in ((2, 3, .30), (9, 16, .34)): p = skia.Path(flat); p.offset(0, dy); c.drawPath(p, paint(BK.NAVY_SHADE, a, blur=b))
    c.restore()
    BK.paper_strip(s, x, y, w, h, (tx, end), cut=cut, r=rad, al=.22)
    c.save(); c.clipPath(flat, True); c.drawPath(rrect(tx - 7, y + 9, end - tx + 14, h - 18, 14), paint(BK.PAPER, .72, blur=6)); c.restore(); s.changed()      # clean paper under the words
    if tail_to is not None:
        a = min(U.tab_x(tail_to), r - 40); t = skia.Path(); t.moveTo(a - 13, y + h - 1); t.cubicTo(a - 7, y + h - 1, a - 3.4, y + h + 7.4, a, y + h + 7.4); t.cubicTo(a + 3.4, y + h + 7.4, a + 7, y + h - 1, a + 13, y + h - 1); t.close(); c.drawPath(t, paint(BK.PAPER)); s.changed()
    if two:
        for i, (a, yy) in enumerate(zip(two, (y + 10, y + h - 46))):
            c.drawPath(U.capsule(r - 10 - pw, yy, pw, 36), paint(BK.PAPER)); c.drawPath(U.capsule(r - 10 - pw, yy, pw, 36), paint(INK) if i == 0 else paint(INK, .11)); s.changed()
            U.put(s, a, r - 10 - pw / 2, yy + 23.4, 'caption', U.WHITE if i == 0 else INK, 'center', strong=True)
    elif one: m = y + h / 2; c.drawPath(U.capsule(r - 14 - pw, m - 22, pw, 44), paint(INK)); s.changed(); U.put(s, one, r - 14 - pw / 2, m + 5.4, 'caption', U.WHITE, 'center', strong=True)
    elif actions == 'chevron': U.icon(s, 'caret-right', r - 16 - U.icon_ink('caret-right', 16)[1], y + h / 2, 16, INK, weight='bold'); s.changed()
    b = y + h / 2 - (len(lines) - 1) * 10 + 5.6
    for i, (q, st, col, bold) in enumerate(lines): U.put(s, q, tx, b + (0 if i == 0 else 21.5 + (i - 1) * 19), st, col, strong=bold)
    ST.held(s.c, country, cx, cy, w_sticker, tilt, fold=ST.CARD_FOLD, high=0, r=.085, stop=146); s.changed(); return x, y, w, h


if __name__ == '__main__':                                    # a look at every sticker on its paper, and at the other forms:  python3 q_sticker_toast.py  ->  out/v9/tests/sticker-toast-*.png
    import q_globe, os
    from u_kit import *
    from q_stickers_cache import KEYS
    D = '/home/user/v2/out/v9/tests/'; N = lambda k: k.replace('_', ' ').title()
    def sea(): s = Screen(bg=0xFF17417B); return s
    KEYS = list(KEYS)
    s = sea()
    for i, k in enumerate(KEYS[:7]): s.c.save(); s.c.translate(0, -112 * (6 - i)); sticker_toast(s, k, 'Sydney added', f'{N(k)} sticker is waiting'); s.c.restore()
    s.save(D + 'sticker-toast-a.png'); s = sea()
    for i, k in enumerate(KEYS[7:14]): s.c.save(); s.c.translate(0, -112 * (6 - i)); sticker_toast(s, k, 'Sydney added', f'{N(k)} sticker is waiting'); s.c.restore()
    s.save(D + 'sticker-toast-b.png'); s = sea()
    for i, k in enumerate(KEYS[14:20]): s.c.save(); s.c.translate(0, -112 * (6 - i)); sticker_toast(s, k, 'Sydney added', f'{N(k)} sticker is waiting'); s.c.restore()
    sticker_toast(s, 'united_states', 'Your passport is ready', 'One sticker is yours to stick in', 'chevron', tail_to=2); chrome(s, 0, dot=2, dot_color=PINK); s.save(D + 'sticker-toast-c.png')

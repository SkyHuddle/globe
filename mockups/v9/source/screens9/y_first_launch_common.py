"""First launch, final pass: w_first_launch_common with the second review's fixes. Shared date sheet and search field come from x_shared."""
import w_first_launch_common as W
from w_first_launch_common import *
from x_shared import *
from PIL import Image
cover = W.cover                                          # the kit's photo module has another cover()
LEAST = 30                                               # least space beside a name on the wall: room for a 12 pt tick with air on both sides


def rows(names): return W_rows(names, least=LEAST)
W_rows = W.rows


def tick(s, x, y, col=INK, k=4.6): check(s, x, y, k, col, 2.4)


def name_tile(s, x, y, w, t, col, on, home=False):
    """One name. The word never moves: ticking changes the colour and puts a tick in its own space at the right, on the word's line."""
    s.c.drawPath(rrect(x, y, w, H, RADIUS.tile), paint(col if on else TILE)); s.changed(); put(s, t, x + w / 2, y + 28.2, 'body', INK if on else WHITE, 'center', strong=True)
    if home: icon(s, 'house', x + w - 17, y + 21.6, 15, INK, weight='fill')
    elif on: tick(s, x + w - 17, y + 22)
    s.changed()


def wall(s, y, names, ticked, end=880):
    for row in rows(names):
        if y > end: break
        L = [wide(t, 'body', True) for t, _ in row]; pad = (CONTENT_W - SIDE * (len(row) - 1) - sum(L)) / len(row); x = MARGIN
        for (t, col), w in zip(row, L):
            if y > -H: name_tile(s, x, y, w + pad, t, col, t in ticked, home=t == 'United States' and t in ticked)
            x += w + pad + SIDE
        y += ROW
    return y


LINE = 50                                                # a full-width name in a list: 44 high, 6 apart


def pick_row(s, y, t, col, on, note=None, match=None, home=False):
    """The same act as on the wall, one name to a line: the same tile, the same colour when ticked, the same tick. match = (start, length): the letters you typed."""
    s.c.drawPath(rrect(MARGIN, y, CONTENT_W, H, RADIUS.tile), paint(col if on else TILE)); s.changed(); ink = INK if on else WHITE; b = y + 28.2; x = INSET
    if match is None: put(s, t, x, b, 'body', ink, strong=True)
    else:
        i, n = match
        for q, st in ((t[:i], False), (t[i:i + n], True), (t[i + n:], False)):
            if q: x += put(s, q, x, b, 'body', ink, strong=st)
    if home: icon(s, 'house', RIGHT - 22, y + 21.6, 16, INK, weight='fill')
    elif on: tick(s, RIGHT - 22, y + 22, k=5)
    if note: put(s, note, RIGHT - 16 - (26 if on else 0), y + 27.4, 'caption', INK_2 if on else TEXT_2, 'right')
    s.changed()


def small_ball(s, px, k, cx, cy, c0, r):
    """A finished globe picture shown smaller: the ball only, moved to (cx, cy). c0, r: its centre and radius in points as drawn."""
    m = 10; x0, y0, x1, y1 = (int(v * 3) for v in (c0[0] - r - m, c0[1] - r - m, c0[0] + r + m, c0[1] + r + m)); x0, y0 = max(0, x0), max(0, y0)
    a = Image.fromarray(np.asarray(px)[y0:y1, x0:x1, :3]); a = np.asarray(a.resize((round(a.width * k), round(a.height * k)), Image.LANCZOS))
    s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(0xFF000000)); s.changed(); s.blit(a, cx - (c0[0] - x0 / 3) * k, cy - (c0[1] - y0 / 3) * k); s.changed(); space(s)


def list_foot(s, quiet, label='Done'):
    """Two ways on, one row: the quiet one at the left, the white one at the right. Nothing floats over the tiles."""
    w = wide(quiet, 'body', True) + 40; quiet_button(s, quiet, MARGIN, FOOT, w); primary_button(s, label, MARGIN + w + 8, FOOT, CONTENT_W - w - 8)


def keyboard(s, ret='search'):
    """The app's one keyboard: the very function the Add sheet (map-tab/03) draws with. Only the word on its action key may differ."""
    import b_country_stack_4 as K
    real = K.text; K.text = lambda s_, t, *a, **k: real(s_, ret if t == 'search' else t, *a, **k)
    try: K.keyboard(s)
    finally: K.text = real


def done_button(s, y):
    """Done beside a search: white, as in the Add sheet once something is kept (map-tab/03b). Returns its left edge."""
    w = wide('Done', 'body', True) + 36; s.c.drawPath(capsule(RIGHT - w, y, w, 44), paint(WHITE)); s.changed(); put(s, 'Done', RIGHT - w / 2, y + 28.1, 'body', INK, 'center', strong=True); return RIGHT - w


def foot(s, label, icon_name=None, melt=(780, 796)): W.foot(s, label, icon_name, melt)      # the last row stays readable; only its lower edge melts

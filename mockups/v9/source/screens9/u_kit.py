"""THE shared drawing kit, one agreed way for each shared thing. Import it, do not edit it.

    import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
    from u_kit import *          # LAST of your imports: it replaces older versions of tab_bar, chrome, globe_screen, home, BAR...
                                 # Everything else in t_common still comes with it (at, drop, wheel_button, save, text, icon, T, nav...).

THE RULES, one line each
  1  MARGIN     Everything has one outer margin, 16: x 16 to 386. Cards, lists, toasts, tiles, corner buttons, the tab bar and the plus.
  2  INSIDE     Words inside a card or sheet start 16 further in, x 32, and end at 370. Only the booklet and full-width sheets may break 1.
  3  CHROME     The bar and plus MOVED from 21 to that margin. Bar x 16..292, y 791..853. Plus x 324..386, centre (355, 822).
  4  GLASS      One dark glass that takes the colour of its page: near neutral on near-black, navy on the Passport and over the sea, a warm dark grey
                over yellow or cream. Use glass() for any other floating piece, never nav.dark_glass. The recipe is in q_kit_glass.py.
  5  UNDER BAR  Lists fade out ABOVE the bar: call fade_bottom(s) before chrome. The globe runs on under the bar and does not fade.
  6  GROUND     #0B0C0E on Map and Places; the Passport's own ground is navy with a glow (navy_ground() in q_kit_book.py). So the Dynamic Island shows on every screen. Never pure black. Fades go to GROUND.
  7  TYPE       Seven sizes: display 44, title 34, headline 26, row 20, body 17, caption 15, label 12. Nothing between, nothing smaller.
  8  CUT        Wide bold is for names, numbers and buttons. Normal-width medium is for sentences and facts. strong=True gives wide bold
                at body and caption size.
  9  SCREEN TITLES  title 34, baseline 97, x 16. Quiet line under it: caption, TEXT_2, baseline 120. A sheet or card title is headline 26.
                The Map has no title.
  10 COUNTS     Big counts are always `display`, 44: counts_row() on the Map and in the wheel, figure_line() on a passport page.
  11 YEARS      Equal-width figures only in the normal-width face, where years and dates stand in a column of a list (put does this by itself).
                Big or bold years, and every wide number, use the ordinary figures: the wide equal-width 0 has a slash.
  12 TOAST      One message, toast(): x 16..386, bottom y 779, 56 high with one line, 72 with two, 100 with two lines and two actions.
                Never move it, never restyle it.
                It holds one title, at most one quiet line, and at the right a word (Undo), 'chevron', or the pair ('Add date', 'Undo').
                After a place is added it is always that pair. On two lines the pair stands stacked, 36 high each with 44 touch areas.
  13 TAIL       A toast has a tail only when it must teach where a tab is (first launch). The body stays put; only the tail is added.
  14 DOT        The dot on a tab is on exactly while a sticker is unstuck. It, the changed count and the new land share one colour: that
                country's continent. Several continents waiting: white. No dot inside the toast if the tab already shows one.
  15 BUTTONS    One primary_button per screen: solid white on dark, solid ink on a colour or on paper. Everything else is quiet_button
                (dark glass; on a navy card it becomes a lighter navy by itself; on a colour or paper pass on='colour').
                50 high, full capsule. A glass shape is always tappable: a hint such as "Let go to add" is plain text, no container.
  15b PAIRS     Two controls side by side stand 8 apart, whatever they are. A word and its icon are centred as one, 8 between their ink.
  16 HEIGHTS    62 bar and plus, 50 buttons, 44 every other control, 32 labels that cannot be tapped (HEIGHT). No 38, 39, 43, 47.
  17 ROUND      round_button: 44 glass, on every ground, cards too. No solid ink disc any more.
  17b MENU      menu(): icon left, medium words, 48 a row, red last behind the wide gap. 17c CONTINENTS  continent_bar(): the white-rimmed pill, at any size.
  18 CLOSING    x when you were only looking; the word Cancel when something unsaved is dropped; Done only where Done does something.
                It sits 16 from the screen edge, or 12 from a card's top and right edges.
  19 RADIUS     card and toast 28, sheet 36 on top and 54 below, tile 12, bar, plus and every button full capsule. Nothing else.
  20 LINES      Dividers: hairline(). White 16% on dark, ink 16% on a colour. They start where the row's words start.
  21 WORDS      "10 cities · Mar 2026": a middle dot with one space each side. Three-letter months. No full stop on a one-line label,
                toast or subtitle. Sticker news is always "Australia sticker is waiting".
  22 GLOBE      Every visited country is exactly its continent's colour (COL), whatever shade table a Globe was given. Importing this kit does it.
                Where two visited countries of one continent touch, their white border is drawn thicker than a state line.

FUNCTIONS (points; y of text is the baseline)
  put(s, words, x, y, style='body', color=WHITE, align='left', strong=False, max_w=None) -> width     (also as say(); see below)
  wide(words, style, strong=False) -> width in points
  ground(s)                 fill the screen with GROUND, before anything else
  space(s)                  turn the pure black round a globe picture you blitted yourself into GROUND (globe_screen and home do it already).
                            Call it right after the blit.
  globe_screen(...), home(...)   as before, with rules 6 and 10 applied; colors=(PINK, WHITE, WHITE) colours a changed count
  counts_row(s, values, words=..., colors=None, y=98)      words 20 below; a None value leaves that column out
  figure_line(s, n, word, x, y, color=INK) -> right end    "20 countries" on one baseline
  chrome(s, selected=0, dot=None, add=True, dot_color=PINK), tab_bar(...), add_button(s)      draw LAST
  tab_x(i) -> centre x of tab i
  toast(s, title, sub=None, action=None, dot=None, tail_to=None) -> (x, y, w, h)
            dot: a colour. tail_to: a tab number, or PLUS: the tail then points at the middle of the plus. action: 'Undo', 'chevron', or a pair ('Add date', 'Undo'), stacked when there is a quiet line.
  primary_button(s, label, x, y, w, on='dark', icon_name=None)      on: 'dark' | 'colour' | 'paper'
  quiet_button(s, label, x, y, w, icon_name=None, on='dark')      dark glass; on a colour or paper it is a light ink tint with ink words
  round_button(s, icon_name, cx, cy, on='dark')
  menu(s, x, y, w, items)      continent_bar(s, x, y, w, h, share=SHARE19, shade=, wait=)
  glass(s, x, y, w, h, r=None, sdf=None, tone=None, up=0)      hairline(s, x0, x1, y, on='dark')      fade_bottom(s, y0=735, y1=787)

IF YOU DRAW THE PASSPORT: the booklet module has its own put(), GROUND and finish(). Import it first and u_kit after it, use say() where you
want this scale, keep the module's own put for the page's art, and end with chrome(s, 2) and save(), not finish().
IF YOU DRAG THE PLUS: it now rests at ADD_C = (355, 822), not (350, 822).
"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import os, re
from types import SimpleNamespace as _NS
from t_common import *
import t_common as _TC
from kit.text import measure
from kit.canvas import Screen, capsule, rrect, paint, linear
import q_kit_glass as _GL

# ---- numbers ------------------------------------------------------------------
MARGIN, RIGHT, INSET = 16, 402 - 16, 32
CONTENT_W = RIGHT - MARGIN                                   # 370
BAR = (16, 791, 276, 62); ADD = (324, 791, 62); ADD_C = (355, 822)
FLOAT_BOTTOM = 779
PLUS = (ADD_C[0] - BAR[0] - 4) / ((BAR[2] - 8) / 3) - .5            # tail_to=PLUS: a message whose tail points at the plus
RADIUS = _NS(card=28, toast=28, sheet=36, sheet_bottom=54, tile=12, bar=31, pill=25)      # bar = 62 / 2, pill = 50 / 2: full capsules
HEIGHT = _NS(bar=62, button=50, control=44, tag=32)
GROUND, WHITE, INK, PINK = 0xFF0B0C0E, 0xFFFFFFFF, 0xFF14110A, 0xFFFF7AB8
TEXT_2 = T.rgba(WHITE, .76)                                  # quiet text on dark; INK_2 is the same on a colour or paper
INK_2 = T.rgba(INK, .78)
HAIRLINE, HAIRLINE_INK, HAIR_W = T.rgba(WHITE, .16), T.rgba(INK, .16), 2 / 3
RED = 0xFFFF5F6B                                             # the one destructive tone, words and marks only
COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF, OC=PINK)

_W, _N = 'semiexpanded', 'normal'
TYPE = dict(                                                 # size, width, weight, tracking in em
    display=dict(size=44, width=_W, weight='bold', tracking_em=-.025),        # big counts only
    title=dict(size=34, width=_W, weight='bold', tracking_em=-.018),          # a screen's title
    headline=dict(size=26, width=_W, weight='bold', tracking_em=-.012),       # a card's or sheet's title
    row=dict(size=20, width=_W, weight='bold', tracking_em=-.008),            # a name in a list, a section heading
    body=dict(size=17, width=_N, weight='medium', tracking_em=0.0),           # sentences, fields, city names
    caption=dict(size=15, width=_N, weight='medium', tracking_em=0.0),        # facts and quiet lines
    label=dict(size=12, width=_N, weight='semibold', tracking_em=.006))       # tab labels, tags, axis marks
_STRONG = dict(width=_W, weight='bold', tracking_em=-.006)                    # strong=True at body and caption: names, buttons, toast titles
_FIG = re.compile(r'^([A-Z][a-z]{2} )?\d[\d,]*$')                             # 2026, Mar 2026, 164


# ---- text ---------------------------------------------------------------------
def _st(style, strong=False, words=''):
    st = dict(TYPE[style])
    if strong and style in ('body', 'caption', 'label'): st.update(_STRONG)
    return dict(st, tnum=st['width'] == _N and bool(_FIG.match(str(words))))


def wide(words, style='body', strong=False): return measure(str(words), **_st(style, strong, words))


def put(s, words, x, y, style='body', color=WHITE, align='left', strong=False, max_w=None):
    w = text(s, words, x, y, color=color, align=align, max_w=max_w, **_st(style, strong, words)); s.changed(); return w


say = put                                                    # the same function, for files whose art module has its own put()


def counts_row(s, values=(19, 23, 164), words=('countries', 'states', 'cities'), colors=None, y=98, step=116):
    for i, (n, word) in enumerate(zip(values, words)):
        if n is None: continue
        x = 201 + (i - 1) * step; col = (colors or (WHITE,) * 3)[i]
        put(s, n, x, y, 'display', col, 'center'); put(s, word, x, y + 20, 'caption', T.rgba(WHITE, .86) if col & 0xFFFFFF == 0xFFFFFF else col, 'center')


def figure_line(s, n, word, x, y, color=INK):
    w = put(s, n, x, y, 'display', color); return x + w + 9 + put(s, word, x + w + 9, y, 'headline', color)


# ---- one colour per continent -------------------------------------------------
def _one_colour():
    """Rule 22, for every script that imports this kit and without touching globe4b. A Globe takes its fills from `shade`; whatever table its class
    has, each globe now gets the continent colours. The border two visited neighbours of one continent share is drawn again, 4.6 px and pure white.
    The flows keep finished globe pictures on disk under names that do not say which colours they hold, so while this kit is loaded every globe
    picture (.npy) in OLD is looked for, and saved, in NEW instead. The old pictures stay where they are. Change NEW if the globe's look changes."""
    import functools, os.path as P
    from scenes import globe4b as G
    from scenes.globe2 import vec, smooth
    if getattr(G.Globe, 'one_colour', False): return
    ONE = {k: G.CONTINENT[c] for k, c in G.CONT.items()}; start, been = G.Globe.__init__, G.Globe._been
    def init(self, *a, **k): start(self, *a, **k); self.shade = ONE

    def shared(self, visited):
        g = self._ground(); sh = g['land'].shape; most, S = {}, np.zeros(sh, np.float32); land = g['land'].astype(np.float32)
        near = np.clip(ndi.gaussian_filter(land, 2.6 * self.px) * 3.2, 0, 1) * smooth(.20, .40, ndi.gaussian_filter(land, 6 * self.px))
        for i in visited:                                    # a pixel on the outlines of two countries is on their common border
            def size(p): q = vec(p[0][:, 1], p[0][:, 0]); return self.R * max(np.ptp(q @ self.r), np.ptp(q @ self.u))
            big = [p for p in G._rings(i) if size(p) >= 18 * self.px]
            if not big: continue
            path = self._path(big)
            if path.isEmpty(): continue
            e = self._cover(path, BORDER * self.px); c = G.CONT[i]; m = most.setdefault(c, np.zeros(sh, np.float32)); np.maximum(S, np.minimum(m, e), out=S); np.maximum(m, e, out=m)
        return S * near

    @functools.lru_cache(4)
    def both(self, visited, states, width, light):
        C, A, EC, E = been(self, visited, states, width, light); S = shared(self, visited)
        return C, A, EC + (1 - EC) * S[..., None], np.maximum(E, S)

    G.Globe.__init__, G.Globe._been, G.Globe.one_colour = init, both, True
    OUT_ = '/home/user/v2/out/'; NEW = OUT_ + 'globes_one_colour/'; os.makedirs(NEW, exist_ok=True)
    OLD = {OUT_ + d for d in ('v5/globe_cache', 'v5/year-wheel', 'v5/pull-a-pin', 'v5/first-launch', 'v5/country-stack', 'v6/map-tab', 'v7/first-launch', 'v7/map-tab', 'v7/pull-a-pin', 'v7/year-wheel', 'v7/tiles-elsewhere')}
    def there(f):
        if not (isinstance(f, str) and f.endswith('.npy')): return f
        d, n = P.split(P.normpath(f)); return NEW + d[len(OUT_):].replace('/', '-') + '-' + n if d in OLD else f
    ex, ld, sv, mv = P.exists, np.load, np.save, os.replace
    P.exists = lambda f: ex(there(f)); np.load = lambda f, *a, **k: ld(there(f), *a, **k)
    np.save = lambda f, *a, **k: sv(there(f), *a, **k); os.replace = lambda a, b, **k: mv(there(a), there(b), **k)


BORDER = 4.6                                                 # px at 1206 wide; a state line is 3.0, an outline 2.6
_one_colour()


# ---- ground -------------------------------------------------------------------
def ground(s): s.c.clear(GROUND); s.changed()


def space(s):
    """Lift pure black to GROUND and leave light colours as they are (a screen blend, so the glow round the globe stays smooth)."""
    s.c.drawRect(skia.Rect.MakeWH(s.w, s.h), paint(GROUND, blend=skia.BlendMode.kScreen)); s.changed()


def fade_bottom(s, y0=735, y1=787):
    clear = T.rgba(GROUND, 0); mid = [T.rgba(GROUND, a) for a in (.16, .5, .84)]
    s.c.drawRect(skia.Rect.MakeLTRB(0, y0, s.w, y1 + .5), paint(shader=linear(0, y0, 0, y1, [clear, *mid, GROUND], [0, .25, .5, .75, 1])))
    s.c.drawRect(skia.Rect.MakeLTRB(0, y1, s.w, s.h), paint(GROUND)); s.changed()


def globe_screen(camera=None, dim=0.0, counts=(19, 23, 164), highlight=None, *, markers='pins', colors=None):
    s = _TC.globe_screen(camera, dim, None, highlight, markers=markers); space(s)
    if counts: counts_row(s, counts, colors=colors)
    return s


def home(camera=None, **kw): s = globe_screen(camera, **kw); wheel_button(s); return s


# ---- glass --------------------------------------------------------------------
def glass(s, x, y, w, h, r=None, sdf=None, *, tone=None, up=0.):
    """The kit's dark glass. It takes the colour of the page it lies on (q_kit_glass.py holds the recipe and its numbers).
    tone: the page's colour if you know better than the canvas does. up: a step lighter, for a control that lies on a navy card."""
    _finish(s); _GL.pane(s, x, y, w, h, rt=r, tone=tone, up=up, sdf=sdf)


def _finish(s):
    """A page that wants one last stroke after its words (the open book's lit corner) leaves it in s.last. The first piece of kit chrome drawn below the page runs it, once."""
    f = getattr(s, 'last', None)
    if f is not None: s.last = None; f(s)


def tab_x(i): return BAR[0] + 4 + (BAR[2] - 8) / 3 * (i + .5)


def _chrome_tone(s): return _GL.page_tone(s, 40, 806, 322, 32)      # one look at the foot of the page, so that the bar and the plus are one glass


def tab_bar(s, selected=0, dot=None, dot_color=PINK, *, tone=None):
    _finish(s); x, y, w, h = BAR; glass(s, x, y, w, h, tone=_chrome_tone(s) if tone is None else tone); step = (w - 8) / 3
    s.c.drawPath(capsule(x + 4 + step * selected, y + 4, step, h - 8), paint(WHITE, .17)); s.changed()
    for i, (name, ic, size) in enumerate(nav3.TABS3):
        cx = tab_x(i); col = WHITE if i == selected else T.rgba(WHITE, .84)
        nav._seen(s, name, cx - 26, y + 40, 52, 12, col); icon(s, ic, cx, y + 22, size - 1, col, weight='fill'); put(s, name, cx, y + 49.6, 'label', col, 'center')
    if dot is not None:
        cx = tab_x(dot) + 13; a = s.snapshot(); q = a[int((y + 27) * s.s), int((cx + 2) * s.s), :3]; s.changed()      # the ring is cut out of the glass it stands on
        s.c.drawCircle(cx, y + 12, 6.6, paint(0xFF000000 | int(q[0]) << 16 | int(q[1]) << 8 | int(q[2]))); s.c.drawCircle(cx, y + 12, 4.8, paint(dot_color)); s.changed()


def add_button(s, *, tone=None):
    x, y, d = ADD; glass(s, x, y, d, d, tone=_chrome_tone(s) if tone is None else tone); cx, cy = ADD_C; q = 10.6; p = paint(WHITE, stroke=3.3); nav._seen(s, 'plus', cx - q, cy - q, 2 * q, 2 * q, WHITE)
    s.c.drawLine(cx - q, cy, cx + q, cy, p); s.c.drawLine(cx, cy - q, cx, cy + q, p); s.changed()


def chrome(s, selected=0, dot=None, add=True, dot_color=PINK):
    _finish(s); tone = _chrome_tone(s); tab_bar(s, selected, dot, dot_color, tone=tone)
    if add: add_button(s, tone=tone)


def hairline(s, x0, x1, y, on='dark'):
    s.c.drawRect(skia.Rect.MakeLTRB(x0, y - HAIR_W / 2, x1, y + HAIR_W / 2), paint(HAIRLINE if on == 'dark' else HAIRLINE_INK)); s.changed()


# ---- the message ----------------------------------------------------------------
def _tailed(tx, y0, tip=9, half=11, base=None):
    """A rounded box joined softly to a small tail whose point is at tx (from the box's left), `tip` below the box. base: where the tail leaves the box, if
    that is not straight above the point: over the plus the box's own corner is in the way, so there the tail leans."""
    box = nav._sdf; base = tx if base is None else base; lean = tx - base
    def f(px, py, w, h, rt, rb):
        d = box(px, py, w, h, rt, rb); L = tip + 7; v = py - (h - 7); u = np.abs(px - base - lean * np.clip((v + 7) / L, 0, 1)); q = np.hypot(half, L)
        t = np.maximum((u * L + v * half - half * L) / q, -v); t = np.maximum(t, v - L + 1.6)
        m = np.clip(.5 + .5 * (d - t) / 5, 0, 1); return d * (1 - m) + t * m - 5 * m * (1 - m)
    return f


def toast(s, title, sub=None, action=None, dot=None, tail_to=None):
    x, w = MARGIN, CONTENT_W; h = 56 if not sub else 72 if action is None or isinstance(action, str) else 100; y = FLOAT_BOTTOM - h; cy = y + h / 2; right = x + w
    glass(s, x, y, w, h, RADIUS.toast, sdf=None if tail_to is None else _tailed(tab_x(tail_to) - x, y, base=min(tab_x(tail_to) - x, w - 40)))
    tx = INSET
    if dot is not None: s.c.drawCircle(tx + 5, cy, 5, paint(dot)); s.changed(); tx += 20
    edge = right - 20
    if action == 'chevron': icon(s, 'caret-right', right - 16 - icon_ink('caret-right', 16)[1], cy, 16, WHITE, weight='bold'); s.changed(); edge = right - 42
    elif sub and action and not isinstance(action, str):     # two lines, two actions: stacked, one width, their curve follows the toast's (28 - 10 = 18)
        pw = max(wide(a, 'caption', True) for a in action) + 28; r = right - 10; edge = r - pw - 8
        for a, yy in zip(action, (y + 10, y + h - 46)):
            s.c.drawPath(capsule(r - pw, yy, pw, 36), paint(WHITE, .16)); s.changed()
            nav._seen(s, a, r - pw + 14, yy + 13, pw - 28, 11, WHITE); put(s, a, r - pw / 2, yy + 23.4, 'caption', WHITE, 'center', strong=True)
    elif action:                                             # 44 high; the same gap above, below and at the right, so its curve follows the toast's
        gap = (h - 44) / 2; r = right - gap
        for a in reversed([action] if isinstance(action, str) else list(action)):
            pw = max(68, wide(a, 'caption', True) + 32); s.c.drawPath(capsule(r - pw, cy - 22, pw, 44), paint(WHITE, .16)); s.changed()
            nav._seen(s, a, r - pw + 16, cy - 5, pw - 32, 11, WHITE); put(s, a, r - pw / 2, cy + 5.4, 'caption', WHITE, 'center', strong=True); r -= pw + 8
        edge = r - 8
    room = edge - tx
    for t, style, st in ((title, 'body', True), (sub, 'caption', False)):
        if t and wide(t, style, st) > room: print(f'   TOAST TOO LONG by {wide(t, style, st) - room:.0f} pt, shorten the words: "{t}"')
    nav._seen(s, 'toast', tx, cy - 8, min(room, 120), 14, WHITE)
    put(s, title, tx, cy - 4.4 if sub else cy + 6.1, 'body', WHITE, strong=True, max_w=room)
    if sub: put(s, sub, tx, cy + 17, 'caption', T.rgba(WHITE, .82), max_w=room)
    return x, y, w, h


# ---- buttons --------------------------------------------------------------------
def text_ink(words, style='body', strong=False):
    """(left, right) of what the eye sees of a line, in points from where its first letter's box starts."""
    from kit.text import text_path
    st = _st(style, strong, words); b = text_path(str(words), **st).computeTightBounds(); return b.left(), b.right()


def icon_ink(name, size, weight='bold'):
    """(left, right) of an icon's ink, in points from its centre."""
    from kit.icons import icon_path, _stroked
    p, sw = _stroked(name, size) if weight != 'fill' else (None, None)
    if p is not None:
        if sw: q = skia.Path(); skia.Paint(Style=skia.Paint.kStroke_Style, StrokeWidth=sw).getFillPath(p, q); p = q      # its visible ends: the corners' own reach
        b = p.computeTightBounds(); return b.left(), b.right()
    b = icon_path(name, weight).computeTightBounds(); return (b.left() - 128) * size / 256, (b.right() - 128) * size / 256


def _label(s, label, x, y, w, col, icon_name):
    """Word and mark, centred as one group."""
    a, b = text_ink(label, 'body', True); m = y + HEIGHT.button / 2; i, j = icon_ink(icon_name, 17) if icon_name else (0, 0); g = 8 if icon_name else 0
    whole = b - a + g + j - i; x0 = x + (w - whole) / 2
    if wide(label, 'body', True) + (26 if icon_name else 0) > w - 32: print(f'   BUTTON TOO NARROW for "{label}"')
    text(s, label, x0 - a, m + 6.1, color=col, optical=False, **_st('body', True, label)); s.changed()
    if icon_name: icon(s, icon_name, x0 + b - a + g - i, m, 17, col, weight='bold'); s.changed()


def primary_button(s, label, x, y, w, on='dark', icon_name=None):
    fill, col = (WHITE, INK) if on == 'dark' else (INK, WHITE)
    s.c.drawPath(capsule(x, y, w, HEIGHT.button), paint(fill)); s.changed(); _label(s, label, x, y, w, col, icon_name); return x, y, w, HEIGHT.button


def quiet_button(s, label, x, y, w, icon_name=None, on='dark'):
    if on != 'dark':                                         # glass turns muddy on flat colour: a light ink tint there instead
        s.c.drawPath(capsule(x, y, w, HEIGHT.button), paint(INK, .13)); s.changed(); _label(s, label, x, y, w, INK, icon_name); return x, y, w, HEIGHT.button
    t = _GL.page_tone(s, x, y, w, HEIGHT.button, 6); navy = min(1., max(0., (float(t[2] - t[0]) - .06) / .10))      # on a navy card or page: the same navy, a step lighter, so it is a button and not a hole
    glass(s, x, y, w, HEIGHT.button, tone=t, up=.105 * navy); nav._seen(s, label, x + 16, y + 19, w - 32, 12, WHITE); _label(s, label, x, y, w, WHITE, icon_name); return x, y, w, HEIGHT.button


def round_button(s, icon_name, cx, cy, on='dark'):
    glass(s, cx - 22, cy - 22, 44, 44); d = 44               # one round button on every ground (`on` is kept for old calls)
    s.changed(); icon(s, icon_name, cx, cy, d * .47, WHITE, weight='bold'); s.changed(); return cx - d / 2, cy - d / 2, d, d


def menu(s, x, y, w, items, icons=True):
    """The one menu. items: (words, icon or None, strong, colour); None is the wide gap before what cannot be taken lightly. Icon left at 30, medium words at 52,
    48 a row, a line under the words only. 220 is the usual width. -> (x, y, w, h): the height follows from the rows (12 + 48 each + 9 for a gap)."""
    rh, gap = 48, 9; h = 12 + sum(gap if i is None else rh for i in items); glass(s, x, y, w, h, RADIUS.card); yy = y + 6; last = None
    for it in items:
        if it is None: s.c.drawRect(skia.Rect.MakeXYWH(x, yy + 1, w, gap - 2), paint(T.BLACK, .30)); s.changed(); yy += gap; last = None; continue
        t, ic, strong, col = it
        if last: hairline(s, x + 52, x + w - 20, yy)
        if ic: icon(s, ic, x + 30, yy + 24, 19 if ic != 'check' else 18, col, weight='bold'); s.changed()
        put(s, t, x + 52, yy + 30, 'body', col, strong=strong); yy += rh; last = it
    return x, y, w, h


SHARE19 = (('NA', 5), ('SA', 3), ('EU', 9), ('AF', 1), ('AS', 1))              # the sample traveller's 19 countries by continent


def continent_bar(s, x, y, w, h, share=SHARE19, shade=0xFF000000, soft=1., wait=None):
    """The one continent bar: a white die-cut pill with the continents' colours in it, each as long as its share. h is the whole height with the rim; the rim is .18 of
    it, the white cuts between colours .09, the shadow grows with it. shade: the shadow's colour, warm (0xFF2A1F08) on cream. soft: the shadow's strength, 0 for none.
    wait: a continent whose first sticker is not stuck in yet: its piece is pale, with a dashed cobalt line.
    Sizes in use: 23 on a passport page (x L - 1, w R - L + 2, so that the colours start on the text's edge), 18 on a share picture, 16 and 11 in the widgets."""
    c = s.c; rim = .18 * h; o = rrect(x, y, w, h, h / 2, smooth=0); k = h / 18
    for dy, b, a in ((.7, .7, .36), (2.4, 2.4, .20)):
        if soft: c.save(); c.translate(0, dy * k); c.drawPath(o, paint(shade, a * soft, blur=b * k)); c.restore()
    c.drawPath(o, paint(WHITE)); g = max(1.2, .09 * h); W_, H_ = w - 2 * rim, h - 2 * rim; u = (W_ - g * (len(share) - 1)) / sum(n for _, n in share); a = x + rim; b = y + rim
    inner = rrect(a, b, W_, H_, H_ / 2, smooth=0); c.save(); c.clipPath(inner, True)
    for q, n in share: c.drawRect(skia.Rect.MakeXYWH(a, b, n * u, H_), paint(COL[q], .40 if q == wait else 1.)); a += n * u + g
    c.restore()
    if wait:
        i = [q for q, _ in share].index(wait); n = share[i][1]; a = x + rim + sum(m for _, m in share[:i]) * u + g * i; p = skia.Path(); p.addRect(skia.Rect.MakeXYWH(a, b, n * u, H_)); p = skia.Op(p, inner, skia.PathOp.kIntersect_PathOp)
        d = paint(0xFF2838B4, stroke=max(1., h * .06), cap='butt'); d.setPathEffect(skia.DashPathEffect.Make([h * .14, h * .11], 0)); c.save(); c.clipPath(p, True); d.setStrokeWidth(d.getStrokeWidth() * 2); c.drawPath(p, d); c.restore()
    s.changed(); return x, y, w, h


def wheel_button(s): round_button(s, 'clock-counter-clockwise', *WHEEL)       # centre (364, 152): its right edge is on the margin, like the plus


# ---- the specimen sheet ----------------------------------------------------------
def specimen(out='/home/user/v2/out/v9/ukit/00-system.png'):
    from PIL import Image
    import p4_00_cover as V
    OUT = '/home/user/v2/out/v9/ukit/'; os.makedirs(OUT, exist_ok=True); strips = []
    def names(s, items, y, step=82):
        for k, (n, a, b, q) in enumerate(items):
            s.c.drawPath(rrect(MARGIN, y + k * step, CONTENT_W, 76, RADIUS.card), paint(COL[q])); yy = y + k * step
            put(s, n, INSET, yy + 35, 'row', INK); put(s, a, INSET, yy + 57, 'caption', INK_2); put(s, b, 354, yy + 57, 'caption', INK_2, 'right'); icon(s, 'caret-right', 364, yy + 38, 15, INK, rotate=90)
    # three real screens, 402 x 874 at 3x; the sheet shows their lower part
    s = home(); toast(s, 'Monterrey added'); chrome(s, 0); save(s, OUT + 'on-globe.png'); strips.append(s.snapshot()[..., :3].copy())
    s = Screen(); ground(s); put(s, 'Places', MARGIN, 97, 'title'); put(s, '19 countries · 164 cities', MARGIN, 120, 'caption', TEXT_2)
    names(s, [('Peru', '6 cities', 'Nov 2026', 'SA'), ('Morocco', '6 cities', 'Oct 2026', 'AF'), ('United Kingdom', '8 cities', 'Jul 2026', 'EU'), ('Brazil', '6 cities', 'May 2026', 'SA'), ('Mexico', '10 cities', 'Mar 2026', 'NA'),
              ('Iceland', '6 cities', 'Feb 2026', 'EU'), ('Portugal', '6 cities', 'Dec 2025', 'EU'), ('Bahamas', '1 city', 'Apr 2025', 'NA'), ('Costa Rica', '3 cities', 'Jan 2025', 'NA')], 146)
    toast(s, 'Sydney added', 'Australia sticker is waiting', 'Undo'); chrome(s, 1, dot=2); save(s, OUT + 'on-list.png'); strips.append(s.snapshot()[..., :3].copy())     # on purpose without fade_bottom: the hardest case
    s = Screen(); ground(s); s.c.drawPath(rrect(8, 114, 386, 800, 17), paint(V.COVER)); s.c.drawPath(rrect(18, 119, 370, 800, 12), paint(V.CREAM)); s.changed(); figure_line(s, 20, 'countries', 42, 222)
    toast(s, 'Your passport is ready', dot=PINK, tail_to=2); chrome(s, 2); save(s, OUT + 'on-paper.png'); strips.append(s.snapshot()[..., :3].copy())

    S = Screen(603, 1311, 2, bg=GROUND); L, Rr = 28, 575; q = lambda t, x, y, **k: put(S, t, x, y, 'label', TEXT_2, **k)
    rows = [('display', '164', 'Big counts'), ('title', 'Places', 'Screen title'), ('headline', 'Mexico', 'Card or sheet title'), ('row', 'United Kingdom', 'Name in a list'),
            ('body', 'Search your places', 'Body, fields'), ('caption', '10 cities · Mar 2026', 'Facts, quiet lines'), ('label', 'Passport', 'Tab labels, tags')]
    y = 0
    for (st, w, use), dy in zip(rows, (62, 48, 42, 35, 32, 29, 26)):
        y += dy; put(S, w, L, y, st); q(f"{st}  {TYPE[st]['size']}", 372, y); q(use, Rr, y, align='right')
    hairline(S, L, Rr, 294)
    # counts as on the Map, and the same figure on paper
    x0 = L - 40
    for i, (n, w) in enumerate(((20, 'countries'), (23, 'states'), (165, 'cities'))):
        cx = x0 + 85 + i * 108; c = PINK if i == 0 else WHITE; put(S, n, cx, 349, 'display', c, 'center'); put(S, w, cx, 369, 'caption', c if i == 0 else T.rgba(WHITE, .86), 'center')
    S.c.drawPath(rrect(345, 310, 230, 72, RADIUS.tile), paint(V.CREAM)); figure_line(S, 20, 'countries', 361, 362)
    hairline(S, L, Rr, 398)
    quiet_button(S, 'Show on map', L + 162, 416, 180); primary_button(S, 'Next', L, 416, 150, icon_name='caret-right'); round_button(S, 'x', 437, 441); round_button(S, 'export', 495, 441); round_button(S, 'magnifying-glass', 553, 441)
    S.c.drawPath(rrect(L, 480, Rr - L, 82, RADIUS.card), paint(COL['NA'])); S.changed()
    primary_button(S, 'Show on map', L + 16, 496, 180, on='colour'); quiet_button(S, 'Undo', L + 208, 496, 110, on='colour'); round_button(S, 'x', Rr - 34, 521, on='colour'); put(S, 'Mexico', 372, 530, 'headline', INK)
    y = 582; top, hh = 652, 222
    notes = [('Plain toast', 'over the globe', ['x 16 to 386', 'bottom at 779', '56 high']), ('Two lines, Undo', 'over a list, no fade', ['72 high', 'Undo 44 high', 'dot on the tab']), ('Dot and tail', 'over cream paper', ['body stays put', 'tail for teaching', 'only'])]
    for im, (a, b, c) in zip(strips, notes):
        im = np.asarray(Image.fromarray(im[top * 3:]).resize((804, hh * 2), Image.LANCZOS))
        t = Screen(402, hh, 2); t.blit(im); S.c.save(); S.c.clipPath(rrect(L, y, 402, hh, 20), True); pic = skia.Image.fromarray(t.snapshot().copy(), skia.kRGBA_8888_ColorType)
        S.c.drawImageRect(pic, skia.Rect.MakeXYWH(L, y, 402, hh), skia.SamplingOptions()); S.c.restore(); S.changed()
        put(S, a, 446, y + 26, 'caption', strong=True); q(b, 446, y + 45)
        for k, z in enumerate(c): q(z, 446, y + 78 + 18 * k)
        y += hh + 16
    nav.report(); print(S.save(out))


if __name__ == '__main__': specimen()

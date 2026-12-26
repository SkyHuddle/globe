"""Settings, BEST round. One page, no scrolling, reached from the small person button on the Passport's cover, so it stands on the Passport's own navy and its rows are
the same glass as the buttons there. On u_kit, x_shared and the Places map tiles."""
import q_air                                                 # more air after a figure that ends in 1
from q_places_open_common import *
from q_places_open_common import us_surface, ndi, _simple
from q_photos_pics import pic
import p4_00_cover as V                                      # the cover's globe and colours
from q_kit_book import navy_ground, NAVY_VEIL, NAVY_SHADE
OUT = '/mnt/project-files/mockups/v9/settings/'
SUB = T.rgba(WHITE, .70)


def page(title, back=False, size='title'):
    s = Screen(); navy_ground(s)                             # the glow behind the book is behind the rows here
    if back: round_button(s, 'caret-left', X + 22, 84); put(s, title, X + 56, 93, 'headline')
    else: put(s, title, X, 97, size); round_button(s, 'x', RIGHT - 22, 84)
    return s


def card(s, y, h, r=RADIUS.card): glass(s, X, y, W, h, r)      # the page's navy glass, as every sheet and button on the Passport
def veil(s): s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(*NAVY_VEIL)); s.changed()      # what steps back behind a sheet here: the Passport's veil
def under(s, x, y): a = s.snapshot()[int(y * s.s), int(x * s.s), :3]; s.changed(); return 0xFF000000 | int(a[0]) << 16 | int(a[1]) << 8 | int(a[2])      # the colour that lies there, for a cut-out line


def row(s, y, h, ic, words, sub=None, right=None, arrow=True, line=True, live=True):
    """Icon, words, one quiet line; a value and an arrow only where something opens."""
    if line: hairline(s, 74, RIGHT - 16, y)
    m = y + h / 2; icon(s, ic, 45, m, 23, WHITE if live else SUB, weight='bold'); s.changed(); edge = RIGHT - 20
    if arrow: chevron(s, edge - 2, m, size=14); edge -= 18
    if right: text(s, right, edge, m + 5.8, color=SUB, align='right', **TYPE['body']); s.changed(); edge -= wide(right) + 10
    room = edge - 74
    for t, st in ((words, 'body'), (sub, 'caption')):
        if t and wide(t, st) > room: print('   ROW TOO LONG', t, wide(t, st) - room)
    put(s, words, 74, m - 4 if sub else m + 6, 'body')
    if sub: put(s, sub, 74, m + 17, 'caption', SUB)


def home_tile(s, y, h):
    """Home as a piece of the map: its state lit, the pin in its true spot. The whole tile opens the same search as in first launch."""
    pr = R.home_map(s, y, h); pin(s, *pr(41.88, -87.63), 36)
    icon(s, 'house', X + 23, y + 30, 16, WHITE, weight='fill'); put(s, 'Home', X + 37, y + 35.4, 'caption', T.rgba(WHITE, .9)); put(s, 'Chicago', X + 16, y + 66, 'headline'); put(s, 'Illinois', X + 16, y + 88, 'caption', T.rgba(WHITE, .86))
    put(s, 'Change', X + 16, y + h - 20, 'caption', strong=True); chevron(s, RIGHT - 22, y + h - 25.4, size=14)      # it opens, so it has the rows' arrow, in their column


# ---- pictures in place of line icons, where the app has the thing itself. row() and the price page ask for them by the old icon's name ----------------------
def _photos(s, x, y):
    """The two overlapping pictures of "Find places in my photos" (photos/08), smaller."""
    gap = under(s, x + 21, y)
    for dx, dy, n in ((4, -3.5, 'dusk'), (-4, 3.5, 'terraces')):
        a, b = x + dx - 11.5, y + dy - 11.5; p = rrect(a, b, 23, 23, 6.5); c = s.c; c.drawPath(p, paint(gap, stroke=3)); c.save(); c.clipPath(p, True)
        c.drawImageRect(pic(n), skia.Rect.MakeXYWH(a, b, 23, 23), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), skia.Paint(AntiAlias=True)); c.drawPath(p, paint(WHITE, .26, stroke=1.4)); c.restore()
    s.changed()


PAPER, PAPER_HEAD, PAPER_LINE = 0xFFF6F0E2, 0xFFE9E0CB, 0xFFD9CFB8      # the file's own paper, as it is seen after "Save a copy" (03)
def _slip(s, x, y):
    """A slip of the file: its heading and three lines."""
    w, h = 23, 29; c = s.c; c.save(); c.translate(x, y); c.rotate(-5); p = rrect(-w / 2, -h / 2, w, h, 3.5); c.drawPath(rrect(-w / 2, -h / 2 + 1.6, w, h, 3.5), paint(T.BLACK, .45, blur=2.4)); c.drawPath(p, paint(PAPER)); c.save(); c.clipPath(p, True)
    c.drawRect(skia.Rect.MakeXYWH(-w / 2, -h / 2, w, 7.6), paint(PAPER_HEAD))
    for k in range(4):
        yy = -h / 2 + 3.9 + k * 7.1; ink = paint(INK, .74 if k == 0 else .46)
        for a, b in ((-8.6, 7.4 if k != 2 else 5.8), (.6, 3.4), (5.6, 3.2)): c.drawPath(capsule(a, yy - .9, b, 1.8), ink)
        if k: c.drawRect(skia.Rect.MakeXYWH(-w / 2, yy - 3.9, w, .6), paint(PAPER_LINE))
    c.restore(); c.restore(); s.changed()


def _dots(s, x, y):
    """The six continents, in the order of the 197 dots on the page it opens."""
    for i, q in enumerate(('AF', 'AS', 'EU', 'NA', 'OC', 'SA')): s.c.drawCircle(x + (i % 3 - 1) * 10.4, y + (i // 3 - .5) * 10.4, 4.1, paint(COL[q]))
    s.changed()


def _passport(s, x, y):
    """The closed passport, small: cobalt cloth, the pages' edge, the striped globe. For "The full passport" on the price pages."""
    w, h = 22, 30; c = s.c; a, b = x - w / 2, y - h / 2; r = (2, 4, 4, 2); c.drawPath(rrect(a, b + 2.2, w, h, r), paint(T.BLACK, .5, blur=2.6))
    c.drawPath(rrect(a + 1.2, b + 1.6, w, h, r), paint(V.CREAM)); c.drawPath(rrect(a, b, w, h, r), paint(V.COVER)); c.save(); c.clipPath(rrect(a, b, w, h, r), True); c.drawRect(skia.Rect.MakeXYWH(a, b, 2.2, h), paint(V.dark(V.COVER, .30)))
    c.drawPath(rrect(a + .5, b + .5, w - 1, h - 1, r), paint(WHITE, .22, stroke=1)); c.restore(); s.changed()
    V.globe4(s, x + 1, y + 1, 6.6, V.COVER, .7); c.drawPath(capsule(x + 1 - 5, b + 4.6, 10, 1.7), paint(0xFFF6D893)); s.changed()


def small_globe(s, x, y, r=21):
    """The cover's globe, which closes the page: the continents' belts, cut by the page's own ground, in a thin ring of its gold."""
    V.globe4(s, x, y, r, under(s, x, y), 1.5); s.c.drawCircle(x, y, r + 3.6, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=1.1, Shader=skia.GradientShader.MakeLinear([skia.Point(x - r, y - r), skia.Point(x + r, y + r)], [0xFFFCEBBE, 0xFFF6D893, 0xFFE2B65C]))); s.changed()


PICTURE = {'images': _photos, 'download-simple': _slip, 'globe-hemisphere-west': _dots, 'book-bookmark': _passport, 'the globe': small_globe}
_icon = icon
def icon(s, name, x, y, *a, **k): return PICTURE[name](s, x, y) if name in PICTURE else _icon(s, name, x, y, *a, **k)


def draw_settings(s, reach=False):
    home_tile(s, 124, 220); y, rh = 356, 72; card(s, y, 3 * rh)
    row(s, y, rh, 'cloud-check', 'Saved to iCloud · Just now', 'No account and no sign-in', arrow=False, line=False)
    row(s, y + rh, rh, 'download-simple', 'Save a copy', 'A plain file any spreadsheet opens')
    row(s, y + 2 * rh, rh, 'images', 'Find places in my photos', 'You check each one before it’s added'); y += 3 * rh + 12; rh = 60
    card(s, y, 2 * rh); row(s, y, rh, 'globe-hemisphere-west', 'What is a country?', right='197', line=False); row(s, y + rh, rh, 'info', 'About'); y += 2 * rh
    icon(s, 'the globe', 201, y + 56); return y

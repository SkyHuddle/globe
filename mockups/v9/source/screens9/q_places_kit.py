"""Places, v9: the pieces its screens share beyond a tile. Import q_places_open_common (it brings these) or this file alone.
  globe_button(s, bottom)              the small round glass globe in the lower right corner of an opened country's map: "Show on map"
  visit_pill, visit_pills              "2016", "+ Visit": the visits of one place
  pressed_row(s, city, y)              a row of an opened country that has been tapped: it stays lit behind the sheet
  city_sheet(s, city, country, ...)    the sheet of one city, the country's own piece of the map behind all of it
  swiped_row(s, name, year, y)         a row slid to the left, with its two round controls uncovered

WORDS FOR VOICEOVER. These controls show no words, so each must be built with its label (and, where it says so, a hint):
  globe button        "Show on map"                                hint "Moves the globe to the United Kingdom"
  "..." in a head     "More for United Kingdom"
  arrow in a head     "Close United Kingdom"
  date pill "2016"    "Visited in 2016", button                     hint "Changes the date"          drawn with the calendar mark, so the pill says by itself what it opens
  "+ Visit"           "Add another visit to Edinburgh"
  swipe, calendar     "Change date"                                also an action of the row itself, for those who do not swipe
  swipe, bin          "Remove Bath"                                also an action of the row itself; then the message "Bath removed" with Undo
The globe is the Map tab's own icon and the calendar is the one of the date sheet: neither appears here for the first time."""
from q_places_common import *
import q_places_common as Q
TXT = X + 16                                                 # where words start in an opened card
ROW = WO.ROW                                                 # a city's row, 44
RED_FILL = 0xFFE5404E                                        # the bin's disc; white on it 4.0 to 1 (a mark needs 3)
LIT = 0xFF2F64AC                                             # a pressed row, on the sea
ROW_UP = 0xFF1D57A3                                          # a row lifted by the finger
TRAY = 0xFF0A2850                                            # what lies under a row that has been slid away
GAP_ = 12                                                    # the globe's distance from the card's edges, as the arrow's in the head


def globe_button(s, bottom, right=RIGHT, inset=GAP_):
    """VoiceOver: "Show on map". 44 across, so all of it is the touch area; bottom, right: the card's own edges."""
    return round_button(s, 'globe-hemisphere-west', right - inset - 22, bottom - inset - 22)


# ---- visits ------------------------------------------------------------------------------
def visit_pill(s, words, x, y, col=None, ic=None):
    """44 high. A visit you have is lit in the continent's colour (col); the offer beside it is quiet glass-white. Its mark and word are centred as one. Returns its right end."""
    w = wide(words, 'caption', True) + 36 + (21 if ic else 0); on = col is not None; ink = INK if on else WHITE
    s.c.drawPath(capsule(x, y, w, 44), paint(col) if on else paint(WHITE, .16)); s.changed()
    if ic: icon(s, ic, x + 26, y + 22, 16, ink, weight='bold'); s.changed()
    text(s, words, x + w / 2 + (10.5 if ic else 0), y + 27.4, color=ink, align='center', **dict(TYPE['caption'], width='semiexpanded', weight='bold', tracking_em=-.006)); s.changed(); return x + w


def visit_pills(s, years, x, y, end, col):
    """The years, latest first, and "+ Visit" at the end: 8 between them. If they do not fit, the oldest wait behind a quiet "+2"."""
    Y_ = sorted(set(years), reverse=True); w = lambda t, ic: wide(t, 'caption', True) + 36 + (21 if ic else 0); n = len(Y_)
    room_ = lambda n: sum(w(str(q), 1) + 8 for q in Y_[:n]) + (w(f'+{len(Y_) - n}', 0) + 8 if n < len(Y_) else 0) + w('Visit', 1) <= end - x
    while n > 1 and not room_(n): n -= 1
    for q in Y_[:n]: x = visit_pill(s, str(q), x, y, col, 'calendar-blank') + 8
    if n < len(Y_): x = visit_pill(s, f'+{len(Y_) - n}', x, y) + 8
    return visit_pill(s, 'Visit', x, y, None, 'plus')


def pressed_row(s, city, y, x=X + 6, w=184):
    s.c.drawPath(rrect(x, y + 2, w, ROW - 4, RADIUS.tile), paint(LIT)); s.changed(); put(s, city['name'], TXT, y + 28, 'body'); WO.chevron(s, x + w - 10, y + 22, size=11, col=WHITE); Y.fig(s, max(city['years']), x + w - 21, y + 28, WHITE)


# ---- the sheet of one city ------------------------------------------------------------------
SHEET_H = 346
def _sheet(x, y, w, h):
    r = skia.RRect(); a, b = RADIUS.sheet, RADIUS.sheet_bottom; r.setRectRadii(skia.Rect.MakeXYWH(x + .4, y + .4, w - .8, h - .8), [(a, a), (a, a), (b, b), (b, b)]); p = skia.Path(); p.addRRect(r); return p


def city_sheet(s, city, country, k=54, at=(292, 116), h=SHEET_H, sink=(120, 206), own=None, line=1.9, fine=False):
    """The whole sheet is one piece of the map: the city at `at` (from the sheet's corner), k points to a degree. The land sinks into the sea over `sink`, before the pills.
    own(ring) -> bool leaves out a piece that would lie under the words. fine: the 1:10m coast; so large, its fjords are restless, so the plain one is the default. Returns the sheet's top. Draw dim(s) and pressed_row() before it."""
    c = s.c; x, w, L, E = 8, 386, 32, 370; top = 849 - h; box = nav._sdf; cx, cy = at
    glass(s, x, top, w, h, RADIUS.sheet, sdf=lambda X_, Y_, W_, H_, rt, rb: box(X_, Y_, W_, H_, RADIUS.sheet, RADIUS.sheet_bottom))      # for its shadow and edge; the map covers it
    def make():
        now = MT.world; MT.world = Q._fine_world if fine else Q.world
        try: img, _ = MT._map_shut(country, w, h, city['lat'], city['lon'], k, cx, cy, line, big=True, near=(0,), calm=(('y', 250, 130),), own=own)
        finally: MT.world = now
        t = 1 - MT.steps((('y', sink[1], sink[0]),), *img.shape[:2])[..., None]; return img * (1 - t) + MT.sea_rgb(*img.shape[:2]) * t
    im = MT._cached((country, 'sheet-' + city['name'].lower().replace(' ', '-'), (w, h, k, cx, cy, sink, line, fine)), make); p = _sheet(x, top, w, h)
    c.save(); c.clipPath(p, True); c.drawImageRect(im, skia.Rect.MakeXYWH(x, top, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True)); c.drawPath(p, paint(WHITE, .22, stroke=1.6)); c.restore(); s.changed()
    c.drawPath(capsule(183, top + 7, 36, 5), paint(0xFF0A2247, .55, blur=3)); c.drawPath(capsule(183, top + 7, 36, 5), paint(WHITE, .85)); s.changed(); pin(s, x + cx, top + cy, 38)
    put(s, city['name'], L, top + 54, 'headline'); put(s, tile_name(country), L, top + 78, 'caption', T.rgba(WHITE, .9)); round_button(s, 'x', x + w - 12 - 22, top + 12 + 22)
    y = top + 146; put(s, 'Visits', L, y, 'caption', T.rgba(WHITE, .9)); visit_pills(s, city['years'], L, y + 14, E, MT.CONTINENT_COLOUR[country])
    by = top + h - 24 - 44 - 6 - 50 - 2; primary_button(s, 'Show on map', L, by, E - L); put(s, 'Remove ' + city['name'], 201, by + 50 + 6 + 27.4, 'caption', Y.RED_ON_SEA, 'center', strong=True); return top      # the red line's touch area: by + 56 to by + 100


# ---- the swipe -----------------------------------------------------------------------------
DIM_SWIPE = .34                                              # everything else steps back this much, less than behind a sheet: you are still in the list
def swiped_row(s, name, year, y, h=50):
    """The row at y (its top; 44 high at rest) lifted and slid left under the card's edge. It uncovers a glass calendar ("Change date") and a red bin ("Remove"), both 44
    across, 8 apart, 16 from the card's edge, on the row's own strip of dark sea, so that they belong to the row and not to the map. The name waits at the margin while the row moves (in the app too: a plain swipe would push "Bath" out of view).
    Draw chrome and dim(s, DIM_SWIPE) before it."""
    c = s.c; m = y + ROW / 2; r1 = RIGHT - 16 - 44 - 8 - 44 - 14; r = (0, 18, 18, 0); c.save(); c.clipRect(skia.Rect.MakeLTRB(X + .7, 0, RIGHT - .7, 874))
    c.drawRect(skia.Rect.MakeLTRB(X, m - h / 2, RIGHT, m + h / 2), paint(TRAY))
    for yy in (m - h / 2, m + h / 2): c.drawRect(skia.Rect.MakeLTRB(X, yy - .4, RIGHT, yy + .4), paint(WHITE, .14))
    c.drawPath(rrect(X - 40, m - h / 2 + 1, r1 - X + 43, h, r), paint(T.BLACK, .55, blur=8)); p = rrect(X - 40, m - h / 2, r1 - X + 40, h, r); c.drawPath(p, paint(ROW_UP)); c.drawPath(p, paint(WHITE, .20, stroke=1)); c.restore(); s.changed()
    put(s, name, TXT, y + 28, 'body')
    if year: Y.fig(s, year, r1 - 18, y + 28, WHITE)
    cx = RIGHT - 16 - 22
    for q in (cx, cx - 52): c.drawCircle(q, m + 3, 22, paint(T.BLACK, .40, blur=6))
    s.changed(); round_button(s, 'calendar-blank', cx - 52, m)
    c.drawCircle(cx, m, 22, paint(RED_FILL)); c.drawCircle(cx, m, 21.6, paint(WHITE, .28, stroke=.8)); s.changed(); icon(s, 'trash', cx, m, 21, WHITE, weight='bold'); s.changed()

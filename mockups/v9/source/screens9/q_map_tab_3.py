"""Map tab 3, v8: the plus, on the new globe. 03: "Lis" typed. 03b: Lisle is in, the field is empty again and the sheet is still open for the next place.
Rows, sticker sizes and words are y_map_tab_3's. New: the globe behind, and the lasting row "Find places in my photos" (q_photos_8.photos_row, called, not copied).
That row stands right under the field while the field is empty, and makes room as soon as a letter is typed: so it is in 03b and not in 03."""
import q_air                                                 # more air after a figure that ends in 1
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import q_globe as QG
import q_stickers_cache                                      # the plain sticker of a country without a drawing, in its new cut
import q_photos_8 as P8
import q_places_common as QP
from kit.text import text_path
import y_map_tab_3 as A
from y_map_tab_3 import *
OUT = '/mnt/project-files/mockups/v9/map-tab/'
A.OUT = OUT; A.seat = lambda *_: None; A.spaced = lambda *_, **__: None; A.globe_screen = QG.globe_screen


def name(s, typed, rest, where, m, mark):
    """One result row, as in y_map_tab_3; the first letter's ink stands on NX, exactly above the line under it."""
    mark(X + 24, m); st = dict(TYPE['row']) if typed else MED; x = NX - max(0, text_path((typed or rest)[0], **st).computeTightBounds().left())
    if typed: x += text(s, typed, x, m - 1.5, optical=False, **st)
    if rest: text(s, rest, x, m - 1.5, color=WHITE if not typed else T.rgba(WHITE, .88), optical=False, **MED)
    s.changed(); where, new = where if isinstance(where, tuple) else (where, None); put(s, where, NX, m + 19, 'caption', TEXT_2)
    if new: put(s, 'New country', NX + wide(where + ' · ', 'caption'), m + 19, 'caption', new, strong=True); put(s, '·', NX + wide(where + ' ', 'caption'), m + 19, 'caption', TEXT_2)      # in its continent's colour: the one it will light up in


def chevron(s, m): icon(s, 'caret-right', R - 17.6, m, 16, TEXT_2, weight='bold'); s.changed()      # in the column of the round plus buttons
_glass = A.glass
def full_glass(s, x, y, w, h, *a, **k): return _glass(s, -2, y, 406, h, *a, **k) if w == 402 else _glass(s, x, y, w, h, *a, **k)      # a sheet as wide as the screen has no side edges
A.name, A.chevron, A.glass, P8.chevron = name, chevron, full_glass, chevron


def typing():
    QP.HOLDS.add('portugal')                                 # the one country whose sticker holds a photo: its corner is folded, as in the Passport
    s, y = sheet('Cancel', None, (19, 23, 164), 'Lis'); st = lambda k: lambda cx, cy: MT.sticker(s, k, cx, cy, 50)
    assert len(next(x for x in cities() if x['name'] == 'Lisbon')['years']) == 3
    for i, (rest, where, mark) in enumerate([('bon', 'Portugal', st('portugal')), ('le', 'Illinois, United States', st('united_states')), ('more', ('Ireland', COL['EU']), lambda cx, cy: plain_sticker(s, 'ireland', cx, cy, 50))]):
        m = y + H / 2
        if i: hairline(s, NX, R, y); plus(s, m)
        else: put(s, 'Visited 3 times', R - 17 - 11.5, m + 5.4, 'caption', WHITE, 'right'); chevron(s, m)
        name(s, 'Lis', rest, where, m, mark); y += H
    hairline(s, NX, R, y); pin_row(s, y); keyboard(s); save(s, OUT + '03-add.png')


def stays():
    s, y = sheet('Done', CORAL, (19, 23, 165), None); st = lambda cx, cy: MT.sticker(s, 'united_states', cx, cy, 50)
    y = P8.photos_row(s, y); hairline(s, NX, R, y); m = y + H / 2; name(s, 'Lisle', '', 'Illinois, United States', m, st); x = small_button(s, 'Undo', R, m)
    w = wide('Added', 'caption', True); put(s, 'Added', x - 8, m + 5.4, 'caption', WHITE, 'right', strong=True); icon(s, 'check', x - 8 - w - 11, m, 14, WHITE, weight='bold'); s.changed(); y += H
    hairline(s, NX, R, y); m = y + H / 2; name(s, '', 'Naperville', 'Near Lisle · Illinois', m, st); plus(s, m); y += H      # one suggestion, not two: the photo row has taken the second one's place
    hairline(s, NX, R, y); pin_row(s, y); print('rows end', y + H, 'keyboard 560'); keyboard(s); save(s, OUT + '03b-add-stays-open.png')


if __name__ == '__main__': typing(); stays()

"""Map tab 3: the plus. An Add a place sheet rises over the tab bar for as long as the keyboard is up."""
from t_map_tab_common import *
KB, KEY, KEY2 = 0xFF1B1C20, 0xFF4B4D54, 0xFF33353B



def keyboard(s, y=560):
    """c_add_3's keyboard, with a search key and Shift resting."""
    c = s.c; q = skia.RRect(); q.setRectRadii(skia.Rect.MakeXYWH(0, y, 402, 330), [skia.Point(26, 26)] * 2 + [skia.Point(0, 0)] * 2); c.drawRRect(q, paint(KB)); y += 12
    def key(x, w, t=None, ic=None, col=KEY, size=23, ink=T.WHITE):
        c.drawPath(rrect(x, y + 1.2, w, 43, 8), paint(T.BLACK, .45)); c.drawPath(rrect(x, y, w, 43, 8), paint(col))
        if t: text(s, t, x + w / 2, y + (29.5 if size > 18 else 27.5), size=size, align='center', color=ink)
        if ic: icon(s, ic, x + w / 2, y + 21.5, 22, T.WHITE, weight='regular')
    for t, x0 in (('qwertyuiop', 4), ('asdfghjkl', 23.8)):
        for i, ch in enumerate(t): key(x0 + i * 39.6, 33.6, ch)
        y += 54
    key(4, 44, ic='arrow-fat-up', col=KEY2)
    for i, ch in enumerate('zxcvbnm'): key(63.4 + i * 39.6, 33.6, ch)
    key(354, 44, ic='backspace', col=KEY2); y += 54
    key(4, 92, '123', col=KEY2, size=17); key(102, 198, 'space', size=17); key(306, 92, 'done', col=0xFFF4F4F2, size=17, ink=INK)
    icon(s, 'smiley', 38, 833, 27, 0xFFD5D7DB, weight='regular'); icon(s, 'microphone', 364, 833, 26, 0xFFD5D7DB, weight='regular'); s.changed()


def tick(s, x, y, on):
    c = s.c; p = skia.Path(); p.moveTo(x - 6, y + .4); p.lineTo(x - 1.6, y + 4.8); p.lineTo(x + 6.4, y - 4.8)
    if on: c.drawCircle(x, y, 15, paint(YELLOW)); c.drawPath(p, paint(INK, stroke=3))
    else: c.drawCircle(x, y, 14, paint(T.WHITE, .62, stroke=2)); c.drawPath(p, paint(T.WHITE, .62, stroke=2.6))
    s.changed()


s = home(); c = s.c; c.drawRect(skia.Rect.MakeWH(402, 874), paint(T.BLACK, .50)); s.changed(); TOP = 184
nav.dark_glass(s, 8, TOP, 386, 866 - TOP, rt=36, rb=54, blur=30, tint=.80, shadow=.40); c.drawPath(capsule(201 - 18, TOP + 7, 36, 5), paint(T.WHITE, .38)); s.changed()
text(s, 'Add a place', 28, 242, size=28, width='semiexpanded', weight='bold', tracking_em=-.012)
# Cancel sits where the thumb looks for a way out
c.drawPath(rrect(294, 210, 80, 44, 22), paint(T.WHITE, .17)); s.changed(); text(s, 'Cancel', 334, 238, size=17, weight='semibold', align='center', **SOFT)
y = 261; c.drawPath(rrect(16, y, 370, 52, 26), paint(T.WHITE, .13)); c.drawPath(rrect(17, y + 1, 368, 50, 25), paint(T.WHITE, .80, stroke=2)); s.changed()
icon(s, 'magnifying-glass', 40, y + 26, 20, T.WHITE, weight='bold'); w = text(s, 'Lis', 60, y + 33, size=21, weight='semibold', optical=False, **SOFT)
c.drawPath(capsule(60 + w + 2, y + 13, 2.4, 26), paint(YELLOW)); icon(s, 'x-circle', 362, y + 26, 22, nav.SECOND, weight='fill'); y += 60
visits = next(x for x in cities() if x['name'] == 'Lisbon')['years']; assert len(visits) == 3
ROWS = [('bon', 'Portugal', '3 visits already', YELLOW, True), ('le', 'Illinois, United States', None, CORAL, False), ('more', 'Ireland', 'New country', YELLOW, False)]
for i, (rest, where, note, col, on) in enumerate(ROWS):
    h = 56; m = y + h / 2
    if i: c.drawRect(skia.Rect.MakeXYWH(68, y, 306, 1 / 3), paint(T.WHITE, .24))
    c.drawPath(rrect(24, m - 17, 34, 34, 11), paint(col)); s.changed(); icon(s, 'map-pin', 41, m, 21, INK, weight='fill')
    a = text(s, 'Lis', 70, m - 2, size=19, weight='bold', optical=False, **SOFT); text(s, rest, 70 + a, m - 2, size=19, weight='medium', color=T.rgba(T.WHITE, .86), optical=False, **SOFT)
    b = text(s, where + ('  ·  ' if note else ''), 70, m + 17, size=15, color=nav.SECOND, optical=False, **SOFT)
    if note: text(s, note, 70 + b, m + 17, size=15, weight='semibold', color=col if note == 'New country' else nav.SECOND, optical=False, **SOFT)
    tick(s, 356, m, on); y += h
y += 5; c.drawPath(rrect(16, y, 370, 56, 28), paint(T.WHITE, .09)); s.changed(); m = y + 28
plus_button(s, 44, m, 44)
text(s, 'Drop a pin instead', 78, m - 3, size=17, weight='semibold', **SOFT); text(s, 'Drag the + onto the globe', 78, m + 16, size=15, color=nav.SECOND, **SOFT)
icon(s, 'arrow-up', 356, m, 20, nav.SECOND, weight='bold'); print('rows end', y + 56)
keyboard(s); save(s, OUT + '03-add.png')

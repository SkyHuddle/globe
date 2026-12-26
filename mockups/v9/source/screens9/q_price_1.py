"""01 Reaching for an extra. The share sheet as it is; the one-year side of the switch carries the quiet word "Extra". No lock, no colour, nothing covered.
03 After paying: the same sheet, open on the year that was asked for, with one warm line."""
import sys
import q_share_screens as SS
from q_price_common import *


def tagged_switch(s, on, cx, y, w, h=44, press=False):
    """press: the 2026 half is under the finger, lit as every pressed control is."""
    c = s.c; x = cx - w / 2; c.drawPath(capsule(x, y, w, h), paint(WHITE, .10)); g = 3; sw = (w - 6 - g) / 2; c.drawPath(capsule(x + 3 + on * (sw + g), y + 3, sw, h - 6), paint(WHITE)); s.changed()      # g: between the halves, as much as round them
    if press: c.drawPath(capsule(x + 3 + sw + g, y + 3, sw, h - 6), paint(WHITE, .16)); s.changed()
    put(s, 'All time', x + 3 + sw / 2, y + h / 2 + 5.4, 'caption', INK if on == 0 else WHITE, 'center', strong=True)
    a = wide('2026', 'caption', True); b = wide('Extra', 'label'); tw = b + 14; x0 = x + 3 + g + 1.5 * sw - (a + 7 + tw) / 2
    put(s, '2026', x0, y + h / 2 + 5.4, 'caption', WHITE, strong=True); c.drawPath(capsule(x0 + a + 7, y + h / 2 - 10, tw, 20), paint(WHITE, .16)); s.changed(); put(s, 'Extra', x0 + a + 7 + tw / 2, y + h / 2 + 4.3, 'label', WHITE, 'center')


def before():
    """The share sheet's own drawing, with only its switch replaced."""
    keep = SS.switch, SS.OUTS; SS.switch = lambda s, words, on, cx, y, w: tagged_switch(s, on, cx, y, 246, press=True); SS.OUTS = OUT_P
    try: SS.share_screen(0, '01-reaching-for-an-extra.png')
    finally: SS.switch, SS.OUTS = keep


def after():
    s = Screen(); s.blit(np.asarray(Image.open(V8_ + 'share/02-share-2026.png').convert('RGBA')).copy(), 0, 0); s.changed(); c = s.c
    c.save(); c.clipPath(rrect(0, TOP, 402, 900, (RADIUS.sheet, RADIUS.sheet, 0, 0)), True); c.drawRect(skia.Rect.MakeLTRB(0, TOP + 14, 402, 874), paint(SHEET)); c.restore(); s.changed()
    h = 476; w = h * 9 / 16; picture(s, Q.OUT + 'picture-2026.png', 201 - w / 2, PY, h)          # a little smaller for this once, so the line has its own room
    switch(s, ('All time', '2026'), 1, 201, TOP + 20, 208); round_button(s, 'x', 364, TOP + 42)
    put(s, 'Thank you', 201, 751, 'row', WHITE, 'center'); put(s, 'All four extras are yours to keep', 201, 773, 'caption', TEXT_2, 'center')
    w = (CONTENT_W - 8) / 2; y = 797; quiet_button(s, 'Save image', MARGIN, y, w); primary_button(s, 'Share', MARGIN + w + 8, y, w, icon_name='export'); home_indicator(s)
    print(s.save(OUT_P + '03-unlocked.png'))


if __name__ == '__main__': before(); after()

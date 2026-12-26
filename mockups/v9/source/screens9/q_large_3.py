"""03 The Places list with Increase Contrast switched on: solid grounds, a clear line round everything that can be tapped, white facts."""
from q_large_common import *
LINE = T.rgba(WHITE, .72)


def frame(s, x, y, w, h, r, a=LINE, st=1.6): s.c.drawPath(rrect(x + st / 2, y + st / 2, w - st, h - st, r - st / 2), paint(a, stroke=st)); s.changed()


if __name__ == '__main__':
    s = Screen(); s.c.clear(GROUND); s.changed(); put(s, 'Places', MARGIN, 97, 'title'); put(s, '19 countries · 164 cities', MARGIN, 120, 'caption')
    w = 18 + wide('Latest first', 'caption', True) + 36; x = RIGHT - w
    for a, b in ((MARGIN, x - 8 - MARGIN), (x, w)): s.c.drawPath(capsule(a, ROW1, b, 44), paint(0xFF17181C)); frame(s, a, ROW1, b, 44, 22)
    icon(s, 'magnifying-glass', MARGIN + 24, ROW1 + 22, 19, WHITE, weight='bold'); put(s, 'Search places', MARGIN + 44, ROW1 + 28.1, 'body'); put(s, 'Latest first', x + 18, ROW1 + 27.4, 'caption', strong=True); icon(s, 'caret-right', x + w - 22, ROW1 + 22.4, 13, WHITE, weight='bold', rotate=90); s.changed()
    y = LIST; heading(s, y, '2026', None); put(s, '6 countries', RIGHT, y + HEAD, 'caption', align='right'); y += BLOCK
    for c in latest():
        if y > 790: break
        Q.map_tile(s, c, y, words=max(wide(tile_name(c), 'row'), wide(facts_line(c), 'caption')), line=3.4)      # no dark veil: white on the new sea is 8.5 to 1 or more
        Q.bar_words(s, c, y, facts_line(c)); frame(s, X, y, W, BAR_H, RADIUS.card); y += BAR_H + GAP
    s.c.drawRect(skia.Rect.MakeLTRB(0, 783, 402, 874), paint(GROUND)); s.c.drawRect(skia.Rect.MakeLTRB(0, 783, 402, 784), paint(LINE)); s.changed()      # no fade in this setting: the bar stands on a solid ground with a line on top
    bx, by, bw, bh = BAR
    s.c.drawPath(capsule(bx, by, bw, bh), paint(0xFF17181C)); frame(s, bx, by, bw, bh, 31); st = (bw - 8) / 3; s.c.drawPath(capsule(bx + 5 + st, by + 5, st - 2, bh - 10), paint(WHITE)); s.changed()
    for i, (name, ic, size) in enumerate(nav3.TABS3): cx = tab_x(i); col = INK if i == 1 else WHITE; icon(s, ic, cx, by + 22, size - 1, col, weight='fill'); put(s, name, cx, by + 49.6, 'label', col, 'center')
    ax, ay, d = ADD; s.c.drawPath(capsule(ax, ay, d, d), paint(0xFF17181C)); frame(s, ax, ay, d, d, 31); p = paint(WHITE, stroke=3.8); cx, cy = ADD_C; s.c.drawLine(cx - 11, cy, cx + 11, cy, p); s.c.drawLine(cx, cy - 11, cx, cy + 11, p); s.changed(); save(s, OUT + '03-increase-contrast.png')

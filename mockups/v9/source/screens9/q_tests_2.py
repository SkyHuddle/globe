"""Light test 2: Places on the passport's cream paper. The same tiles, sizes and places as the dark list (v8 places-tab/01-list.png), only the ground changes."""
from q_places_list_common import *
from kit.chrome import status_bar, home_indicator
OUT = '/mnt/project-files/mockups/v9/tests/'; SCR = '/home/user/v2/out/v9/tests/'
CREAM, FIELD, LINE = 0xFFF6F1E6, 0xFFFFFDF8, T.rgba(INK, .16)


def field(s, x, y, w):
    s.c.drawPath(capsule(x, y, w, 44), paint(FIELD)); s.c.drawPath(capsule(x + .5, y + .5, w - 1, 43), paint(LINE, stroke=1)); s.changed()


def paper_header(s, label):
    put(s, 'Places', MARGIN, 97, 'title', INK); put(s, '19 countries \u00b7 164 cities', MARGIN, 120, 'caption', INK_2)
    w = 18 + wide(label, 'caption', True) + 8 + 12 + 16; x = RIGHT - w; field(s, x, ROW1, w); put(s, label, x + 18, ROW1 + 27.4, 'caption', INK, strong=True); icon(s, 'caret-right', x + w - 22, ROW1 + 22.4, 13, INK, weight='bold', rotate=90)
    fw = x - 8 - MARGIN; field(s, MARGIN, ROW1, fw); icon(s, 'magnifying-glass', MARGIN + 24, ROW1 + 22, 19, INK_2, weight='bold'); s.changed(); put(s, 'Search places', MARGIN + 44, ROW1 + 28.1, 'body', INK_2)


def grain(s):
    """The booklet's paper: a breath of tooth, no pattern under the list."""
    s.snapshot(); r = np.random.default_rng(4).normal(0, 1.1, s.px.shape[:2])[..., None]; s.px[..., :3] = np.clip(s.px[..., :3] + r, 0, 255).astype(np.uint8); s.changed()


def paper():
    s = Screen(bg=CREAM); s.c.clear(CREAM); grain(s); paper_header(s, 'Latest first'); y = LIST
    for n, (words, col, L) in enumerate(by_year()):
        y += AIR if n else 0
        if y > 780: break
        put(s, words, MARGIN, y + HEAD, 'row', INK); put(s, many(len(L), 'country', 'countries'), RIGHT, y + HEAD, 'caption', INK_2, 'right'); y += BLOCK
        for c in L:
            if y > 790: break
            shadow(s, rrect(X, y, W, BAR_H, RADIUS.card), dy=3, blur=5, alpha=.22, color=0xFF3A2E18); s.changed(); bar(s, c, y); y += BAR_H + GAP
        y -= GAP
    cs = [T.rgba(CREAM, a) for a in (0, .16, .5, .84, 1)]; s.c.drawRect(skia.Rect.MakeLTRB(0, 752, 402, 789.5), paint(shader=linear(0, 752, 0, 789, cs, [0, .25, .5, .75, 1]))); s.c.drawRect(skia.Rect.MakeLTRB(0, 789, 402, 874), paint(CREAM)); s.changed()
    chrome(s, 1); status_bar(s, dark_content=True); home_indicator(s, True); s.changed(); return s


if __name__ == '__main__': s = paper(); print(s.save(SCR + 'places-paper.png'))

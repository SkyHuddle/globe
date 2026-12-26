"""Places, searching for "ba", keyboard up.  python3 w_places_list_2.py"""
from w_places_list_common import *
Q = 'ba'


def hit(t): p = plain(t); return next((i for i in range(len(p)) if p.startswith(Q, i) and (i == 0 or not p[i - 1].isalpha())), None)      # the start of a word


def marked(s, t, x, y):
    """The typed letters at full white, the rest of the name a step back."""
    i = hit(t); quiet = T.rgba(WHITE, .72)
    for a, b, col in ((0, i, quiet), (i, i + len(Q), WHITE), (i + len(Q), len(t), quiet)):
        if a == b: continue
        s.c.save(); x0 = x + wide(t[:a], 'body', True) if a else x; x1 = x + wide(t[:b], 'body', True) if b < len(t) else 402
        s.c.clipRect(skia.Rect.MakeLTRB(x0 - (.0 if a else 3), y - 20, x1, y + 8), True); put(s, t, x, y, 'body', col, strong=True); s.c.restore()


def main():
    s = base(); c = s.c; y = 58
    # the field, in the title's place; Cancel leaves, the small x clears
    glass(s, MARGIN, y, 290, 44); icon(s, 'magnifying-glass', 38, y + 22, 18, WHITE, weight='bold'); w = put(s, Q, 56, y + 28, 'body')
    c.drawRect(skia.Rect.MakeXYWH(56 + w + 2, y + 11, 2, 22), paint(WHITE)); c.drawCircle(284, y + 22, 10, paint(WHITE, .70)); s.changed(); icon(s, 'x', 284, y + 22, 10, INK, weight='bold'); put(s, 'Cancel', RIGHT, y + 28, 'body', WHITE, 'right', strong=True)
    N = [k for k in ALL if hit(tile_name(k)) is not None]
    C = sorted((q for q in cities() if hit(q['name']) is not None), key=lambda q: (hit(q['name']) > 0, -max(q['years']), q['name'])); print(N, [(q['name'], q['country'], q['state'], max(q['years'])) for q in C])
    put(s, f"{many(len(N), 'country', 'countries')} · {many(len(C), 'city', 'cities')}", MARGIN, 124, 'caption', TEXT_2)
    y = 136
    for k in N: tile_bar(s, k, y, chevron='right'); y += 78
    y += 7; rh = 48
    for j, q in enumerate(C):
        k = KEY[q['country']]; m = y + rh / 2
        if j: hairline(s, MARGIN + 94, RIGHT, y)
        sticker(s, k, 64, m, 42); marked(s, q['name'], 110, m - 3); put(s, f"{STATE[q['state']] if q['state'] else tile_name(k)} · {max(q['years'])}", 110, m + 15.5, 'caption', TEXT_2)
        pr = tile(s, k, 294, m - 20, 58, 40, radius=RADIUS.tile); pin(s, *pr(q['lat'], q['lon']), 12.5); icon(s, 'caret-right', 376, m, 14, TEXT_2, weight='bold'); s.changed(); y += rh
    print('rows end', y)
    glass(s, MARGIN, 519, CONTENT_W, 50); plus_disc(s, 41, 544); w = put(s, 'Add “Ba…', 70, 550, 'body', WHITE, strong=True); put(s, '” as a new place', 71 + w, 550, 'body', WHITE, strong=True)      # in two, or the quote slides over the dots
    keyboard(s); save(s, OUT + '04-search.png')


if __name__ == '__main__': main()

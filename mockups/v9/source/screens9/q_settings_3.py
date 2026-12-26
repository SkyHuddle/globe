"""03 A moment after "Save a copy": what is in the file, its name, where it went."""
from q_settings_common import *
LINE = PAPER_LINE


def draw():
    s = page('Settings'); draw_settings(s); veil(s); x, w = 8, 386; h = 404; top = 849 - h; box = nav._sdf
    glass(s, x, top, w, h, RADIUS.sheet, sdf=lambda a, b, c, d, rt, rb: box(a, b, c, d, RADIUS.sheet, RADIUS.sheet_bottom)); L, Rr = 32, 370; s.c.drawPath(capsule(183, top + 7, 36, 5), paint(WHITE, .38)); s.changed()
    put(s, 'Saved to Files', L, top + 44, 'headline'); round_button(s, 'x', x + w - 12 - 22, top + 34)
    # a corner of the file itself, on paper: anyone can see that it is only a list
    y, ph = top + 80, 168; c = s.c; c.save(); c.clipPath(rrect(L, y, Rr - L, ph, RADIUS.tile), True); c.drawRect(skia.Rect.MakeXYWH(L, y, Rr - L, ph), paint(PAPER)); cols = (L + 14, L + 118, L + 180, Rr - 14); rh = 33
    c.drawRect(skia.Rect.MakeXYWH(L, y, Rr - L, rh), paint(PAPER_HEAD)); s.changed()
    for t, a, al in (('City', cols[0], 'left'), ('State', cols[1], 'left'), ('Country', cols[2], 'left'), ('Year', cols[3], 'right')): put(s, t, a, y + 22, 'caption', INK, al, strong=True)
    A_Z = {MT._ISO[k]: tile_name(k) for k in MT._ISO}
    rows = [(q['name'], q['state'] or '', A_Z[q['country']], max(q['years'])) for q in sorted(cities(), key=lambda q: q['name'])[:4]]; print(rows)      # the file's first lines: every city, A to Z
    for i, (a, st, b, n) in enumerate(rows):
        yy = y + rh * (i + 1); c.drawRect(skia.Rect.MakeXYWH(L, yy - .33, Rr - L, .67), paint(LINE)); s.changed(); put(s, a, cols[0], yy + 22, 'caption', INK); put(s, st, cols[1], yy + 22, 'caption', INK_2); put(s, b, cols[2], yy + 22, 'caption', INK_2); text(s, str(n), cols[3], yy + 22, color=INK_2, align='right', **TYPE['caption'])
    c.drawRect(skia.Rect.MakeXYWH(L, y + ph - 40, Rr - L, 40), paint(shader=linear(0, y + ph - 40, 0, y + ph, [T.rgba(PAPER, 0), PAPER]))); c.restore(); s.changed()
    put(s, 'My places.csv', L, y + ph + 33, 'row'); put(s, '19 countries · 23 states · 164 cities', L, y + ph + 56, 'caption', T.rgba(WHITE, .84))
    quiet = y + ph + 82; quiet_button(s, 'Show in Files', L, quiet, Rr - L); print('sheet', top, 'button ends', quiet + 50, 'bottom 849'); return s


if __name__ == '__main__': save(draw(), OUT + '03-save-a-copy.png')

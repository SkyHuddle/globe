"""8 Add a year: a small sheet over screen 5. The globe has turned to Costa Rica to help you remember."""
from w_year_wheel_common import *
CAM = dict(cx=603, cy=840, radius=3000, lat0=10.2, lon0=-84.2, roll_deg=0)
LOOSE = ['CRI', 'MAR', 'ITA']
X, Y, W, H = 8, 414, 386, 436      # ends at 850, clear of the home indicator
MONTHS = ['Any month', 'Jan', 'Feb', 'Mar', 'Apr', 'May']


def column(s, items, sel, cx, y, step, align='center'):
    for j in range(-2, 3):
        i = sel + j
        if not 0 <= i < len(items): continue
        year(s, items[i], cx, y + j * step + (7 if j else 9.3), 'row' if abs(j) else 'headline', INK if j == 0 else T.rgba(WHITE, {1: .80, 2: .56}[abs(j)]), align)


def main():
    s = Screen(); cs = [c for c in CITIES if c['country'] == 'CRI']; g, px = planet(CAM, LOOSE, []); s.blit(px, 0, 0); space(s)
    from kit.canvas import linear
    s.c.drawRect(skia.Rect.MakeWH(402, 196), paint(shader=linear(0, 126, 0, 196, [GROUND, T.rgba(GROUND, 0)], [0, 1]))); s.changed()
    pins(s, g, cs, gap=17, h=19, bottom=420)
    put(s, len(LOOSE), 201, 98, 'display', WHITE, 'center'); put(s, 'countries without a year', 201, 118, 'caption', T.rgba(WHITE, .86), 'center')
    box = nav._sdf; glass(s, X, Y, W, H, RADIUS.sheet, sdf=lambda a, b, w, h, rt, rb: box(a, b, w, h, RADIUS.sheet, RADIUS.sheet_bottom)); c = s.c
    put(s, 'When were you', INSET, Y + 44, 'headline'); put(s, 'in Costa Rica?', INSET, Y + 74, 'headline'); put(s, 'Moves from Sometime to 2025', INSET, Y + 100, 'caption', TEXT_2)
    my, step = Y + 228, 42                                                            # the picker: the chosen row is a band in the country's own colour
    c.drawPath(rrect(24, my - 24, 354, 48, RADIUS.tile), paint(COL['NA'])); s.changed()
    column(s, [str(v) for v in range(2010, 2027)], 15, 112, my, step); column(s, MONTHS, 1, 278, my, step)
    w = (354 - 12) / 2; by = Y + H - 24 - 50
    quiet_button(s, 'Not now', 24, by, w); primary_button(s, 'Save', 24 + w + 12, by, w); done(s, '08-add-a-year.png')
main()

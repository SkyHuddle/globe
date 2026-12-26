"""7b The same poster for the person in their first week, with no name set: three years, so three tall bands. The picture always keeps one shape; the bands share it."""
from y_year_wheel_7 import *


def main():
    s = Screen(); ground(s); c = s.c
    put(s, 'Your poster', MARGIN, 93.5, 'headline'); round_button(s, 'x', 364, 84)
    c.save(); c.clipPath(rrect(PX, PY, PW, PH, RADIUS.card), skia.ClipOp.kIntersect, True); c.drawRect(skia.Rect.MakeXYWH(PX, PY, PW, PH), paint(NIGHT)); s.changed()
    put(s, 'My years', INSET, PY + HEAD / 2 + 12, 'title'); rest = 44; h = (PH - HEAD - FOOT - rest - GAP * len(DATED)) / len(DATED); y = PY + HEAD
    for yr, k in DATED:
        c.drawRect(skia.Rect.MakeXYWH(PX, y, PW, h), paint(COL[CONT[k]])); s.changed(); year(s, yr, INSET, y + h / 2 + 15.7, 'display', INK); put(s, NAME[k], 370, y + h / 2 + 7.2, 'row', INK, 'right'); y += h + GAP
    c.drawRect(skia.Rect.MakeXYWH(PX, y, PW, rest), paint(0xFF2B2D35)); s.changed(); put(s, f'And {19 - len(DATED)} more countries', INSET, y + rest / 2 + 5.4, 'caption', WHITE, strong=True); y += rest
    counts_row(s, (19, 23, len(WEEK_CITIES)), y=y + 58)
    c.restore(); s.changed(); small_globe(s, 370 - GLOBE / 2, PY + HEAD / 2, GLOBE)
    w = (CONTENT_W - 12) / 2; quiet_button(s, 'Save image', MARGIN, 797, w); primary_button(s, 'Share', MARGIN + w + 12, 797, w, icon_name='export'); done(s, '07b-poster-first-week.png')
if __name__ == '__main__': main()

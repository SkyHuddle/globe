"""Pull a pin 7, Add date: a small sheet over the map. Year first, "Just the year" already chosen, a month only if you want one."""
from w_pull_a_pin_common import *
from w_pull_a_pin_4 import landed

TOP, UP = 406, 284                       # the sheet's top edge; how far the globe rides up so Australia stays in view above it
L, R, GAP = 32, 370, 6


def chip(s, words, x, y, w, on=False):
    """A choice, 44 high. Chosen: the new country's colour with ink words."""
    s.c.drawPath(capsule(x, y, w, HEIGHT.control), paint(PINK) if on else paint(WHITE, .11)); s.changed()
    put(s, words, x + w / 2, y + 27.4, 'caption', INK if on else WHITE, 'center', strong=on)


def main():
    a = landed().snapshot()[..., :3]; f = np.zeros_like(a); f[:] = (11, 12, 14); f[:2622 - UP * 3] = a[UP * 3:]
    s = Screen(); s.blit((f.astype(np.float32) * .86 + .5).astype(np.uint8)); s.changed(); scrim(s, 44, 150, .88, up=True)
    g = Globe(1206, 2622, **AUS_CAMERA); px, py = g.project(*SYDNEY)[:2]; pin(s, px / 3, py / 3 - UP, h=28)            # the new pin stays bright
    x, w = 8, 386; h = 866 - TOP; box = nav._sdf; glass(s, x, TOP, w, h, RADIUS.sheet, sdf=lambda X, Y, W, H, rt, rb: box(X, Y, W, H, RADIUS.sheet, RADIUS.sheet_bottom))
    y = TOP + 44; put(s, 'When were you', L, y, 'headline'); put(s, 'in Sydney?', L, y + 31, 'headline')
    y += 51; cw = (R - L - 3 * GAP) / 4
    for i, t in enumerate(('2026', '2025', '2024', '2023', '2022', '2021', '2020', 'Earlier')): chip(s, t, L + (cw + GAP) * (i % 4), y + (44 + GAP) * (i // 4), cw, i == 0)
    y += 2 * 44 + GAP + 20; put(s, 'Month, if you know it', L, y + 27.4, 'caption', TEXT_2); chip(s, 'Just the year', R - 134, y, 134, True); y += 44 + 10
    mw = (R - L - 5 * GAP) / 6
    for i, t in enumerate('Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()): chip(s, t, L + (mw + GAP) * (i % 6), y + (44 + GAP) * (i // 6), mw)
    y += 2 * 44 + GAP + 18; print('buttons', y, y + 50)
    quiet_button(s, 'Not now', L, y, 124); primary_button(s, 'Save', L + 134, y, R - L - 134); save(s, OUT + '07-add-date.png')


if __name__ == '__main__': main()

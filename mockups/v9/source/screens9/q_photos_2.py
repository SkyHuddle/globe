"""02 Before the system asks: our own short sheet. 06 Nothing found among the photos we were shown."""
from q_photos_art import *
import q_photos_1 as Q1


def under():
    """The Places screen the sheet came from (kept on disk, so that both sheets stand on the same picture)."""
    f = TMP + 'under_v9a.npy'
    if not os.path.exists(f): s = Q1.screen(); np.save(f, s.snapshot()[..., :3])
    s = Screen(); s.blit(np.load(f), 0, 0); s.changed(); return s


def line(s, y, ic, words): icon(s, ic, INSET + 12, y - 5.6, 22, WHITE, weight='bold'); s.changed(); put(s, words, INSET + 38, y, 'body')


def before():
    s = under(); top = 404; sheet(s, top); q = 112; ax, ay = 201 - 111, top + 36; round_button(s, 'x', 394 - 12 - 22, top + 34)
    asleep(s, 'tram', ax, ay, q)
    tx = ax + q - 18; tag(s, tx, ay + 16, 'Lisbon', lambda x, y: teardrop(s, x, y + 10.6, 6.6, COL['EU'], shade=0, ew=.9)); tag(s, tx, ay + 60, 'Sep 2019', lambda x, y: (icon(s, 'calendar-blank', x, y, 19, INK, weight='bold'), s.changed()))
    y = ay + q + 42; put(s, 'Just the place and date', INSET, y, 'headline'); y += 34
    for ic, t in (('map-pin', 'That is all we read from a photo'), ('lock-simple', 'Looking copies and uploads nothing'), ('hand-tap', 'Nothing is added until you say so')): line(s, y, ic, t); y += 31
    primary_button(s, 'Continue', INSET, 717, 338); quiet_button(s, 'Pick a few photos instead', INSET, 775, 338); print('last line', y - 31); finish(s, '02-before-asking.png')


def nothing():
    s = under(); top = 518; sheet(s, top); round_button(s, 'x', 394 - 12 - 22, top + 34); q = 84; ax = INSET; ay = top + 40
    for i, n in enumerate(('coffee', 'beach', 'wing')):
        x = ax + i * (q + 10); photo(s, n, x, ay, q, r=16); c = s.c; c.save(); c.translate(x + q - 12, ay + q + 10); c.drawCircle(0, -14, 19, paint(0xFF161D2C)); p = drop_path(9)
        c.translate(0, -1); c.drawPath(p, paint(WHITE, .85, stroke=1.8, dash=(3.4, 3.4))); c.restore(); s.changed()
    y = ay + q + 52; put(s, 'No places in these photos', INSET, y, 'headline'); put(s, 'None of the 12 photos you picked', INSET, y + 31, 'body', TEXT_2); put(s, 'has its place saved.', INSET, y + 54, 'body', TEXT_2)
    primary_button(s, 'Add by name', INSET, 775, 338); print('words end', y + 54); finish(s, '06-nothing-found.png')


if __name__ == '__main__': before(); nothing()

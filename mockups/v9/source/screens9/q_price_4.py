"""04 Settings with one more row, and 04b the same row before buying. The page is q_settings_common.draw_settings itself; only its last card grows by a row,
so whatever changes in Settings changes here too."""
import q_settings_common as S
from q_settings_common import *
OUT_P = '/mnt/project-files/mockups/v9/price/'; RH = 60


def settings(value):
    keep = S.card, S.row, S.put, S.icon; seen = []; low = [0]
    def card_(s, y, h, *a, **k): seen.append(y); keep[0](s, y, h + (RH if len(seen) == 2 else 0), *a, **k)
    def row_(s, y, h, ic, words, *a, **k):
        if words == 'About': keep[1](s, y, h, 'book-bookmark', 'The full passport', right=value); y += h; low[0] = RH
        keep[1](s, y, h, ic, words, *a, **k)
        if words == 'About': S.put, S.icon = (lambda s_, t, x, yy, *b, **q: keep[2](s_, t, x, yy + RH, *b, **q)), (lambda s_, i, x, yy, *b, **q: keep[3](s_, i, x, yy + RH, *b, **q))      # the line under the card moves down with it
    S.card, S.row = card_, row_
    try: s = page('Settings'); S.draw_settings(s)
    finally: S.card, S.row, S.put, S.icon = keep
    assert low[0]; return s


if __name__ == '__main__': save(settings('Unlocked'), OUT_P + '04-in-settings.png'); save(settings('See extras'), OUT_P + '04b-in-settings-before.png')

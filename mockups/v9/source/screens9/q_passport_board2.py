"""The passport board with 06 and 07 (board() is q_share_board.py's): python3 q_passport_board2.py"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import numpy as np
from PIL import Image
from kit.canvas import Screen
from kit.text import text, measure
P = '/mnt/project-files/mockups/v9/'; INK, BG, T2 = 0xFFFFFFFF, 0xFF24252B, 0xFFC4C5CC
def fit(f, h): a = Image.open(f).convert('RGB'); return a.resize((round(a.width * h / a.height), h), Image.LANCZOS)
def board(out, title, sub, rows, gap=48, m=60):
    I = [[(fit(P + f, h), a, b) for f, a, b in r] for h, r in rows]; W = max(sum(i[0].width for i in r) + gap * (len(r) - 1) for r in I) + 2 * m; H = 190 + sum(r[0][0].height + 120 for r in I) + 10
    s = Screen(W / 2, H / 2, 2, bg=BG); text(s, title, m / 2, 46, size=28, width='semiexpanded', weight='bold', color=INK); text(s, sub, m / 2, 70, size=15, width='normal', weight='medium', color=T2); y = 170
    for r in I:
        x = m
        for a, n, d in r:
            s.blit(np.asarray(a), x / 2, y / 2); w = a.width / 2
            text(s, n, x / 2, (y + a.height) / 2 + 21, size=14, width='semiexpanded', weight='bold', color=INK); z = min(12.5, 12.5 * w / measure(d, size=12.5, width='normal', weight='medium'))
            if z < 11: print('too long:', d, round(z, 1))
            text(s, d, x / 2, (y + a.height) / 2 + 38, size=max(z, 11), width='normal', weight='medium', color=T2); x += a.width + gap
        y += r[0][0].height + 120
    s.changed(); print(s.save(out), W, H)
board(P + 'passport/00-passport-board.png', 'The passport', 'Sample data. The top row is the book at rest. The bottom row: the last page, and the book while a new country\u2019s sticker waits.', (
    (1160, (('passport/01-cover.png', '01 Cover', 'Foil on cobalt. No stickers here'), ('passport/02-overview.png', '02 Overview', '19 leads; your countries are pieces of vinyl'), ('passport/03-countries.png', '03 Countries', 'A folded corner: this one has a photo'), ('passport/04-turned-over.png', '04 Turned over', 'Your one photo from Portugal behind it'))),
    (1160, (('passport/05-united-states.png', '05 United States', '23 state stickers, four regions counted'), ('passport/06-a-country-is-waiting.png', '06 A country is waiting', 'Already 20; its place is kept, dashed'), ('passport/07-overview-while-it-waits.png', '07 Overview while it waits', 'Counts have moved; Australia is dashed')))))

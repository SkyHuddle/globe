"""python3 q_stick_it_in_board.py (board() is q_share_board.py's)"""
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
S = 'stick-it-in/'
board(P + S + '00-stick-it-in-board.png', 'Stick it in yourself', 'Sample data. A new country counts at once; its sticker waits until you peel it off the paper and press it in.', (
    (1160, ((S + '00-a-sticker-is-waiting.png', '0 A sticker is waiting', 'It looks out of the closed passport'), (S + '01-it-arrives.png', '1 It arrives', 'One corner is already up. Pull it'), (S + '02-in-your-hand.png', '2 In your hand', 'It rises and bends; its place lights up'), (S + '03-stuck.png', '3 Stuck', 'The page gives, one ripple runs out'), (S + '04-move-it-later.png', '4 Move it later', 'Hold any sticker to lift it again'))),
    (1160, ((S + '05a-day-one.png', '5a Day one', 'Your home country is yours to stick in'), (S + '05b-more-than-twenty.png', '5b More than 20', 'The page scrolls. 32 is a made-up number'), (S + '06-three-waiting.png', '6 Three waiting', 'One paper, three places, one button'), (S + '07-plain-sticker.png', '7 No drawing yet', 'New Zealand and Ireland, plain stickers')))))

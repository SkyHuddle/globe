"""The board: every screen of the photo-behind-a-sticker feature, in the order it happens."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import numpy as np
from PIL import Image
from kit.canvas import Screen
from kit.text import text, measure
P = '/mnt/project-files/mockups/v9/sticker-photo/'; INK, BG, T2 = 0xFFFFFFFF, 0xFF24252B, 0xFFC4C5CC; h, gap, m = 1100, 44, 60
R = ((('01-no-photo-yet', '01 No photo yet', 'Turned over: backing paper, one invitation'), ('02-pick', '02 Pick', 'The phone\u2019s own picker, drawn plainly'), ('03-place-it', '03 Place it', 'What is dimmed gets cut away'), ('04-with-photo', '04 With your photo', 'Your photo, cut to the sticker\u2019s outline'), ('05-turning', '05 The turn', 'It comes over like a page')),
     (('06-menu', '06 Hold a sticker', 'It has a photo: change or remove it'), ('07-wall-hint', '07 The wall', 'Later: five hold a photo, five folds'), ('08-share-both', '08 Share both sides', 'A picture to post, 1080 x 1920'), ('08b-share-both-story', '08b For a story', 'Clear of the story app\u2019s controls'), ('04b-japan', '04b The same, for Japan', 'Its own stand-in: a path of red gates')))
def fit(f): a = Image.open(P + f + '.png').convert('RGB'); return a.resize((round(a.width * h / a.height), h), Image.LANCZOS)
I = [[(fit(f), a, b) for f, a, b in r] for r in R]; W = max(sum(i[0].width for i in r) + gap * (len(r) - 1) for r in I) + 2 * m; H = 170 + len(I) * (h + 110) + 10; s = Screen(W / 2, H / 2, 2, bg=BG)
text(s, 'One photo behind each sticker', m / 2, 44, size=28, width='semiexpanded', weight='bold', color=INK); text(s, 'Sample data; the photos are computer-made stand-ins.', m / 2, 67, size=15, width='normal', weight='medium', color=T2); y = 160
for r in I:
    x = m
    for a, n, d in r:
        s.blit(np.asarray(a), x / 2, y / 2); w = a.width / 2; text(s, n, x / 2, (y + h) / 2 + 21, size=14, width='semiexpanded', weight='bold', color=INK); text(s, d, x / 2, (y + h) / 2 + 38, size=12, width='normal', weight='medium', color=T2); x += a.width + gap
        if measure(d, size=12, width='normal', weight='medium') > w: print('too long:', d)
    y += h + 110
s.changed(); print(s.save(P + '00-sticker-photo-board.png'), W, H)

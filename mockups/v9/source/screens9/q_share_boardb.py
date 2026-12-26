"""Board: q_share_boardb.py share. As q_share_board.py; the picture for three countries is now called that (our first-week person already has 19)."""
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
if sys.argv[1] == 'share':
    board(P + 'share/00-share-board.png', 'Share: your stickers as one picture', 'Sample data. The pictures carry no buttons; the screens show where they come from.', (
        (960, (('share/picture-all-time.png', 'All time', '19 stickers, one number, one colour'), ('share/picture-2026.png', '2026', 'Every country visited that year, new or not'), ('share/picture-2025.png', '2025', 'First-time countries carry a “New” tag'), ('share/picture-first-week.png', 'Three countries', 'Someone with only three stickers still fills it'), ('share/picture-years.png', 'Years', 'The second design: nothing but colour'))),
        (700, (('share/story-all-time.png', 'For a story', 'Clear of the app’s own controls'), ('share/story-2026.png', '2026, for a story', 'Same picture, drawn in'), ('share/story-2025.png', '2025, for a story', 'Same picture, drawn in'), ('share/story-first-week.png', 'Three, for a story', 'Same picture, drawn in'), ('share/story-years.png', 'Years, for a story', 'Same picture, drawn in'))),
        (1176, (('share/01-share-from-passport.png', '01 Share from the passport', 'Swipe for the second design'), ('share/02-share-2026.png', '02 This year', 'Same screen, 2026 chosen'), ('share/03-share-sticker.png', '03 Hold a sticker', 'Share, turn over, add a photo'), ('share/picture-one-sticker.png', 'One sticker', 'Clear background, on your own (stand-in) photo')))))

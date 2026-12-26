"""Board for the year wheel, BEST round. As q_year_wheel_board.py; 7b is named for what it is."""
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v9/year-wheel/'; F = '/usr/share/fonts/opentype/inter/'
A = (('01-opening.png', '1  Opening', 'Ball rises, wheel comes up under it'), ('02-first-year.png', '2  The first year', 'Turned back: the ball spins and empties'), ('03-a-year-filling.png', '3  A year filling in', 'Brazil pours in from Rio'),
     ('04-today.png', '4  Today', 'The year at rest, one thing to do'), ('07-share-this-year.png', '7  Share 2026', 'The one share screen, from here'), ('07b-share-first-week.png', '7b  Three countries', 'Another person: only three so far'), ('06-closing.png', '6  Closed', 'The home screen, byte for byte'))
B = (('05b-empty.png', '5b  No years at all', '19 beads wait on one soft wedge'), ('05-no-year-yet.png', '5  The first week', 'Three dated, sixteen waiting'), ('08-add-a-year.png', '8  Add a year', 'One place: the shared sheet'), ('08b-skip.png', '8b  Add years', 'One after another: Skip or Stop'))
W, G, M = 410, 26, 54; H = round(W * 2622 / 1206); BW = 2 * M + 7 * W + 6 * G; b = Image.new('RGB', (BW, 2 * M + 2 * (H + 120) + 10), '#1C1C1E'); d = ImageDraw.Draw(b); f1, f2 = ImageFont.truetype(F + 'InterDisplay-SemiBold.otf', 30), ImageFont.truetype(F + 'Inter-Regular.otf', 21)
k = Image.new('L', (W * 3, H * 3), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, W * 3 - 1, H * 3 - 1), 62 * 3, fill=255); k = k.resize((W, H), Image.LANCZOS)
def label(x, y, a, t, w): assert d.textlength(t, f2) < w, t; d.text((x + 4, y + 20), a, font=f1, fill='#F4F4F2'); d.text((x + 4, y + 62), t, font=f2, fill='#A8A8AE')
for r, L in enumerate((A, B)):
    y = M + r * (H + 130)
    for i, (f, a, t) in enumerate(L): x = M + i * (W + G); b.paste(Image.open(D + f).convert('RGB').resize((W, H), Image.LANCZOS), (x, y), k); label(x, y + H, a, t, W + 20)
x = M + 4 * (W + G); w = 3 * W + 2 * G; im = Image.open(D + '09-clip.png').convert('RGB'); h = round(w * im.height / im.width); y = M + H + 130; b.paste(im.resize((w, h), Image.LANCZOS), (x, y + (H - h) // 2)); label(x, y + (H - h) // 2 + h, '9  Later: the wheel as a clip', 'An idea, not part of the first version', w)
b.save(D + '00-year-wheel-board.png'); print(b.size)

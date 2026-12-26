"""Board for the year wheel flow."""
from PIL import Image, ImageDraw, ImageFont
OUT = '/mnt/project-files/mockups/v7/year-wheel/'; I = '/usr/share/fonts/opentype/inter/'; W, H, G, M = 603, 1311, 60, 80
ROWS = (('01-opening.png', '1  Opening', 'The wheel rises in front of the bar and pushes it down.'),
        ('02-first-year.png', '2  The first year', 'Turn to 2014, or press play and it starts there.'),
        ('03-a-year-filling.png', '3  A year filling in', 'Germany colours in from Berlin; Greece is next.'),
        ('04-today.png', '4  Today', 'The whole globe, one line, one button. Arrow: again.'),
        ('05-sometime.png', '5  No year yet', 'Countries without a year wait in their own wedge.'),
        ('06-closing.png', '6  Closing', 'The x: the wheel sinks away, bar and plus are back.'),
        ('07-poster.png', '7  The poster', 'Every year a band, a line for each new country.'),
        ('08-add-a-year.png', '8  Add a year', 'Save: Costa Rica leaves Sometime and joins 2025.'))
n = len(ROWS); b = Image.new('RGB', (M * 2 + W * n + G * (n - 1), M + H + 150), '#1C1C1E'); d = ImageDraw.Draw(b)
f1, f2 = ImageFont.truetype(I + 'Inter-SemiBold.otf', 32), ImageFont.truetype(I + 'Inter-Regular.otf', 23)
mask = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), 82 * 4, fill=255); mask = mask.resize((W, H), Image.LANCZOS)
for i, (f, a, t) in enumerate(ROWS):
    x = M + i * (W + G); b.paste(Image.open(OUT + f).convert('RGB').resize((W, H), Image.LANCZOS), (x, M), mask); assert d.textlength(t, f2) < W + G - 20, t
    d.text((x + 6, M + H + 30), a, font=f1, fill='#F2F2F4'); d.text((x + 6, M + H + 78), t, font=f2, fill='#A6A6AC')
b.save(OUT + '00-year-wheel-board.png')

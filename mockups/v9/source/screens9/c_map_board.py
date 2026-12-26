"""Board for the three map concepts."""
from c_map_common import *
from PIL import Image, ImageDraw, ImageFont
I = '/usr/share/fonts/opentype/inter/'; W, H, G, M = 603, 1311, 70, 80
ROWS = (('01-year-wheel.png', '1  Year wheel', 'Spin the wheel and the globe fills in, year by year.'),
        ('02-list-turns-globe.png', '2  The list turns the globe', 'Scroll your places and the Earth spins to each one.'),
        ('03-flip-to-poster.png', '3  Flip to the poster', 'One tap lays the whole world flat, ready to share.'))
b = Image.new('RGB', (M * 2 + W * 3 + G * 2, M + H + 150), '#1C1C1E'); d = ImageDraw.Draw(b)
f1, f2 = ImageFont.truetype(I + 'Inter-SemiBold.otf', 32), ImageFont.truetype(I + 'Inter-Regular.otf', 23)
mask = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), 66 * 4, fill=255); mask = mask.resize((W, H), Image.LANCZOS)
for i, (f, a, t) in enumerate(ROWS):
    x = M + i * (W + G); b.paste(Image.open(OUT + f).convert('RGB').resize((W, H), Image.LANCZOS), (x, M), mask)
    print(d.textlength(t, f2)); d.text((x + 6, M + H + 30), a, font=f1, fill='#F2F2F4'); d.text((x + 6, M + H + 78), t, font=f2, fill='#A6A6AC')
b.save(OUT + '00-map-board.png')

"""Map tab, v9: the board. v7's home and today's home side by side (on purpose), then the other screens."""
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v9/map-tab/'; V7 = '/mnt/project-files/mockups/v7/map-tab/'; F = '/usr/share/fonts/opentype/inter/'
S = [('01b-touched.png', '1b  Pinched in', 'The numbers split into places'), ('01c-tap-a-number.png', '1c  Tap a number', 'It says what it counts'), ('02-country.png', '2  Tap a country', 'It lifts; the rest keeps its colour'),
     ('03-add.png', '3  Add a place', 'Type a few letters'), ('03b-add-stays-open.png', '3b  And the next', 'The sheet stays open'),
     ('04-count.png', '4  Tap a count', 'Its states light up; opens the page'), ('05-sticker-waiting.png', '5  A sticker waits', 'The 20th country has landed'),
     ('06-empty.png', '6  Nothing yet', 'The same ball, waiting'), ('07-zoom-country.png', '7  Zoomed in', 'Spain is yours too, but quieter'), ('08-your-year.png', '8  December', 'One quiet message')]
B = Image.new('RGB', (3190, 1690), '#1C1C1E'); d = ImageDraw.Draw(B); f = lambda n, z: ImageFont.truetype(F + n, z)
def phone(path, x, y, w):
    h = round(w * 2622 / 1206); im = Image.open(path).convert('RGB').resize((w, h), Image.LANCZOS); k = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), round(w * .13) * 3, fill=255)
    B.paste(im, (x, y), k.resize((w, h), Image.LANCZOS)); return y + h
def label(x, y, a, b, z, zz, w):
    fa, fb = f('InterDisplay-SemiBold.otf', z), f('Inter-Regular.otf', zz); assert max(d.textlength(a, font=fa), d.textlength(b, font=fb)) <= w, b
    d.text((x + 4, y), a, font=fa, fill='#F4F4F2'); d.text((x + 4, y + z * 1.4), b, font=fb, fill='#A2A2A8')
for i, (p, a, b) in enumerate([(V7 + '01-home.png', 'Before (v7)', 'Cropped, tilted, even light, about thirty markers'), (D + '01-home.png', '1  Home, now', 'The whole ball, lit from one side, seven markers')]):
    x = 60 + i * 690; y = phone(p, x, 60, 650); label(x, y + 26, a, b, 36, 27, 650)
for i, (p, a, b) in enumerate(S):
    x = 1500 + (i % 5) * 332; y0 = 60 + (i // 5) * 800; y = phone(D + p, x, y0, 304); label(x, y + 16, a, b, 25, 18, 304)
B.save(D + '00-map-tab-board.png'); print(B.size)

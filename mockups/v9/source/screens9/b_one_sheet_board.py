"""One sheet: the five screens side by side."""
from PIL import Image, ImageDraw, ImageFont
import sys, os
D = '/mnt/project-files/mockups/v5/one-sheet/'; F = '/usr/share/fonts/opentype/inter/'
S = [('01-home.png', '1  Home', 'The globe is the app. One sheet rests low'), ('02-places-half.png', '2  Pull up', 'Places slides up; the globe steps back whole'),
     ('03-country-from-globe.png', '3  Tap a country', 'It lifts on the globe and opens in the sheet'), ('04-add-by-typing.png', '4  Plus', 'Same sheet, new content. Never a second one'),
     ('05-passport-rising.png', '5  Passport', 'The booklet grows out of its button')]
w, h, m, g, top = 603, 1311, 70, 54, 70
B = Image.new('RGB', (2 * m + 5 * w + 4 * g, top + h + 150), '#1C1C1E'); d = ImageDraw.Draw(B)
A, C = ImageFont.truetype(F + 'InterDisplay-SemiBold.otf', 34), ImageFont.truetype(F + 'Inter-Regular.otf', 25)
for i, (f, t, u) in enumerate(S):
    im = Image.open(D + f).convert('RGB').resize((w, h), Image.LANCZOS); k = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), 78 * 3, fill=255); k = k.resize((w, h), Image.LANCZOS)
    x = m + i * (w + g); B.paste(im, (x, top), k); d.text((x + 6, top + h + 28), t, font=A, fill='#F4F4F2'); d.text((x + 6, top + h + 76), u, font=C, fill='#9A9AA0')
    assert d.textlength(u, font=C) < w, u
B.save(D + '00-one-sheet-board.png'); print(B.size)

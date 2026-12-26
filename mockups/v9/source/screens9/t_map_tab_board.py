"""Map tab: the five screens side by side."""
from PIL import Image, ImageDraw, ImageFont
import sys, os
D = '/mnt/project-files/mockups/v6/map-tab/'; F = '/usr/share/fonts/opentype/inter/'
S = [('01-home.png', '1  Home', 'Map is home. The bar and plus sit on open sea'), ('02-country.png', '2  Tap a country', 'It lifts; a short card floats above the bar'),
     ('03-add.png', '3  Tap the plus', 'Type a place. The bar is covered, then returns'), ('04-count.png', '4  Tap a count', '“23 states” slides you to the Passport tab'),
     ('05-sticker-waiting.png', '5  A sticker waits', 'New country: a pink dot on Passport')]
w, h, m, g, top = 603, 1311, 70, 54, 70
B = Image.new('RGB', (2 * m + 5 * w + 4 * g, top + h + 150), '#1C1C1E'); d = ImageDraw.Draw(B)
A, C = ImageFont.truetype(F + 'InterDisplay-SemiBold.otf', 34), ImageFont.truetype(F + 'Inter-Regular.otf', 25)
for i, (f, t, u) in enumerate(S):
    im = Image.open(D + f).convert('RGB').resize((w, h), Image.LANCZOS); k = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), 78 * 3, fill=255); k = k.resize((w, h), Image.LANCZOS)
    x = m + i * (w + g); B.paste(im, (x, top), k); d.text((x + 6, top + h + 28), t, font=A, fill='#F4F4F2'); d.text((x + 6, top + h + 76), u, font=C, fill='#9A9AA0')
    assert d.textlength(u, font=C) < w, u
B.save(D + '00-map-tab-board.png'); print(B.size)

"""Map tab: the eight screens side by side, one file per screen."""
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v7/map-tab/'; F = '/usr/share/fonts/opentype/inter/'
S = [('01-home.png', '1  Home', 'The globe, three counts, three tabs, one plus'), ('02-country.png', '2  Tap a country', 'It rises to the middle, its card just below'),
     ('03-add.png', '3  Tap the plus', 'A plus adds. A place you have says so'), ('03b-add-stays-open.png', '3b  Lisle is in', 'The sheet stays open for the next place'),
     ('04-count.png', '4  Tap a count', 'Countries, states: Passport. Cities: Places'), ('05-sticker-waiting.png', '5  A sticker waits', 'The same moment as Pull a pin, screen 4'),
     ('06-empty.png', '6  Nothing yet', 'Pick countries, or start with one place'), ('07-zoom-country.png', '7  Zoomed in', 'The same map, closer. Left button: globe')]
w, h, m, g, top = 603, 1311, 70, 54, 70; N = len(S)
B = Image.new('RGB', (2 * m + N * w + (N - 1) * g, top + h + 150), '#1C1C1E'); d = ImageDraw.Draw(B)
A, C = ImageFont.truetype(F + 'InterDisplay-SemiBold.otf', 34), ImageFont.truetype(F + 'Inter-Regular.otf', 25)
for i, (f, t, u) in enumerate(S):
    im = Image.open(D + f).convert('RGB'); assert im.size == (1206, 2622); im = im.resize((w, h), Image.LANCZOS); k = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), 78 * 3, fill=255); k = k.resize((w, h), Image.LANCZOS)
    x = m + i * (w + g); B.paste(im, (x, top), k); d.text((x + 6, top + h + 28), t, font=A, fill='#F4F4F2'); d.text((x + 6, top + h + 76), u, font=C, fill='#9A9AA0'); assert d.textlength(u, font=C) < w, u
B.save(D + '00-map-tab-board.png'); print(B.size)

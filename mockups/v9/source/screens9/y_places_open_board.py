"""Places tab, an opened country: the seven screens side by side."""
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v7/places-tab/'; F = '/usr/share/fonts/opentype/inter/'
S = [('02-country-open.png', '2  A country, opened', 'The bar stays put; its cities unfold below'), ('11-country-menu.png', '11  Its “…” menu', 'Remove country: last, apart, in red'), ('03-united-states.png', '3  The United States', 'All 50 on the map, then your 23'),
     ('08-state-open.png', '8  A state, unfolded', 'California and its cities in one box'), ('09-remove-a-place.png', '9  Swipe a city left', 'One strip, two actions; the rest steps back'), ('09b-removed.png', '9b  Removed', 'Undo. The last city never takes the country'), ('10-place-sheet.png', '10  Tap a city', 'The date row opens the one date sheet')]
w, h, m, g, top = 603, 1311, 70, 54, 70; n = len(S)
B = Image.new('RGB', (2 * m + n * w + (n - 1) * g, top + h + 150), '#1C1C1E'); d = ImageDraw.Draw(B)
A, C = ImageFont.truetype(F + 'InterDisplay-SemiBold.otf', 34), ImageFont.truetype(F + 'Inter-Regular.otf', 25)
for i, (f, t, u) in enumerate(S):
    im = Image.open(D + f).convert('RGB').resize((w, h), Image.LANCZOS); k = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), 78 * 3, fill=255); k = k.resize((w, h), Image.LANCZOS)
    x = m + i * (w + g); B.paste(im, (x, top), k); d.text((x + 6, top + h + 28), t, font=A, fill='#F4F4F2'); d.text((x + 6, top + h + 76), u, font=C, fill='#9A9AA0')
    assert d.textlength(u, font=C) < w, u
B.save(D + '00-places-open-board.png'); print(B.size)

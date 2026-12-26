"""Board of the three Places concepts.  python3 /home/user/v2/screens9/c_places_board.py"""
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v4/places/'
S = [('01-country-stack', '1 Country stack', 'Tap a bar and that country opens in place.'),
     ('02-year-dial', '2 Year dial', 'Drag the dial to roll through your years.'),
     ('03-big-index', '3 Big index', 'Every city, A to Z, in its continent’s colour.')]
W, H, R, GAP, E = 660, 1435, 82, 60, 72; I = '/usr/share/fonts/opentype/inter/'
im = Image.new('RGB', (2 * E + 3 * W + 2 * GAP, E + H + 170), (0x1C, 0x1C, 0x1E)); d = ImageDraw.Draw(im)
m = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), R * 4, fill=255); m = m.resize((W, H), Image.LANCZOS)
f, g = ImageFont.truetype(I + 'Inter-SemiBold.otf', 36), ImageFont.truetype(I + 'Inter-Regular.otf', 28)
for i, (n, t, c) in enumerate(S):
    x = E + i * (W + GAP); im.paste(Image.open(D + n + '.png').convert('RGB').resize((W, H), Image.LANCZOS), (x, E), m)
    assert g.getlength(c) <= W, c
    d.text((x + 4, E + H + 58), t, font=f, fill=(0xF4, 0xF4, 0xF6), anchor='ls'); d.text((x + 4, E + H + 102), c, font=g, fill=(0xA6, 0xA6, 0xAE), anchor='ls')
im.save(D + '00-places-board.png', optimize=True); print(im.size)

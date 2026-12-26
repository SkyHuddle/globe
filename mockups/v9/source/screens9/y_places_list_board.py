"""Board of the Places list screens.  python3 y_places_list_board.py"""
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v7/places-tab/'
S = [('01-stack', '1 The list', 'Latest visit first, in blocks by year.'), ('12-no-date-yet', '12 In the first week', 'Not the 164-city sample: 16 still to date.'),
     ('05-by-continent', '5 By continent', 'Each name wears its land’s colour.'), ('06-order-menu', '6 The order menu', 'Three orders, a tick on the current one.'),
     ('04-search', '4 Searching', 'A country as a tile, cities as rows.'), ('07-one-country', '7 One country, one city', 'The same opened card, one invitation.')]
W, H, R, GAP, E = 660, 1435, 82, 60, 72; I = '/usr/share/fonts/opentype/inter/'; N = len(S)
im = Image.new('RGB', (2 * E + N * W + (N - 1) * GAP, E + H + 170), (0x1C, 0x1C, 0x1E)); d = ImageDraw.Draw(im)
m = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), R * 4, fill=255); m = m.resize((W, H), Image.LANCZOS)
f, g = ImageFont.truetype(I + 'Inter-SemiBold.otf', 40), ImageFont.truetype(I + 'Inter-Regular.otf', 33)
for i, (n, t, c) in enumerate(S):
    x = E + i * (W + GAP); im.paste(Image.open(D + n + '.png').convert('RGB').resize((W, H), Image.LANCZOS), (x, E), m); assert g.getlength(c) <= W, c
    d.text((x + 4, E + H + 60), t, font=f, fill=(0xF4, 0xF4, 0xF6), anchor='ls'); d.text((x + 4, E + H + 110), c, font=g, fill=(0xA6, 0xA6, 0xAE), anchor='ls')
im.save(D + '00-places-list-board.png', optimize=True); print(im.size)

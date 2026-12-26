"""Board of the Country stack flow.  python3 b_country_stack_board.py"""
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v5/country-stack/'
S = [('01-stack', '1 The stack', 'Every country a bar, latest trip first.'), ('02-country-open', '2 A country, opened', 'Tap a bar and it grows where it is.'),
     ('03-united-states', '3 The United States', 'Too many cities, so it lists states.'), ('04-search', '4 Searching', 'Type two letters. Not there? Add it.'),
     ('05-by-continent', '5 By continent', 'One block per continent, named.')]
W, H, R, GAP, E = 660, 1435, 82, 60, 72; I = '/usr/share/fonts/opentype/inter/'; N = len(S)
im = Image.new('RGB', (2 * E + N * W + (N - 1) * GAP, E + H + 170), (0x1C, 0x1C, 0x1E)); d = ImageDraw.Draw(im)
m = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), R * 4, fill=255); m = m.resize((W, H), Image.LANCZOS)
f, g = ImageFont.truetype(I + 'Inter-SemiBold.otf', 40), ImageFont.truetype(I + 'Inter-Regular.otf', 33)
for i, (n, t, c) in enumerate(S):
    x = E + i * (W + GAP); im.paste(Image.open(D + n + '.png').convert('RGB').resize((W, H), Image.LANCZOS), (x, E), m); assert g.getlength(c) <= W, c
    d.text((x + 4, E + H + 60), t, font=f, fill=(0xF4, 0xF4, 0xF6), anchor='ls'); d.text((x + 4, E + H + 110), c, font=g, fill=(0xA6, 0xA6, 0xAE), anchor='ls')
im.save(D + '00-country-stack-board.png', optimize=True); print(im.size)

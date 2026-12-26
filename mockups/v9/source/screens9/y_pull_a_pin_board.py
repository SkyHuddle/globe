"""Pull a pin, v7: the board of eleven, six and five."""
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v7/pull-a-pin/'; F = '/usr/share/fonts/opentype/inter/'
S = [('01-lift-off', '1  Lift-off', 'The plus comes free and becomes a pin'), ('02-over-the-map', '2  Over the map', 'Outlined, not yet yours; loupe on the coast'),
     ('02b-turn-the-globe', '2b  Far away', 'Hold at the edge and the globe turns'), ('03-let-go', '3  Let go', 'Saved and counted at once; pink runs out'),
     ('04-new-country', '4  A new country', '20 countries; a sticker waits in the passport'), ('05-one-more-city', '5  Just one more city', 'Mexico is already yours: one small ring'),
     ('06-tap-route', '6  The tap route', 'No drag: the globe moves under a fixed pin'), ('07-add-date', '7  Add date', 'Opens with nothing chosen; Save waits'),
     ('07b-add-date-picked', '7b  A year is picked', 'Months appear; “Just the year” is enough'), ('08-dropped-on-the-sea', '8  Dropped on the sea', 'Nothing there, so the pin springs back'),
     ('08b-near-miss', '8b  A near miss', 'A small island close by is offered')]
W, H = 804, 1748; G = 72; Y = 80; R = H + 230; b = Image.new('RGB', (G + 6 * (W + G), Y + 2 * R - 20), '#1C1C1E'); d = ImageDraw.Draw(b)
f = ImageFont.truetype(F + 'Inter-SemiBold.otf', 42); q = ImageFont.truetype(F + 'Inter-Regular.otf', 32); m = Image.new('L', (W * 2, H * 2), 0)
ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 2 - 1, H * 2 - 1), 220, fill=255); m = m.resize((W, H), Image.LANCZOS)
for i, (n, a, c) in enumerate(S):
    x = G + i % 6 * (W + G); y = Y + i // 6 * R; im = Image.open(D + n + '.png'); assert im.size == (1206, 2622); b.paste(im.convert('RGB').resize((W, H), Image.LANCZOS), (x, y), m)
    d.text((x + 8, y + H + 36), a, font=f, fill='#F5F5F7'); d.text((x + 8, y + H + 96), c, font=q, fill='#A6A6AD'); assert d.textlength(c, font=q) < W - 8, c
b.save(D + '00-pull-a-pin-board.png')

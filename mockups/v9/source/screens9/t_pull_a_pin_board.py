"""Pull a pin, the board of five."""
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v6/pull-a-pin/'; F = '/usr/share/fonts/opentype/inter/'
S = [('01-lift-off', '1  Lift-off', 'Pull the plus off its place; it becomes a pin'), ('02-over-the-map', '2  Over the map', 'The bar slides away; the loupe shows the coast'),
     ('03-let-go', '3  Let go', 'Pink runs out from Sydney to the borders'), ('04-new-country', '4  A new country', 'A pink dot: a sticker waits in the passport'),
     ('05-one-more-city', '5  Just one more city', 'Mexico is already yours: one ring, one count')]
W, H = 804, 1748; G = 72; Y = 80; b = Image.new('RGB', (G + len(S) * (W + G), Y + H + 190), '#1C1C1E'); d = ImageDraw.Draw(b)
f = ImageFont.truetype(F + 'Inter-SemiBold.otf', 42); q = ImageFont.truetype(F + 'Inter-Regular.otf', 32); m = Image.new('L', (W * 2, H * 2), 0)
ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 2 - 1, H * 2 - 1), 220, fill=255); m = m.resize((W, H), Image.LANCZOS)
for i, (n, a, c) in enumerate(S):
    x = G + i * (W + G); b.paste(Image.open(D + n + '.png').convert('RGB').resize((W, H), Image.LANCZOS), (x, Y), m)
    d.text((x + 8, Y + H + 36), a, font=f, fill='#F5F5F7'); d.text((x + 8, Y + H + 96), c, font=q, fill='#A6A6AD'); assert d.textlength(c, font=q) < W - 8, (c, d.textlength(c, font=q))
b.save(D + '00-pull-a-pin-board.png')

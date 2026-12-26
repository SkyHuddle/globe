"""Pull a pin, v9: the board, in story order. Six and five. The small tag is the file's number."""
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v9/pull-a-pin/'; F = '/usr/share/fonts/opentype/inter/'
S = [('01-lift-off', 'Lift-off', 'The plus comes free and is a pin'), ('02b-turn-the-globe', 'On the way', 'Hold at the edge: it turns and grows'), ('02-over-the-map', 'Over the map', 'Outlined, not yet yours'),
     ('03-let-go', 'Let go', 'A wave runs out, pink comes behind it'), ('04-new-country', 'A new country', '20 countries, and a sticker waits'), ('05-one-more-city', 'Just one more city', 'Mexico is yours already: a small ring'),
     ('06-tap-route', 'Without dragging', 'The globe moves under a still pin'), ('07-add-date', 'Add date', 'Nothing is chosen for you'), ('07b-add-date-picked', 'A year is picked', '“Just the year” is enough'),
     ('08-dropped-on-the-sea', 'Dropped on the sea', 'Nothing there: the pin goes home'), ('08b-near-miss', 'A near miss', 'An island close by is offered')]
W = 440; H = round(W * 2622 / 1206); X = 50; R = H + 160; B = Image.new('RGB', (X + 6 * (W + X), 50 + 2 * R), '#1C1C1E'); d = ImageDraw.Draw(B)
f = lambda n, z: ImageFont.truetype(F + n, z); a, b, t = f('InterDisplay-SemiBold.otf', 30), f('Inter-Regular.otf', 22), f('Inter-Medium.otf', 20)
k = Image.new('L', (W * 3, H * 3), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, W * 3 - 1, H * 3 - 1), 57 * 3, fill=255); k = k.resize((W, H), Image.LANCZOS)
for i, (n, h, c) in enumerate(S):
    x, y = X + i % 6 * (W + X), 50 + i // 6 * R; im = Image.open(D + n + '.png').convert('RGB'); assert im.size == (1206, 2622); B.paste(im.resize((W, H), Image.LANCZOS), (x, y), k)
    d.text((x + 6, y + H + 22), h, font=a, fill='#F4F4F2'); d.text((x + 6, y + H + 64), c, font=b, fill='#A2A2A8'); assert d.textlength(c, font=b) < W - 10, c
    d.text((x + W - 8, y + H + 30), n.split('-')[0], font=t, fill='#7C7C84', anchor='ra')
B.save(D + '00-pull-a-pin-board.png'); print(B.size)

"""Board of the first launch, v9, in the order a person meets the screens."""
from PIL import Image, ImageDraw, ImageFont
M = '/mnt/project-files/mockups/v9/'; D = M + 'first-launch/'; F = '/usr/share/fonts/opentype/inter/'
S = [('01-wheres-home', '1  Where’s home?', 'One question, no sign-up'), ('02-home-lands', '2  Home lands', 'Illinois lights up: 1, 1, 1'), ('03-the-wall', '3  The wall', 'Its sticker jumps out of the tile'),
     ('03b-three-is-enough', '3b  Three is enough', 'The A to Z list ticks the same way'), ('07-search', '7  Search', 'Small country: the globe comes closer'), ('04-us-states', '4  US states', 'Tap any, or finish'),
     ('04b-states-as-a-list', '4b  The same as a list', 'Full names'), ('05-ready', '5  Look where you’ve been', 'A tap anywhere is “Continue”'), ('05a-passport-waits', '5a  Two seconds later', 'The bar rises; the Passport waits'),
     ('05b-then-the-plus', '5b  Next time', 'The plus; the sticker still waits'), ('06-places-first-minute', '6  Places, first minute', 'New tiles, home first'), ('09-country-with-no-cities', '9  No cities yet', 'Bahamas opened: one thing to do'),
     ('08-photos-later', '8  Some days later', 'The photo offer')]
W, G, N = 392, 28, 7; H = round(W * 2622 / 1206); RH = H + 112; B = Image.new('RGB', (G + N * (W + G), 40 + 2 * RH), '#1C1C1E'); d = ImageDraw.Draw(B)
f, q = ImageFont.truetype(F + 'InterDisplay-SemiBold.otf', 25), ImageFont.truetype(F + 'Inter-Regular.otf', 19); m = Image.new('L', (W * 3, H * 3), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 3 - 1, H * 3 - 1), 153, fill=255); m = m.resize((W, H), Image.LANCZOS)
for i, (n, a, c) in enumerate(S):
    r = i // N; x = G + (i % N) * (W + G); y = 36 + r * RH; B.paste(Image.open(D + n + '.png').convert('RGB').resize((W, H), Image.LANCZOS), (x, y), m)
    assert max(d.textlength(a, font=f), d.textlength(c, font=q)) < W - 6, c; d.text((x + 6, y + H + 16), a, font=f, fill='#F4F4F2'); d.text((x + 6, y + H + 52), c, font=q, fill='#A6A6AD')
B.save(D + '00-first-launch-board.png'); print(B.size)

"""Whole-app board for the build-out round: the six flows in the order someone meets them."""
from PIL import Image, ImageDraw, ImageFont
V5 = '/mnt/project-files/mockups/v5/'
ROWS = [
 ('First two minutes', [('first-launch/01-wheres-home.png', "Where's home?"), ('first-launch/03-the-wall.png', 'Where have you been?'), ('first-launch/04-us-states.png', 'And which states?'), ('first-launch/05-ready.png', 'Passport ready')]),
 ('The app: one screen, one sheet', [('one-sheet/01-home.png', 'Home'), ('one-sheet/02-places-half.png', 'Pull Places up'), ('country-stack/01-stack.png', 'All the way up'), ('country-stack/02-country-open.png', 'Open a country')]),
 ('Add a place', [('one-sheet/04-add-by-typing.png', 'Tap plus: type it'), ('pull-a-pin/01-lift-off.png', 'Or pull the plus off'), ('pull-a-pin/02-over-the-map.png', 'Carry it over the map'), ('pull-a-pin/04-filled.png', 'A new country fills in')]),
 ('Passport and years', [('one-sheet/05-passport-rising.png', 'Passport lifts out'), ('stick-it-in/01-the-sticker-arrives.png', 'A new sticker arrives'), ('stick-it-in/03-stuck.png', 'You stick it in'), ('year-wheel/03-a-year-filling.png', 'Year wheel')]),
]
W, H = 402, 874
PAD, GAP, HEAD, CAP = 70, 44, 78, 62
cols = 4
bw = PAD*2 + (cols*2)*W + (cols*2-1)*GAP
# two groups per row band -> 8 screens across, 2 bands
bh = PAD + 2*(HEAD + H + CAP) + 40 + PAD
img = Image.new('RGB', (bw, bh), (22, 22, 24))
d = ImageDraw.Draw(img)
f_head = ImageFont.truetype('/home/user/v2/fonts/static/MonaSans-Bold.ttf', 34) if __import__('os').path.exists('/home/user/v2/fonts/static/MonaSans-Bold.ttf') else ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 34)
f_cap = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 24)
for gi, (title, shots) in enumerate(ROWS):
    band, half = divmod(gi, 2)
    x0 = PAD + half*(cols*(W+GAP))
    y0 = PAD + band*(HEAD + H + CAP + 40)
    d.text((x0, y0), title, font=f_head, fill=(255, 255, 255))
    for i, (p, cap) in enumerate(shots):
        s = Image.open(V5 + p).convert('RGB').resize((W, H), Image.LANCZOS)
        m = Image.new('L', (W*2, H*2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W*2-1, H*2-1), 110, fill=255); m = m.resize((W, H), Image.LANCZOS)
        x = x0 + i*(W+GAP); y = y0 + HEAD
        img.paste(s, (x, y), m)
        d.text((x + 6, y + H + 16), f'{i+1}  {cap}', font=f_cap, fill=(190, 190, 196))
img.save(V5 + '00-whole-app.png')
print(img.size)

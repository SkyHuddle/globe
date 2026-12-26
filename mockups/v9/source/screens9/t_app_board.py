"""Whole-app board for the build-out round: the six flows in the order someone meets them."""
from PIL import Image, ImageDraw, ImageFont
V5 = '/mnt/project-files/mockups/v6/'
ROWS = [
 ('First two minutes', [('first-launch/01-wheres-home.png', "Where's home?"), ('first-launch/03-the-wall.png', 'Where have you been?'), ('first-launch/04-us-states.png', 'And which states?'), ('first-launch/05-ready.png', 'Passport ready')]),
 ('Map tab', [('map-tab/01-home.png', 'Home'), ('map-tab/02-country.png', 'Tap a country'), ('map-tab/03-add.png', 'Tap plus: type it'), ('map-tab/04-count.png', 'Tap a count')]),
 ('Places tab', [('places-tab/01-stack.png', 'Every country a bar'), ('places-tab/02-country-open.png', 'Open a country'), ('places-tab/03-united-states.png', 'The US lists states'), ('places-tab/05-by-continent.png', 'By continent')]),
 ('Pull a pin', [('pull-a-pin/01-lift-off.png', 'Pull the plus off'), ('pull-a-pin/02-over-the-map.png', 'Carry it over the map'), ('pull-a-pin/03-let-go.png', 'Let go'), ('pull-a-pin/04-new-country.png', 'A new country fills in')]),
 ('Passport tab', [('passport-tab/00-a-sticker-is-waiting.png', 'A sticker is waiting'), ('passport-tab/01-the-sticker-arrives.png', 'It arrives'), ('passport-tab/02-in-your-hand.png', 'In your hand'), ('passport-tab/03-stuck.png', 'Stuck')]),
 ('Year wheel', [('year-wheel/01-opening.png', 'Press the clock'), ('year-wheel/03-a-year-filling.png', 'A year fills in'), ('year-wheel/04-today.png', 'Today'), ('year-wheel/06-closing.png', 'Done')]),
]
W, H = 402, 874
PAD, GAP, HEAD, CAP = 70, 44, 78, 62
cols = 4
bw = PAD*2 + (cols*2)*W + (cols*2-1)*GAP
# two groups per row band -> 8 screens across, 2 bands
bh = PAD + 3*(HEAD + H + CAP) + 80 + PAD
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

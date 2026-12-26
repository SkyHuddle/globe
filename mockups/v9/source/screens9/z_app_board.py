"""Whole-app board for the build-out round: the six flows in the order someone meets them."""
from PIL import Image, ImageDraw, ImageFont
V5 = '/mnt/project-files/mockups/'
ROWS = [
 ('First two minutes', [('v7/first-launch/01-wheres-home.png', "Where's home?"), ('v7/first-launch/03-the-wall.png', 'Where have you been?'), ('v7/first-launch/04-us-states.png', 'And which states?'), ('v7/first-launch/05-ready.png', 'Passport ready, one sticker left')]),
 ('Map tab', [('v7/map-tab/01-home.png', 'Home'), ('v7/map-tab/02-country.png', 'Tap a country'), ('v7/map-tab/03b-add-stays-open.png', 'Tap plus: add several'), ('v7/map-tab/07-zoom-country.png', 'Zoomed in')]),
 ('Places tab', [('v7/places-tab/01-stack.png', 'Every country a map tile'), ('v7/places-tab/02-country-open.png', 'Open a country'), ('v7/places-tab/03-united-states.png', 'The US lists states'), ('v7/places-tab/10-place-sheet.png', 'Tap a city to fix it')]),
 ('Add a place on the map', [('v7/pull-a-pin/02-over-the-map.png', 'Pull the plus over the map'), ('v7/pull-a-pin/04-new-country.png', 'A new country fills in'), ('v7/pull-a-pin/06-tap-route.png', 'Or tap: pin stays, globe moves'), ('v7/pull-a-pin/07b-add-date-picked.png', 'Add a date if you like')]),
 ('Passport tab', [('v7/passport/01-cover.png', 'Cover'), ('v7/passport/02-overview.png', 'Overview'), ('v7/passport/03-countries.png', 'Countries'), ('v7/passport/05-united-states.png', 'United States')]),
 ('Stickers', [('v7/stick-it-in/01-it-arrives.png', 'A new sticker arrives'), ('v7/stick-it-in/02-in-your-hand.png', 'In your hand'), ('v7/stick-it-in/03-stuck.png', 'Stuck'), ('v7/passport/04-turned-over.png', 'Tap one to turn it over')]),
 ('Year wheel', [('v7/year-wheel/03-a-year-filling.png', 'A year fills in'), ('v7/year-wheel/04-today.png', 'Today'), ('v7/year-wheel/07-poster.png', 'The poster to share'), ('v7/year-wheel/08-add-a-year.png', 'Add a year')]),
 ('Everyday states', [('v7/map-tab/06-empty.png', 'Nothing yet'), ('v7/first-launch/09-country-with-no-cities.png', 'A country with no cities'), ('v7/places-tab/12-no-date-yet.png', 'Places with no date'), ('v7/stick-it-in/07-plain-sticker.png', 'A sticker with no drawing')]),
]
W, H = 402, 874
PAD, GAP, HEAD, CAP = 70, 44, 78, 62
cols = 4
bw = PAD*2 + (cols*2)*W + (cols*2-1)*GAP
# two groups per row band -> 8 screens across, 2 bands
bh = PAD + 4*(HEAD + H + CAP) + 120 + PAD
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
img.save(V5 + 'v7/00-whole-app.png')
print(img.size)

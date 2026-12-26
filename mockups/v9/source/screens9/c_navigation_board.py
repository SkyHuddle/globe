"""Board of the navigation ideas.  python3 screens/c_navigation_board.py"""
from PIL import Image, ImageDraw, ImageFont
DIR = '/mnt/project-files/mockups/v4/navigation/'; I = '/usr/share/fonts/opentype/inter/Inter-'
IDEAS = [('1 Passport in your pocket', 'No tab bar. Tap the passport to open it.', ['01-passport-in-your-pocket']),
         ('2 One sheet', 'Places waits at the bottom. Pull it up to see your list; the globe steps back.', ['02-one-sheet', '02b-one-sheet-half']),
         ('3 One bar', 'Type once: it finds a place or adds it.', ['03-one-bar'])]
W, H, R, GAP, GROUP, EDGE = 600, 1304, 56, 28, 76, 64
w = 2 * EDGE + 4 * W + GAP + 2 * GROUP; im = Image.new('RGB', (w, EDGE + H + 150), (0x1C, 0x1C, 0x1E)); d = ImageDraw.Draw(im)
m = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), R * 4, fill=255); m = m.resize((W, H), Image.LANCZOS)
f, g = ImageFont.truetype(I + 'SemiBold.otf', 36), ImageFont.truetype(I + 'Regular.otf', 27); x = EDGE
for name, cap, L in IDEAS:
    d.text((x + 6, EDGE + H + 52), name, font=f, fill=(0xF4, 0xF4, 0xF6), anchor='lm'); d.text((x + 6, EDGE + H + 98), cap, font=g, fill=(0xA6, 0xA6, 0xAE), anchor='lm')
    print(name, d.textlength(cap, g), 'of', len(L) * W + (len(L) - 1) * GAP)
    for n in L: im.paste(Image.open(DIR + n + '.png').convert('RGB').resize((W, H), Image.LANCZOS), (x, EDGE), m); x += W + GAP
    x += GROUP - GAP
im.save(DIR + '00-navigation-board.png', optimize=True); print(im.size)

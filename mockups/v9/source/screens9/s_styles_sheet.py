"""Five Places styles side by side, with the current look first."""
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v6/'
COLS = [('Now', 'Flat colour', 'places-tab/01-stack.png', 'places-tab/02-country-open.png'),
        ('1', 'Tinted glass', 'places-styles/1-tinted-glass-stack.png', 'places-styles/1-tinted-glass-open.png'),
        ('2', 'Dark cards', 'places-styles/2-dark-cards-stack.png', 'places-styles/2-dark-cards-open.png'),
        ('3', 'Luggage tags', 'places-styles/3-luggage-tags-stack.png', 'places-styles/3-luggage-tags-open.png'),
        ('4', 'Map tiles', 'places-styles/4-map-tiles-stack.png', 'places-styles/4-map-tiles-open.png'),
        ('5', 'Big type', 'places-styles/5-big-type-stack.png', 'places-styles/5-big-type-open.png')]
W, H, PAD, GAP, HEAD, VG = 402, 874, 64, 40, 84, 44
bw = PAD*2 + len(COLS)*W + (len(COLS)-1)*GAP; bh = PAD + HEAD + 2*H + VG + PAD
img = Image.new('RGB', (bw, bh), (22, 22, 24)); d = ImageDraw.Draw(img)
fb = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 36); fm = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 30)
m = Image.new('L', (W*2, H*2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W*2-1, H*2-1), 110, fill=255); m = m.resize((W, H), Image.LANCZOS)
for i, (n, name, a, b) in enumerate(COLS):
    x = PAD + i*(W+GAP)
    d.text((x+4, PAD), n, font=fb, fill=(255, 255, 255)); d.text((x+4 + d.textlength(n + '  ', font=fb), PAD+5), name, font=fm, fill=(190, 190, 196))
    for j, p in enumerate((a, b)):
        s = Image.open(D + p).convert('RGB').resize((W, H), Image.LANCZOS); img.paste(s, (x, PAD + HEAD + j*(H+VG)), m)
img.save(D + 'places-styles/00-five-styles.png'); print(img.size)

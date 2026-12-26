from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v7/passport/'; W, H = 804, 1748; G, M = 56, 72; I = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
S = [('01-cover.png', '1  The cover', 'Gold foil. The round button: name and settings.'), ('02-overview.png', '2  Overview', 'The cover globe unrolled: 19 countries.'), ('03-countries.png', '3  Countries', 'The wall of 19, at rest.'),
     ('04-turned-over.png', '4  A sticker turned over', 'Tap one: its back, right where it was.'), ('05-united-states.png', '5  United States', 'Visited states are coral. Regions are counts.'), ('06-a-country-is-waiting.png', '6  A new country is waiting', 'Already 20. Its place is kept for it.'),
     ('07-overview-while-it-waits.png', '7  Overview while it waits', 'Every count has moved. Oceania is in.')]
B = Image.new('RGB', (M * 2 + W * len(S) + G * (len(S) - 1), M + H + 190), '#1C1C1E'); d = ImageDraw.Draw(B)
for i, (f, a, b) in enumerate(S):
    x = M + i * (W + G); im = Image.open(D + f).convert('RGB').resize((W, H), Image.LANCZOS); m = Image.new('L', (W * 2, H * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 2 - 1, H * 2 - 1), 220, fill=255); B.paste(im, (x, M), m.resize((W, H), Image.LANCZOS))
    for t, y, s, w, c in ((a, M + H + 34, 42, 'SemiBold', '#F2F2F5'), (b, M + H + 96, 31, 'Regular', '#A6A6AE')):
        ft = ImageFont.truetype(I % w, s); assert d.textlength(t, font=ft) <= W, t; d.text((x + W / 2, y), t, font=ft, fill=c, anchor='ma')
B.save(D + '00-passport-board.png'); print(B.size)

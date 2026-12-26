from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v5/stick-it-in/'; W, H = 804, 1748; G, M = 56, 72; I = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
S = [('01-the-sticker-arrives.png', '1  It arrives', 'A new country brings one sticker, on its paper.'), ('02-in-your-hand.png', '2  In your hand', 'Lift it off. The wall makes a little room.'), ('03-stuck.png', '3  Stuck', 'Down it goes, a bit crooked. 19 becomes 20.'),
     ('04-move-it-later.png', '4  Move it later', 'Hold any sticker. The others stay put.'), ('05a-day-one.png', '5a  Nineteen at once', 'Day one: the page is already done for you.'), ('05b-thirty-two-countries.png', '5b  Past 20', 'The same page, now it scrolls.')]
B = Image.new('RGB', (M * 2 + W * len(S) + G * (len(S) - 1), M + H + 190), '#1C1C1E'); d = ImageDraw.Draw(B)
for i, (f, a, b) in enumerate(S):
    x = M + i * (W + G); im = Image.open(D + f).convert('RGB').resize((W, H), Image.LANCZOS); m = Image.new('L', (W * 2, H * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 2 - 1, H * 2 - 1), 220, fill=255); B.paste(im, (x, M), m.resize((W, H), Image.LANCZOS))
    for t, y, s, w, c in ((a, M + H + 34, 42, 'SemiBold', '#F2F2F5'), (b, M + H + 96, 31, 'Regular', '#A6A6AE')):
        ft = ImageFont.truetype(I % w, s); assert d.textlength(t, font=ft) <= W, t; d.text((x + W / 2, y), t, font=ft, fill=c, anchor='ma')
B.save(D + '00-stick-it-in-board.png'); print(B.size)

from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v7/stick-it-in/'; W, H = 804, 1748; G, M = 56, 72; I = '/usr/share/fonts/opentype/inter/Inter-%s.otf'
S = [('00-a-sticker-is-waiting.png', '0  A sticker is waiting', 'A corner of its paper shows. The tab has a dot.'), ('01-it-arrives.png', '1  It arrives', 'Already 20 countries. Its place is empty.'), ('02-in-your-hand.png', '2  In your hand', 'Lifted off its paper, over its place.'),
     ('03-stuck.png', '3  Stuck', 'A little crooked. The dot goes out.'), ('04-move-it-later.png', '4  Move it later', 'Hold any sticker. The rest stay put.'), ('05a-day-one.png', '5a  Day one', 'Nineteen are already in for you.'), ('05b-more-than-twenty.png', '5b  More than 20', 'The page scrolls. 32 is a made-up number.')]
B = Image.new('RGB', (M * 2 + W * len(S) + G * (len(S) - 1), M + H + 190), '#1C1C1E'); d = ImageDraw.Draw(B)
for i, (f, a, b) in enumerate(S):
    x = M + i * (W + G); im = Image.open(D + f).convert('RGB'); assert im.size == (1206, 2622), f; im = im.resize((W, H), Image.LANCZOS); m = Image.new('L', (W * 2, H * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 2 - 1, H * 2 - 1), 220, fill=255); B.paste(im, (x, M), m.resize((W, H), Image.LANCZOS))
    for t, y, s, w, c in ((a, M + H + 34, 42, 'SemiBold', '#F2F2F5'), (b, M + H + 96, 31, 'Regular', '#A6A6AE')):
        ft = ImageFont.truetype(I % w, s); assert d.textlength(t, font=ft) <= W, t; d.text((x + W / 2, y), t, font=ft, fill=c, anchor='ma')
B.save(D + '00-stick-it-in-board.png'); print(B.size)

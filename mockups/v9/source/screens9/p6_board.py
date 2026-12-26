"""Overview board of the three-page Passport booklet.  python3 /home/user/v2/screens9/p6_board.py [out.png]"""
import sys, os
from PIL import Image, ImageDraw, ImageFont

DIR = '/home/user/v2/out/v9/v3/booklet3/'
SCREENS = [('00-cover', 'Cover'), ('01-page-overview', '1 Overview'), ('02-page-countries', '2 Countries'), ('02b-page-countries-scrolled', '2 Countries, scrolled'), ('03-page-united-states', '3 United States')]
W, H, R, GAP, EDGE, LABEL = 600, 1304, 44, 44, 64, 78; GROUND, GREY = (0x1C, 0x1C, 0x1E), (0xA6, 0xA6, 0xAE)

def main(out=DIR + '00-passport-board.png'):
    f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 28); im = Image.new('RGB', (2 * EDGE + 5 * W + 4 * GAP, EDGE + H + LABEL + 30), GROUND); d = ImageDraw.Draw(im)
    m = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), R * 4, fill=255); m = m.resize((W, H), Image.LANCZOS)
    for i, (n, t) in enumerate(SCREENS):
        x = EDGE + i * (W + GAP); im.paste(Image.open(DIR + n + '.png').convert('RGB').resize((W, H), Image.LANCZOS), (x, EDGE), m); d.text((x + W / 2, EDGE + H + 44), t, font=f, fill=GREY, anchor='mm')
    im.save(out, optimize=True); print(out, im.size, round(os.path.getsize(out) / 1e6, 2), 'MB')

if __name__ == '__main__': main(*sys.argv[1:])

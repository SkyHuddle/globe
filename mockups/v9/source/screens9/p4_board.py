"""Overview board of the Passport booklet.  python3 /home/user/v2/screens9/p4_board.py [out.png]"""
import sys
from PIL import Image, ImageDraw, ImageFont

DIR = '/home/user/v2/out/v9/v3/booklet/'
SCREENS = [('01-cover', 'Cover'), ('02-page-you', '1 You'), ('03-page-united-states', '2 United States'), ('04-page-north-america', '3 North America'), ('05-page-south-america', '4 South America'),
           ('06-page-europe', '5 Europe'), ('06a-page-europe-2', '6 More of Europe'), ('06b-page-africa-asia', '7 Africa and Asia'), ('07-page-next', '8 Next stop')]
W, H, R, GAP, EDGE, LABEL = 560, 1218, 40, 44, 64, 78; GROUND, GREY = (0x1C, 0x1C, 0x1E), (0xA6, 0xA6, 0xAE)

def main(out=DIR + '00-booklet-board.png'):
    rows = [SCREENS[:5], SCREENS[5:]]; f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Medium.otf', 27)
    im = Image.new('RGB', (2 * EDGE + 5 * W + 4 * GAP, EDGE + 2 * (H + LABEL) + EDGE - 30), GROUND); d = ImageDraw.Draw(im)
    m = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), R * 4, fill=255); m = m.resize((W, H), Image.LANCZOS)
    for j, row in enumerate(rows):
        x0 = (im.width - len(row) * W - (len(row) - 1) * GAP) // 2; y = EDGE + j * (H + LABEL)
        for i, (n, t) in enumerate(row): x = x0 + i * (W + GAP); im.paste(Image.open(DIR + n + '.png').convert('RGB').resize((W, H), Image.LANCZOS), (x, y), m); d.text((x + W / 2, y + H + 34), t, font=f, fill=GREY, anchor='mm')
    im.save(out, optimize=True); print(out, im.size)

if __name__ == '__main__': main(*sys.argv[1:])

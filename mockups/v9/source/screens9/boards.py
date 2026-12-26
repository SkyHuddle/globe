"""The two presentation boards.   cd /home/user/v2 && python3 screens/boards.py"""
from PIL import Image, ImageDraw, ImageFont

V1, V2 = '/mnt/project-files/mockups/', '/mnt/project-files/mockups/v2/'
INTER = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
GROUND, GREY = (0x1C, 0x1C, 0x1E), (0xA1, 0xA1, 0xA6)
W, H, R = 402, 874, 62                                       # one screen on the board, px
GAP, EDGE = 56, 88

ALL = [('01-first-scan', 'First scan'), ('02-world', 'World'), ('03-city', 'City'), ('04-place', 'Place'), ('05-memory', 'Memory'),
       ('06-recap', 'Year recap'), ('07-passport', 'Passport'), ('08-states', 'States'), ('09-ticket', 'Trip ticket')]
FIRST = ['01-building-your-globe', '02-my-world', '03-city-lisbon', '04-place-page', '05-one-year-ago-today', '06-year-recap']


def mask(k=8):
    m = Image.new('L', (W * k, H * k), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, W * k - 1, H * k - 1), R * k, fill=255)
    return m.resize((W, H), Image.LANCZOS)


MASK = mask()


def screen(board, path, x, y):
    im = Image.open(path).convert('RGB')
    assert abs(im.width / im.height - W / H) < .001, (path, im.size)
    board.paste(im.resize((W, H), Image.LANCZOS), (x, y), MASK)


def label(board, s, x, y, size, anchor='ms'):
    ImageDraw.Draw(board).text((x, y), s, font=ImageFont.truetype(INTER, size), fill=GREY, anchor=anchor)


def overview():
    size, drop, row = 24, 46, H + 46 + 62                    # label baseline below the screen; row pitch
    b = Image.new('RGB', (2 * EDGE + 3 * W + 2 * GAP, 2 * EDGE + 2 * row + H + drop), GROUND)
    for i, (f, name) in enumerate(ALL):
        x, y = EDGE + (i % 3) * (W + GAP), EDGE + (i // 3) * row
        screen(b, V2 + f + '.png', x, y); label(b, name, x + W // 2, y + H + drop, size)
    b.save(V2 + '00-overview.png', optimize=True); print(b.size)


def before_after():
    size, over, drop, between = 30, 30, 56, 104              # row label above its row, name below the pair
    y1 = EDGE + size + over - 8; y2 = y1 + H + between
    b = Image.new('RGB', (2 * EDGE + 6 * W + 5 * GAP, y2 + H + drop + EDGE), GROUND)
    label(b, 'First version', EDGE, y1 - over, size, 'ls'); label(b, 'New version', EDGE, y2 - over, size, 'ls')
    for i, (old, (new, name)) in enumerate(zip(FIRST, ALL)):
        x = EDGE + i * (W + GAP)
        screen(b, V1 + old + '.png', x, y1); screen(b, V2 + new + '.png', x, y2); label(b, name, x + W // 2, y2 + H + drop, size)
    b.save(V2 + '00-before-after.png', optimize=True); print(b.size)


if __name__ == '__main__':
    overview(); before_after()

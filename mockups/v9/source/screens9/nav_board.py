"""The navigation flow board.   cd /home/user/v2 && python3 screens/nav_board.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
from boards import screen, label, V2, GROUND, GREY, W, H, EDGE

NAV = V2 + 'navigation/'
REGULAR = '/usr/share/fonts/opentype/inter/Inter-Regular.otf'
DIM = (0x7C, 0x7C, 0x82)
GAP, WIDE = 72, 144                                          # between steps; before the other way in
DROP, LINE = 46, 34                                          # label baseline below the screen; note below the label
SCREENS = [('nav-01-world', 'World', 'Five places in the glass bar'),
           ('nav-02-country', 'Country', 'Tap a city in the list or on the map'),
           ('nav-03-city', 'City', 'The path at the top jumps back up'),
           ('nav-04-places', 'Places', 'Everything as a list, no globe needed')]


def arrow(board, cx, cy, length=32, head=8, width=1.5, k=8):
    """Thin open arrow centred on cx, cy, drawn k times larger and scaled down."""
    s, c, r = 48, 24 * k, width * k / 2
    m = Image.new('L', (s * k, s * k), 0); d = ImageDraw.Draw(m)
    x0, x1, h = c - length * k / 2, c + length * k / 2, head * k
    for p, q in (((x0, c), (x1, c)), ((x1 - h, c - h), (x1, c)), ((x1 - h, c + h), (x1, c))):
        d.line((p, q), fill=255, width=round(width * k))
        for x, y in (p, q): d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    board.paste(GREY, (cx - 24, cy - 24), m.resize((s, s), Image.LANCZOS))


xs = [EDGE, EDGE + W + GAP, EDGE + 2 * (W + GAP), EDGE + 3 * W + 2 * GAP + WIDE]
b = Image.new('RGB', (xs[-1] + W + EDGE, EDGE + H + DROP + LINE + EDGE), GROUND)
note = ImageFont.truetype(REGULAR, 20)
for x, (f, name, line) in zip(xs, SCREENS):
    assert note.getlength(line) <= W, line
    screen(b, NAV + f + '.png', x, EDGE)
    label(b, name, x + W // 2, EDGE + H + DROP, 24)
    ImageDraw.Draw(b).text((x + W // 2, EDGE + H + DROP + LINE), line, font=note, fill=DIM, anchor='ms')
for x in xs[:2]:
    arrow(b, x + W + GAP // 2, EDGE + H // 2)
b.save(NAV + 'nav-00-flow.png', optimize=True); print(b.size)

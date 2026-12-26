"""The version 3 overview board, in the style of screens/boards.py.   cd /home/user/v2 && python3 screens/v3_board.py [out.png] [columns]"""
import sys; sys.path.insert(0, '/home/user/v2')
from PIL import Image
from screens.boards import screen, label, GROUND, W, H, GAP, EDGE

V3 = '/home/user/v2/out/v9/v3/'
ALL = [('01-map', 'Map'), ('02-passport', 'Passport'), ('03-add-type', 'Add a place'), ('04-add-pin', 'Drop a pin'), ('05-added', 'Added'), ('06-places', 'Places')]


def main(out=V3 + '00-overview.png', cols=3):
    cols = int(cols); rows = -(-len(ALL) // cols); size, drop, row = 24, 46, H + 46 + 62
    b = Image.new('RGB', (2 * EDGE + cols * W + (cols - 1) * GAP, 2 * EDGE + (rows - 1) * row + H + drop), GROUND)
    for i, (f, name) in enumerate(ALL):
        x, y = EDGE + (i % cols) * (W + GAP), EDGE + (i // cols) * row
        screen(b, V3 + f + '.png', x, y); label(b, name, x + W // 2, y + H + drop, size)
    b.save(out, optimize=True); print(out, b.size)


if __name__ == '__main__':
    main(*sys.argv[1:])

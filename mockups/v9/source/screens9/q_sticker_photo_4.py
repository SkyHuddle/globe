"""01 A sticker turned over with no photo yet, and 04 the hero: the same sticker with your photo cut to its own outline. (04b: Japan, as an alternative.)"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
from q_sticker_photo_common import *
TOP_, WID = 178, 338                                          # every turned-over sticker hangs here, so nothing jumps from screen to screen
CORNER = dict(portugal=(-54, 55), japan=(-47, 40))
def rest(b): return with_corner(b, *CORNER[b.k])
def middle(b): return 201 + b.w / 2 - b.cx                    # its words stand on the screen's middle line, like the words and button under it
def page(k, photo, name, folder=OUTP):
    s = stage(k); b = Back(k, WID, photo=photo, invite=None if photo else invite); cy = TOP_ + b.H / 2; rest(b).lay(s, middle(b), cy); y = TOP_ + b.H; print(k, 'x', round(middle(b) - WID / 2, 1), 'y', TOP_, round(y, 1))
    turn_back(s, 201, LINE_Y); navy_button(s, 'Open in Places', 201 - 96, y + 26, 192); return finish(s, name, folder)
if __name__ == '__main__':
    a = sys.argv[1:] or ['1', '4', 'b']
    if '1' in a: page('portugal', None, '01-no-photo-yet.png')
    if '4' in a: page('portugal', 'tram', '04-with-photo.png')
    if 'b' in a: page('japan', 'gates', '04b-japan.png')

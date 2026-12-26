"""1: the Countries page, and Australia's sticker on its paper, risen from behind the tab bar."""
from t_passport_tab_common import *
def tray_words(s, x=99):
    put(s, 'Australia is new', x, 746, font(16.5, 98, 800), INK, hang=0); put(s, 'Drag it onto the page', x, 766, font(13, 98, 600), GREY); ratio('tray', GREY, 0xFFDCE4EC)
    pill(s, 248, 735, 133, 44, 'Stick it for me', INK, WHITE, 15)
if __name__ == '__main__':
    W = load('wall'); report(W, skip=('australia',)); s = page(19); wall(s.c, W, ('australia',)); tray(s, cx=56, cy=745, w=67, tilt=-4); tray_words(s); top_bar(s); end6(s, '01-the-sticker-arrives.png', True)

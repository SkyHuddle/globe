"""1 of 5: Australia's sticker has arrived on its backing paper."""
from b_stick_it_in_common import *
def tray_words(s, x=166):
    put(s, 'Australia is new', x, 779, font(22, 110, 800), INK, hang=0); put(s, 'Drag it onto the page, or', x + 1, 799, font(14, 100, 600), 0xFF4A5058); ratio('tray', 0xFF4A5058, 0xFFDCE4EC)
    pill(s, x, 809, 152, 44, 'Stick it for me', INK, WHITE, 16)
if __name__ == '__main__':
    s = page(19); wall(s.c, load('wall'), ('australia',)); tray(s); tray_words(s); top_bar(s); end5(s, '01-the-sticker-arrives.png', True)

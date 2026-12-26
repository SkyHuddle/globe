"""0: the Passport tab with a sticker waiting. The cover is q_kit_cover.cover(), the same object as passport/01; the real sticker looks out of the top of the closed pages."""
from t_passport_tab_0 import sweep, cover_shape, dark
from q_stick_it_in_common import *
import y_stick_it_in_0 as Z
if __name__ == '__main__':
    Z.PEEK = ('australia', 252, 134, 112, 5); s = Q8.cover(booklet=Z.booklet_with_sticker)
    say(s, 'Australia sticker is waiting', 201, 742, 'body', WHITE, 'center', strong=True); say(s, 'Tap to stick it in', 201, 765, 'caption', TEXT_2, 'center'); end8(s, '00-a-sticker-is-waiting.png', dot=2)

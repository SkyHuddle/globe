"""Photos 02 and 06 again, standing on the v8 Places screen (q_photos_1b). The two sheets are q_photos_2's own code. python3 screens/q_photos_2b.py"""
import q_photos_1b as Q1B
import q_photos_2 as P2
from q_photos_art import *


def under():
    f = TMP + 'under_v9d.npy'
    if not os.path.exists(f): s = Q1B.screen(); np.save(f, s.snapshot()[..., :3])
    s = Screen(); s.blit(np.load(f), 0, 0); s.changed(); return s


P2.under = under
if __name__ == '__main__': P2.before(); P2.nothing()

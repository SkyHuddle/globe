"""Change 5: the share picture without the continent strip; its room goes to the stickers. p_stickers_share.py now|new [seed]
now: today's stickers (the strip is the only thing that changes) | new: with the second-pass stickers | y2025: that year in its wheel's colour, coral."""
import sys; sys.path[:0] = ['/home/user/v2/screens9']
import q_share_pack as K, q_share_common as Q
OUTT = '/home/user/v2/out/v9t/stickers/'; MODE = sys.argv[1]; SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 3
K.D = Q.D = OUTT + ('share_new/' if MODE == 'new' else 'share_now/')      # its stickers and its saved layouts: never in out/v9
if MODE == 'new': K.FACE['costa_rica'] = (.15, .1, .75, .5); K.FACE['united_kingdom'] = (.05, .3, .9, .62); K.FACE['greece'] = (.25, .1, .85, .4)
from q_share_common import *
import q_share_sheets as S
def picture(f, seed=3, bg=COL['EU']):
    s = canvas(bg); head_all(s, 19, 'countries', 'Still packs\nthe night before.', INK)
    A = json.load(open('/home/user/v2/out/v9/share/pack_all_p9.json')); T0, T1, FT = 512, 430, 1796      # today's own arrangement, opened out upward into the strip's room, then settled
    A = [(k, x, FT - (FT - y) * (FT - T1) / (FT - T0), w * 1.045, t) for k, x, y, w, t in A]
    L = pack(f'fit_{MODE}_{seed}', list(S.vinyl.COUNTRIES), (14, T1, 1066, FT), seed=seed, fill=1.07, wover=1.6, guard=25, tilt=10, rng_w=(.86, 1.2), steps=9000, heat=.02, init=A, size=S.WIDE, **S.SIDES)
    lid(s, [(k, 540 + (x - 540) * .987, y, w, t) for k, x, y, w, t in L], SHADE[bg]); foot(s, '23 states · 164 cities', 'Skyler', INK, INK); return s.save(f)
def y2025(f):
    keep = S.strip; S.strip = lambda *a, **k: None; bg = COL['NA']
    I = [('germany', 796, 1452, 512, 5), ('bahamas', 280, 1424, 512, -4), ('portugal', 794, 806, 522, 5), ('costa_rica', 274, 790, 505, -6)]
    try: return S.year(2025, 'Sand in every pocket.', bg, (), ('CRI', 'PRT', 'BHS', 'DEU'), f, lay=I, new=(('CRI', .30, -.37), ('BHS', .40, -.27)), z=1.25)
    finally: S.strip = keep
if __name__ == '__main__': print(y2025(OUTT + 'after-share-picture-2025.png') if MODE == 'y2025' else picture(f'/tmp/stickers/share_{MODE}_{SEED}.png', SEED))

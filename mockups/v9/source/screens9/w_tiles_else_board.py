"""Before and after of the four screens outside the Places tab that take the map-tile style.  python3 w_tiles_else_board.py"""
from u_kit import *
M = '/mnt/project-files/mockups/v7/'; Z = 300; H_ = Z * 874 / 402; G, PAIR, TOP_, CAP_ = 14, 52, 112, 58
P = [('1  Map, a country tapped', 'map-tab/02-country', 'Dark water with a coral edge. No second map of Mexico.', 'Keep'),
     ('2  First minute in Places', 'first-launch/06-places-first-minute', 'Every bar is a map tile. Home is now the small house.', 'Keep'),
     ('3  The photo offer, days later', 'first-launch/08-photos-later', 'Same bars under the same card.', 'Keep'),
     ('4  Add a place, results', 'map-tab/03-add', 'Small map squares instead of stickers. Calmer, less playful.', 'Your choice')]
W_ = 2 * 40 + 2 * (2 * Z + G) + PAIR; S = Screen(W_, int(2 * (H_ + TOP_ + CAP_) + 96), 2, bg=GROUND)
put(S, 'Map tiles outside the Places tab', 40, 62, 'title')
for n, (t, f, note, verdict) in enumerate(P):
    x = 40 + (n % 2) * (2 * Z + G + PAIR); y = 70 + (n // 2) * (H_ + TOP_ + CAP_)
    put(S, t, x, y + 48, 'row'); put(S, verdict, x + 2 * Z + G, y + 48, 'body', align='right', strong=True, color=0xFF34D17F if verdict == 'Keep' else 0xFFFFC53D); put(S, note, x, y + 70, 'caption', TEXT_2)
    for k, (name, lab) in enumerate(((f + '.png', 'Before'), (f + '-tiles.png', 'After'))):
        xx = x + k * (Z + G); yy = y + TOP_; put(S, lab, xx + Z / 2, yy - 10, 'caption', WHITE if k else TEXT_2, 'center', strong=bool(k))
        im = skia.Image.open(M + name); r = rrect(xx, yy, Z, H_, 34); S.c.save(); S.c.clipPath(r, True)
        S.c.drawImageRect(im, skia.Rect.MakeXYWH(xx, yy, Z, H_), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); S.c.restore(); S.c.drawPath(r, paint(WHITE, .22, stroke=1)); S.changed()
print(S.save(M + '00-tiles-elsewhere.png'))

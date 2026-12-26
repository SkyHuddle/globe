"""All vinyl stickers at 900 px across in /tmp/store, as q_store_stickers.py draws them."""
import sys; sys.path.insert(0, '/home/user/v2/stickers9')
import vinyl, skia, os
S, K = 300, 5
for c in vinyl.COUNTRIES:
    f = '/tmp/store/st_%s.png' % c
    if os.path.exists(f): continue
    s = skia.Surface(S * K, S * K); v = s.getCanvas(); v.clear(0); v.scale(K, K); vinyl.draw(v, c, S / 2, S / 2, 200); s.makeImageSnapshot().save(f, skia.kPNG); print(f)

"""Vinyl stickers drawn again from their own code, 900 px wide in a 1350 px square (the flows' cache is 600 in 900): python3 q_store_stickers.py mexico japan ..."""
import sys, os; sys.path.insert(0, '/home/user/v2/stickers9')
import vinyl, skia
OUT = '/home/user/v2/out/v9/app-store/st_%s.png'; S, K = 300, 5
if __name__ == '__main__':
    for c in sys.argv[1:]:
        f = OUT % c
        if os.path.exists(f): continue
        s = skia.Surface(S * K, S * K); v = s.getCanvas(); v.clear(0); v.scale(K, K); vinyl.draw(v, c, S / 2, S / 2, 200); s.makeImageSnapshot().save(f, skia.kPNG); print(f)

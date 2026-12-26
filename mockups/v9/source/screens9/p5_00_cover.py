"""The Passport tab at rest: just the passport, nothing stuck on it.
python3 /home/user/v2/screens9/p5_00_cover.py [out.png] [counts=0|1]      counts=1 keeps the row of three counts, for comparison"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import p4_00_cover as V
from p4_00_cover import *

OUT = '/home/user/v2/out/v9/v3/booklet2/01-cover.png'

def main(out=OUT, counts_row=0):
    big = not counts_row; V.W, V.H, V.D = (366, 521, 9.) if big else (341, 485, 9.)       # 0.703, a real passport's shape
    W, H, D = V.W, V.H, V.D; k = W / 360
    s = Screen(bg=GROUND); c = s.c; x = round((402 - W - D) / 2 * 3) / 3; y = 114 if big else 82                 # 114: the open booklet lies at the same height, so it opens in place
    under = sweep(V.cover_shape(x, y), D)
    c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(45 / 3, 45 / 3), ColorFilter=skia.ColorFilters.Blend(T.rgba(T.BLACK, .85), skia.BlendMode.kSrcIn)))
    c.save(); c.translate(3, 17); c.drawPath(under, paint(WHITE)); c.restore(); c.restore()
    booklet(s, x, y, COVER, 'pale')
    x0, x1 = x + SPINE + 11, x + W - 11; top, bot = y + 11, y + H - 11; cx = (x0 + x1) / 2   # the inset border; everything sits on its middle
    # one measure for title and globe, equal air above the title and below the last line
    air = 40 * k; mw = (x1 - x0) - 2 * 27 * k
    q = line_path('PASSPORT', 100, 122.5, 800, .045).computeTightBounds(); z = 100 * mw / q.width(); cap = z * CAP
    a = set_line(s, 'PASSPORT', cx, top + air + cap, z, 122.5, 800, .045, WORDS)
    l2 = bot - air; b2 = set_line(s, f'TRAVELER SINCE {SINCE}', cx, l2, 13 * k, 112.5, 650, .14, WORDS)
    b1 = set_line(s, 'SKYLER', cx, l2 - 13 * k * CAP - 15 * k, 29 * k, 117.5, 780, .18, WORDS)
    r = 114 * k; gy = (a.bottom() + b1.top()) / 2; globe4(s, cx, gy, r, COVER, 4.2 * k)
    print('title', z, a, 'gap to globe', gy - r - a.bottom(), 'name', b1, 'line', b2, 'border', x0, top, x1, bot)
    ratio('cover words', WORDS, COVER); ratio('cover on ground', COVER, GROUND)
    for u, _ in SHARE: ratio('globe ' + u, COL[u], COVER)
    s.changed(); e = y + H + D; f = font(15 if big else 14, 100, 650); hb = e + (39 if big else 37); put(s, 'Tap to open', 201, hb, f, HINT, 'c'); ratio('hint', HINT, GROUND)
    if counts_row: c.save(); c.translate(0, hb + 76 - 98); counts(s); c.restore()
    nav3.tab_bar3(s, 2); add_button4(s); status_bar(s); home_indicator(s)
    print('booklet', x, y, x + W + D, e, 'hint', hb); print('contrast:', ', '.join(dict.fromkeys(P.RATIO))); print(s.save(out))

if __name__ == '__main__':
    A = [a for a in sys.argv[1:] if '=' not in a]; main(*A, counts_row='counts=1' in sys.argv)

"""First launch 5 (tabs version), the finish: the Map tab as it will always be, one pin, and a message that points at the Passport tab.  python3 t_first_launch_5.py"""
from t_first_launch_common import *
import t_common as K
from kit import nav
import b_country_stack_common as CS

X, Y, W, HT, TIP = 16, 681, 370, 86, 779                  # the message; its tail ends at 779 over the Passport tab
TAB = 21 + 4 + (266 - 8) / 3 * 2.5                       # centre of the Passport tab
BODY = np.array([0x33, 0x1C, 0x10], np.float32) / 255    # the same glass, with a warm body


def bubble(s, x, y, w, h, tx, tip, r=28):
    """The app's dark glass, its outline a rounded box joined smoothly to a small tail."""
    box = nav._sdf; body = nav.BODY; half = 17; a = np.array([tx - x, y + h - 9 - y]); L = tip - (y + h - 9)
    def both(px, py, ww, hh, rt, rb):
        d = box(px, py, ww, hh, rt, rb); q = np.hypot(half, L); u = np.abs(px - a[0]); v = py - a[1]
        t = np.maximum((u * L + v * half - half * L) / q + 0, -v) - 0; t = np.maximum(t, np.hypot(u, v - (L - 4.2)) * 0 + v - L)
        k = 5.; m = np.clip(.5 + .5 * (d - t) / k, 0, 1); return d * (1 - m) + t * m - k * m * (1 - m)
    try: nav._sdf, nav.BODY = both, BODY; nav.dark_glass(s, x, y, w, h, rt=r, tint=.80, blur=20, shadow=.42)
    finally: nav._sdf, nav.BODY = box, body


def main():
    s = K.globe_screen(counts=None, markers=None); g = s.globe
    x, y, *_ = g.project(41.88, -87.63); marker(s, x / 3, y / 3, 27); s.changed()
    counts_row(s, (('19', 'countries'), ('23', 'states'), ('1', 'city')))
    bubble(s, X, Y, W, HT, TAB, TIP)
    for i, dx, dy, t in (('ITA', 0, -2, -9), ('JPN', 50, 2, 8)): CS.sticker(s, i, X + 41 + dx, Y + HT / 2 + dy, 57, t, maxw=56)
    tx = X + 130; nav._seen(s, 'toast', tx, Y + 24, 200, 14, T.WHITE); nav._seen(s, 'toast 2', tx, Y + 48, 210, 13, 0xFFF3E9E2)
    text(s, 'Your passport is ready.', tx, Y + 36.5, size=17.5, **BIG)
    text(s, 'We stuck 19 stickers in for you.', tx, Y + 59.5, size=15, width='normal', weight='medium', color=0xFFF3E9E2); s.changed()
    K.chrome(s, 0, dot=2); nav.report(); finish(s, '05-ready.png')


if __name__ == '__main__': main()

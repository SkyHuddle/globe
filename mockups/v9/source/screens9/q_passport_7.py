"""7: Overview at the same moment. Every count has moved (20, 6 of 7, 165). What the sticker will fill is a dashed place in its colour, three times:
Australia on the map, its piece of the band, its dot in the key. The same paper card lies under the book."""
from q_stick_it_in_common import *
import q_passport_2 as O
from q_stickers_world import world_vinyl as world
from q_passport_common import page8, world_rings, flat, PX0, PY0, PW, PH
def dashes(w=1.3, d=(3.4, 2.6)): q = paint(COVER, stroke=w); q.setPathEffect(skia.DashPathEffect.Make(list(d), 0)); q.setStrokeCap(skia.Paint.kButt_Cap); return q
def place_on_map(s, x0, x1, y0, iso='AUS', q='OC', top=83.7):
    """world()'s own projection numbers, so the dashed country lies exactly on its grey one."""
    k = (x1 - x0) / (2 * flat(np.array([180.]), np.array([0.]))[0][0]); yt = flat(np.array([0.]), np.array([top]))[1][0]; cx = (x0 + x1) / 2; c = s.c
    for i, R_ in world_rings():
        if i != iso: continue
        x, y = flat(R_[0][:, 0], R_[0][:, 1]); a = np.c_[cx + x * k, y0 + (yt - y) * k]
        if np.ptp(a[:, 0]) < 3.5: continue
        u = np.r_[0, np.cumsum(np.hypot(*np.diff(a, axis=0).T))]; n = max(24, int(u[-1] / .6)); v = np.linspace(0, u[-1], n, endpoint=False); b = np.c_[[ndi_.gaussian_filter1d(np.interp(v, u, a[:, j]), 1.6 if np.ptp(a[:, 0]) > 20 else .5, mode='wrap') for j in (0, 1)]].T
        p = skia.Path(); p.addPoly([skia.Point(float(e), float(f)) for e, f in b], True)
        c.drawPath(p, paint(CREAM, stroke=3)); c.drawPath(p, paint(CREAM)); c.drawPath(p, paint(COL[q], .42)); c.drawPath(p, dashes(1.3) if np.ptp(a[:, 0]) > 20 else dashes(.9, (1.8, 1.4)))
    s.changed()
from scipy import ndimage as ndi_
def overview(countries=20, cities=165, share=tuple(SHARE) + (('OC', 1),), wait='OC'):
    keep = PC.pager; PC.pager = lambda *_: None
    try: s = page8(1)
    finally: PC.pager = keep
    c = s.c; y = PY0 + 44 + 16 + 94 * CAP
    w = text(s, str(countries), L, y, size=94, width='semiexpanded', weight='bold', color=INK, tracking_em=-.045); s.changed(); say(s, 'countries', L + w + 11, y, 'title', INK)
    a = (PX0 - 16.5, PX0 + PW - 11.5, y + 17); y = world(s, *a, set(VISITS)); place_on_map(s, *a)
    y += 36; O.line2(s, len(share), 'of 7 continents', y); y += 14; h = 26; continent_bar(s, L - 1, y + 1.5, R - L + 2, 23, share=share, shade=0xFF2A1F08, wait=wait)
    y += h + 23; n = dict(share); w = (R - L - 26) / 2
    for i, col in enumerate(O.KEY):
        x = L + i * (w + 26)
        for k, q in enumerate(col):
            b = y + k * 22; m = b - 5.4
            if q in n:
                if q == wait: c.drawCircle(x + 6, m, 5.4, paint(COL[q], .42)); c.drawCircle(x + 6, m, 5.4, dashes(1.3, (2.6, 1.64)))
                else: c.drawCircle(x + 6, m, 6, paint(COL[q]))
                s.changed(); say(s, O.NAME[q], x + 20, b, 'caption', INK); say(s, n[q], x + w, b, 'caption', INK, 'right', strong=True)
            else: c.drawCircle(x + 6, m, 5.4, paint(O.EMPTY8, stroke=1.2)); s.changed(); say(s, O.NAME[q], x + 20, b, 'caption', SOFT)
    y += 66 + 14; hairline(s, L, R, y, 'paper'); y += 32; O.line2(s, cities, 'cities', y); y += 14; hairline(s, L, R, y, 'paper'); y += 32; O.line2(s, 23, 'of 50 states', y); return s
if __name__ == '__main__': s = overview(); card(s, 'Australia', 'sticker is waiting'); end8(s, '07-overview-while-it-waits.png', dot=2, folder=Q8.OUT8)

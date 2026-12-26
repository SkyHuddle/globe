"""The Countries page: title and count on one line, the stickers in calm rows, every rim at least 3 pt clear of its neighbours, all twenty on the page at rest.

    from q_passport_common import page8, end8
    import q_stickers_page as SP
    s = page8(2); SP.countries(s, 19); end8(s, '03-countries.png')          # 19: the place for Australia, lower right, stays free
    s = page8(2); SP.countries(s, 20)                                       # Australia stuck in

    countries(s, n, skip=None, count=True)   draws the count and the stickers on an open page 2 that already has its frame and header; returns the layout
    header_count(s, n)                       only the count, at the right end of the title line
    layout(n)                                [[key, cx, cy, width, tilt], ...] in drawing order for 19, 20 or 22 countries (22: scrolled by one row, two plain stickers in the sixth)
    slot('australia')                        (key, cx, cy, width, tilt) of one place, for the dashed space and the landing
The same list is out/v9/stickers/<VERSION>/wall.json, so b_stick_it_in_common.load('wall') gives it too once q_stickers_cache is imported (this module does that).
On this page there is no large "19 countries" line any more: leave out figure_line / of_line / the_wall."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import q_stickers_cache as CACHE
WALL = [
        ('colombia', 161.0, 644.3, 80.5, 2), ('italy', 76.2, 643.9, 87.9, -3), ('australia', 330.3, 640.8, 85.4, -3), ('netherlands', 245.0, 637.5, 86.7, 3),
        ('united_kingdom', 163.3, 537.6, 80.5, 4), ('germany', 331.2, 536.2, 89.6, -4), ('spain', 78.2, 534.1, 89.9, 3), ('bahamas', 244.4, 523.5, 83.6, 3),
        ('canada', 74.0, 431.5, 82.5, -2), ('brazil', 332.9, 427.4, 87.1, 3), ('greece', 159.5, 427.1, 84.4, -2), ('japan', 245.8, 422.8, 82.4, 5),
        ('morocco', 332.4, 327.5, 80.3, -3), ('costa_rica', 160.6, 327.2, 85.7, 3), ('france', 76.1, 323.5, 83.8, -3), ('united_states', 248.8, 321.7, 83.6, 4),
        ('peru', 331.9, 222.3, 80.9, -4), ('portugal', 248.3, 222.0, 83.3, 3), ('mexico', 77.0, 221.6, 84.4, 2), ('iceland', 161.8, 220.3, 80.3, -2),
]
PITCH = 105                                                  # from row to row
TOP, FOOT = 172, 694                                         # no rim stands outside these: 9 under the rule, 8 above the page's edge

def layout(n=20):
    A = [list(q) for q in WALL]
    if n >= 22: return [['ireland', 162, 640, 80, 4], ['new_zealand', 76, 641, 81, -4]] + [[k, x, y - PITCH, w, t] for k, x, y, w, t in A]
    return A if n >= 20 else [q for q in A if q[0] != 'australia']
def slot(k, n=20): return next(tuple(q) for q in layout(n) if q[0] == k)

def header_count(s, n):
    """The count stands on the title's own baseline, at the end of its rule: a step larger than the title and black, so it still leads."""
    import q_passport_common as Q
    Q.say(s, n, Q.R, Q.PY0 + 21 + 7.2, 'headline', Q.INK, 'right'); s.changed()

def countries(s, n=19, skip=(), count=True):
    import q_passport_common as Q, b_stick_it_in_common as B
    CACHE.check(); A = layout(n)
    if count: header_count(s, n)
    B.wall(s.c, A, skip); s.changed(); return A

def clearances(n=20):
    """For checking: the smallest distance between any two rims, in points, and the outer edges of all of them."""
    import numpy as np; from PIL import Image; from scipy import ndimage as nd
    Z = 4; M = []
    for k, x, y, w, t in layout(n):
        a = Image.open(CACHE.NEW + f'st_{k}.png').getchannel('A').point(lambda v: 255 * (v > 217)); m = round(w * 1.5 * Z); a = np.asarray(a.rotate(-t, Image.BICUBIC).resize((m, m), Image.BOX)) > 127
        F = np.zeros((760 * Z, 402 * Z), bool); y0, x0 = round(y * Z - m / 2), round(x * Z - m / 2); q = np.pad(a, 0); ys, xs = np.nonzero(q); ok = (xs + x0 >= 0) & (xs + x0 < F.shape[1]) & (ys + y0 >= 0) & (ys + y0 < F.shape[0]); F[ys[ok] + y0, xs[ok] + x0] = True; M.append((k, F))
    out = []
    for i, (k, a) in enumerate(M):
        d = nd.distance_transform_edt(~a)
        out += [(round(float(d[b].min()) / Z, 1), k, j) for j, b in M[i + 1:] if b.any()]
    u = np.any([b for _, b in M], 0); ys, xs = np.nonzero(u); return sorted(out)[:4], [round(v / Z, 1) for v in (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)]

if __name__ == '__main__':
    from q_passport_common import page8, end8
    print(clearances()); D = '/home/user/v2/out/v9/stickers/'
    for n in (19, 20): s = page8(2); countries(s, n); end8(s, f'page-{n}.png', D)

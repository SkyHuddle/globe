"""Map tab, on the shared kit: what its screens share beyond u_kit."""
from t_common import *
from b_one_sheet_common import put_sticker, count
import b_common
from b_common import _markers, _lift, _render, _g4
from kit.nav import _seen
from u_kit import *
OUT = '/mnt/project-files/mockups/v7/map-tab/'; SCRATCH = '/home/user/v2/out/v7/map-tab/'
CORAL, YELLOW = COL['NA'], COL['EU']
ALWAYS = {'Chicago'}                                          # home always has its marker


def spaced(cam=None, names=NAMES, gap=20, box=(9, 393)):
    """The far-out rule for markers. First one marker for every country in sight (its most visited city that has room), then the rest,
    most visits first; none closer than `gap` points (about 1.5 marker widths) to one already placed, none cut by the screen's edge."""
    g = Globe(1206, 2622, **(cam or CAMERA)); keep = []; C = []
    for c in cities():
        x, y, v, z = g.project(c['lat'], c['lon'])
        if v and z >= .06 and box[0] < x / 3 < box[1] and 130 < y / 3 < 780: C.append((float(x) / 3, float(y) / 3, c))
    C.sort(key=lambda t: (t[2]['name'] not in ALWAYS, t[2]['name'] not in names, -len(t[2]['years']), t[2]['name']))
    def tries(t):
        if all(np.hypot(t[0] - a, t[1] - b) >= gap for a, b, _ in keep): keep.append((t[0], t[1], t[2])); return True
    n = {}
    for t in C: n[t[2]['country']] = n.get(t[2]['country'], 0) + 1
    for iso in sorted(n, key=n.get):                          # the country with fewest places chooses first
        if not any(tries(t) for t in C if t[2]['country'] == iso): print('   no room for', iso)
    for t in C:
        if t[2]['name'] in names and t[2] not in [k[2] for k in keep]: tries(t)
    print('  ', len(keep), 'markers'); return {k[2]['name'] for k in keep}


def near_chrome(s, names, r=9):
    """Which markers stand on the bar, the plus, the wheel button or the edge (points)."""
    for c in cities():
        if c['name'] not in names: continue
        x, y, v = at(s, c['lat'], c['lon'])
        if not v or not (0 < x < 402 and y < 874): continue
        y0 = y - 7; hit = [n for n, t in dict(bar=BAR[0] - r < x < 292 + r and 791 - r < y, plus=np.hypot(x - 355, y0 - 822) < 31 + r + 4, wheel=np.hypot(x - 364, y0 - 152) < 22 + r, edge=x < 9 or x > 393).items() if t]
        if hit: print('NEAR', c['name'], round(x), round(y), hit)


def home_names():
    n = spaced(); b_common.NAMES = n; return n

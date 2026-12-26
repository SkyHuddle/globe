"""Map tab: what its five screens share beyond t_common."""
from t_common import *
from b_one_sheet_common import put_sticker, count, SOFT, COL, CONT
OUT = '/mnt/project-files/mockups/v6/map-tab/'; SCRATCH = '/home/user/v2/out/v6/map-tab/'
CORAL, YELLOW = COL['NA'], COL['EU']


def near_chrome(s, names=NAMES, r=9):
    """Which markers stand on the bar, the plus, the wheel button or the edge (points)."""
    for c in cities():
        if c['name'] not in names: continue
        x, y, v = at(s, c['lat'], c['lon'])
        if not v or not (0 < x < 402 and y < 874): continue
        hit = [n for n, t in dict(bar=21 - r < x < 287 + r and 791 - r < y, plus=np.hypot(x - 350, y - 822) < 31 + r + 4, wheel=np.hypot(x - 364, y - 7 - 152) < 22 + r, edge=x < 6 or x > 396).items() if t]
        if hit: print('NEAR', c['name'], round(x), round(y), hit)

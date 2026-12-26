"""Map tab, v8: the new globe under the unchanged chrome. Everything shared by q_map_tab_1 .. _8."""
import q_air                                                 # more air after a figure that ends in 1
import q_globe
from y_map_tab_common import *
from q_globe import *
OUT = '/mnt/project-files/mockups/v9/map-tab/'; V7 = '/mnt/project-files/mockups/v7/map-tab/'; SCRATCH = '/home/user/v2/out/v9/map-tab/'

def one_glass(s):
    """The map close up: every piece of glass is the sea's navy, also where the bar lies over green Brazil or the wheel button over yellow Spain."""
    import q_kit_glass as GL; s.page_tone = tuple(float(v) for v in GL.NAVY); return s


def tokyo(s):
    """Japan's one marker beside a newly added Australia: the app's own marker (the older helper of this name drew an earlier one with a heavier edge)."""
    x, y, *_ = s.globe.project(35.68, 139.69); marker(s, float(x) / 3, float(y) / 3)


PROVINCE = {'Toronto': 'ON', 'Ottawa': 'ON', 'Montréal': 'QC', 'Québec': 'QC', 'Halifax': 'NS', 'Banff': 'AB', 'Vancouver': 'BC', 'Victoria': 'BC'}


# Vancouver and Seattle lie 11 points apart when the map is pinched in, less than a marker is high: their markers step apart, each on its own side of the border.
import y_map_tab_common as _Y
APART = {'Vancouver': (50.1, -122.9), 'Seattle': (47.0, -122.2)}; _true = _Y.cities
def fanned(): return [dict(c, lat=APART[c['name']][0], lon=APART[c['name']][1]) if c['name'] in APART else c for c in _true()]
_Y.cities = fanned


_seat = seat
def seat(names):
    """As in y_map_tab_common, and one thing more. The Bahamas are too small to be seen as land also at this distance: the ringed dot of the resting globe stays, and the marker's tip stands on it."""
    names = _seat(names); draw = b_common._markers; small = {c['name'] for c in cities() if c['country'] == 'BHS'} & set(names)
    if not small: return names
    rest = seated(names - small)
    def go(s, how, skip=None):
        if skip == 'BHS' or not SPLIT < s.globe.R < 1900: return draw(s, how, skip)
        rest(s, how, skip)
        for c in cities():
            if c['name'] not in small: continue
            x, y, v, z = s.globe.project(c['lat'], c['lon']); x, y = float(x) / 3, float(y) / 3; k = s.c
            if v: k.drawCircle(x + .5, y + 1, 4.7, paint(0xFF000510, .45, blur=1.4)); k.drawCircle(x, y, 4.5, paint(WHITE)); k.drawCircle(x, y, 3.15, paint(COL['NA'])); s.changed(); marker(s, x, y)
    b_common._markers = go; return names


def fair(cam=None, gap=24, skip=(), extra=(), leave=(), reach=(12.5, 18.), box=(12, 390, 780)):
    """Which places get a marker close up. As spaced(), and one more rule: every state and province in sight that is filled and has cities gets one marker,
    as long as two markers do not touch (reach = how far apart two heads must be, across and down). Then more cities wherever `gap` points are free."""
    from scipy.optimize import milp, LinearConstraint, Bounds
    cam = cam or CAMERA; g = Globe(1206, 2622, **cam); P = []
    old = spaced(cam, NAMES | set(extra), gap=gap)
    for c in fanned():
        x, y, v, z = g.project(c['lat'], c['lon']); x, y = float(x) / 3, float(y) / 3; k = c['state'] or PROVINCE.get(c['name']) or c['country']
        if v and z > .06 and box[0] < x < box[1] and 130 < y < box[2] and c['country'] not in skip and c['name'] not in leave: P.append((x, y, c, k))
    here = [q for q in P if q[2]['country'] in ('USA', 'CAN')]; rest = [q for q in P if q not in here and q[2]['name'] in old]
    hit = lambda a, b: ((a[0] - b[0]) / reach[0]) ** 2 + ((a[1] - b[1]) / reach[1]) ** 2 < 1
    here = [q for q in here if not any(hit(q, r) for r in rest)]; n = len(here); A, up = [], []
    for k in {q[3] for q in here}: A.append([float(q[3] == k) for q in here]); up.append(1)
    for i in range(n):
        for j in range(i):
            if hit(here[i], here[j]): r = np.zeros(n); r[i] = r[j] = 1; A.append(r); up.append(1)
    w = np.array([100 + 90 * (q[2]['name'] in ('Chicago', 'New York') or q[3] in ('BC', 'WA', 'CA')) + 6 * (q[2]['name'] in old) + 2 * len(q[2]['years']) for q in here]); keep = list(rest)
    if n: x = milp(-w, constraints=LinearConstraint(np.array(A), -np.inf, up), integrality=np.ones(n), bounds=Bounds(0, 1)).x; keep += [q for q, v in zip(here, x) if v > .5]
    for q in sorted(here, key=lambda q: (q[2]['name'] not in NAMES, -len(q[2]['years']), q[2]['name'])):
        if q not in keep and all(np.hypot(q[0] - a[0], q[1] - a[1]) >= gap for a in keep): keep.append(q)
    print('   fair:', len(keep), 'markers; filled but too small for one:', sorted({q[3] for q in P if q[2]['country'] in ('USA', 'CAN')} - {q[3] for q in keep})); return {q[2]['name'] for q in keep}

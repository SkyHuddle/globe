"""The home ball for store picture 1, 1500 px across and alone on transparent, and where its markers stand (in radii from the middle). Both are kept under q_globe's VERSION, so a new
light never leaves the old ball here. flock /tmp/globe.lock python3 screens9/q_store_ball.py"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import q_globe as G, numpy as np, json, os
from PIL import Image
D = '/home/user/v2/out/v9/app-store/'; SIZE = 1500
def files(): return D + f'ball-v{G.VERSION}.png', D + f'ball-v{G.VERSION}-marks.json'
def lone_ball():
    """(RGBA picture, [(u, v, n), ...]). On yellow a blue halo looks grey, so there is none: glow and halo 0."""
    f, m = files()
    if not os.path.exists(f): Image.fromarray(G.ball(SIZE, glow=0, halo=0)).save(f)
    if not os.path.exists(m): g = G.Globe(1206, 2622, **G.CAMERA); json.dump([[(x * 3 - g.cx) / g.R, (y * 3 - g.cy) / g.R, int(n)] for x, y, n in G.groups(g)], open(m, 'w'), default=float)
    return np.asarray(Image.open(f).convert('RGBA')), json.load(open(m))
if __name__ == '__main__': a, m = lone_ball(); print(a.shape, m)

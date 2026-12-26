"""The home ball, 1500 px across, alone on transparent, in today's LOOK, and where its markers stand (in radii from the middle). The globe's own picture cache is not touched."""
import q_globe as G, numpy as np, json
from PIL import Image
Image.fromarray(G.ball(1500, glow=0, halo=0)).save('/tmp/store/ball.png')
g = G.Globe(1206, 2622, **G.CAMERA); M = [((x * 3 - g.cx) / g.R, (y * 3 - g.cy) / g.R, n) for x, y, n in G.groups(g)]; json.dump([[float(a), float(b), int(n)] for a, b, n in M], open('/tmp/store/marks.json', 'w')); print(M)

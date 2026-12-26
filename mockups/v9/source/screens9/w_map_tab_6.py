"""Map tab 6: nobody's map yet. The whole world in its own colours, one warm question, one invitation that points at the plus."""
from w_map_tab_common import *
from b_common import _free
g = Globe(1206, 2622, **CAMERA); g._cam = dict(CAMERA); s = Screen(); s.globe = g
f = SCRATCH + 'empty.npy'
if not os.path.exists(f): np.save(f, np.asarray(g.render([], []))); _free()
a = np.load(f)[..., :3].astype(np.float32); lum = a.mean(-1, keepdims=True); s.blit(np.clip(lum + (a - lum) * 1.12, 0, 255).astype(np.uint8), 0, 0); space(s)
put(s, 'Where have you been?', 201, 92, 'headline', align='center'); put(s, 'Add a place and its country lights up', 201, 117, 'caption', T.rgba(WHITE, .86), 'center')
toast(s, 'Add your first place', tail_to=3.25)
chrome(s, 0); save(s, OUT + '06-empty.png')

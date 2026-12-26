"""Map tab 6: nobody's map yet. The Earth in its own colours, one question, one real button (the wall of countries), and the same message as first-launch/05b with its tail on the plus."""
from y_map_tab_common import *
g = Globe(1206, 2622, **CAMERA); g._cam = dict(CAMERA); s = Screen(); s.globe = g
a = np.load(SCRATCH + 'empty.npy')[..., :3].astype(np.float32); lum = a.mean(-1, keepdims=True); s.blit(np.clip(lum + (a - lum) * 1.12, 0, 255).astype(np.uint8), 0, 0); space(s)
put(s, 'Where have you been?', 201, 92, 'headline', align='center'); put(s, 'Every place you add lights up its country', 201, 117, 'caption', T.rgba(WHITE, .86), 'center')
x, y, w, h = toast(s, 'Add a place', 'Tap the plus and type its name', 'chevron', tail_to=(346 - 20) / (268 / 3) - .5)      # word for word first-launch/05b
chrome(s, 0); primary_button(s, 'Pick your countries', MARGIN, y - 10 - 50, CONTENT_W)
save(s, OUT + '06-empty.png')

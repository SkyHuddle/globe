"""Pull a pin, v7: render the three globes this flow needs that were not cached before, once, one after the other."""
from y_pull_a_pin_common import *
from b_common import _free
aus(); _free(); aus(('AUS',)); _free(); aus((), ZOOM, 'zoom3-'); _free()
g = Globe(1206, 2622, **AUS_CAMERA)
for n, p in dict(syd=SYDNEY, tok=(35.7, 139.7), png=(-10, 150), nz=(-41, 175), tas=(-43, 147)).items(): print(n, [round(v / 3) for v in g.project(*p)[:2]])
s = Screen(); s.blit(aus((), ZOOM, 'zoom3-')[1]); s.save(SCRATCH + 'zoom.png')

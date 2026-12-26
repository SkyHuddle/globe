"""Map tab 4: the moment "23 states" is tapped. A pressed capsule under the number, nothing else; the passport opens on its United States page."""
from y_map_tab_common import *
seat(spaced()); s = globe_screen(counts=None); wheel_button(s)
p = capsule(201 - 54, 59, 108, 68); s.c.drawPath(p, paint(WHITE, .20)); s.changed()
counts_row(s); chrome(s, 0); save(s, OUT + '04-count.png')

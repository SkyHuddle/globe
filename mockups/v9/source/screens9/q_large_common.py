"""The largest ordinary text size (about 135%). Type grows; pictures, icons and the outer margin stay; what no longer fits side by side moves underneath."""
import q_globe
from q_places_list_common import *
import q_places_common as Q, u_kit as K
OUT = '/mnt/project-files/mockups/v9/large-text/'; BIG = 1.35; _norm = {k: v['size'] for k, v in K.TYPE.items()}


def grow(z=BIG):
    """Every size of the kit times z; the screen title and the big counts a little less, as on the phone itself."""
    for k, v in K.TYPE.items(): v['size'] = _norm[k] * (min(z, 1.27) if k in ('title', 'display') and z > 1 else z)


def chrome_(s, sel):                                         # the system keeps tab bar labels at one size and shows a big copy while you press
    grow(1); chrome(s, sel); grow()


def pill(s, label, x, y, h=52, turn=90):
    w = 20 + wide(label, 'caption', True) + 10 + 16 + 18; x -= w; glass(s, x, y, w, h); put(s, label, x + 20, y + h / 2 + 7.2, 'caption', strong=True); icon(s, 'caret-right', x + w - 26, y + h / 2 + .4, 17, WHITE, weight='bold', rotate=turn); s.changed(); return x

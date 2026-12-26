"""map-tab/06-empty on the lit globe and sky: q_map_tab_6's own screen, unchanged."""
from p_globe_use import *
from q_map_tab_6 import *
if __name__ == '__main__':
    s = globe_screen(CAM, counts=None, markers=None, visited=(), states=())
    put(s, 'Where have you been?', 201, 97, 'headline', align='center'); put(s, 'Every place you add lights up its country', 201, 120, 'caption', T.rgba(WHITE, .86), 'center')
    x, y, w, h = toast(s, 'Add a place', 'Tap the plus and type its name', tail_to=PLUS)
    chrome(s, 0); primary_button(s, 'Pick your countries', MARGIN, y - 12 - 50, CONTENT_W); save(s, OUT9 + 'after-06-empty.png')

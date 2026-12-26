"""Map tab 6: nobody's map yet. The same lit ball in slate and deep blue, one question, one real button, and the message that points at the plus."""
from q_map_tab_common import *
CAM = dict(CAMERA, cy=CAMERA['cy'] - 90)
if __name__ == '__main__':
    s = globe_screen(CAM, counts=None, markers=None, visited=(), states=())
    put(s, 'Where have you been?', 201, 97, 'headline', align='center'); put(s, 'Every place you add lights up its country', 201, 120, 'caption', T.rgba(WHITE, .86), 'center')
    x, y, w, h = toast(s, 'Add a place', 'Tap the plus and type its name', tail_to=PLUS)
    chrome(s, 0); primary_button(s, 'Pick your countries', MARGIN, y - 12 - 50, CONTENT_W); save(s, OUT + '06-empty.png')

"""map-tab/02-country on the lit globe and sky: q_map_tab_2's own screen, unchanged."""
from p_globe_use import *
from q_map_tab_2 import *
if __name__ == '__main__':
    names = fair(CAM, skip=('MEX',), extra=('Cleveland', 'San José'), gap=30, leave=('Tucson', 'Marfa')); s = lifted(CAM, 'MEX', names); counts_row(s); wheel_button(s); near_chrome(s, names); assert count('MEX') == 10
    H = 160; card(s, 'mexico', MT.facts_line('mexico'), FLOAT_BOTTOM - H, H, 'Add a city', 'Open in Places'); chrome(s, 0); save(s, OUT9 + 'after-02-country.png')

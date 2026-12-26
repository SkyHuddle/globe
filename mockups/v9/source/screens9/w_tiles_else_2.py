"""Tiles elsewhere 2: first launch, the first minute after (w_first_launch_6.py) with map tiles."""
from w_tiles_else_bars import *

if __name__ == '__main__':
    s = Screen(); header(s, 'Add cities as you remember them'); ask1 = 'Add your first city'
    stack2(s, TOP, [('USA', '23 states · 1 city', True), ('CAN', ask1), ('MEX', ask1), 'GBR', 'FRA', 'ITA', 'BHS'])
    fade_bottom(s); chrome(s, 1); done(s, '06-places-first-minute-tiles.png')

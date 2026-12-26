"""First launch 6 (v7), the first minute after: Places with nineteen countries and one city.  python3 w_first_launch_6.py"""
from w_first_launch_places import *


def main():
    s = Screen(); header(s, 'Add cities as you remember them'); ask1 = 'Add your first city'
    stack(s, TOP, [('USA', '23 states · 1 city', None, True), ('CAN', ask1), ('MEX', ask1), 'GBR', 'FRA', 'ITA', 'BHS'])
    fade_bottom(s); chrome(s, 1); done(s, '06-places-first-minute.png')


if __name__ == '__main__': main()

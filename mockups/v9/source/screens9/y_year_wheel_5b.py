"""5b No dated place at all: the ring is there, calm and empty, and the one button leads to Places."""
from y_year_wheel_common import *


def main():
    s = Screen(); g, px = planet(CAM_WHOLE, ORDER, STATES); s.blit(px, 0, 0); space(s)
    pins(s, g, [c for c in WEEK_CITIES if c['name'] == 'Chicago'], h=14, bottom=540); counts_row(s, (19, 23, None)); put(s, 1, 317, 98, 'display', WHITE, 'center'); put(s, 'city', 317, 118, 'caption', T.rgba(WHITE, .86), 'center')
    wheel(s, None, []); put(s, 'Add a year to any place', 201, LINE - 22, 'body', WHITE, 'center'); put(s, 'and it shows up here', 201, LINE + 1, 'body', WHITE, 'center')
    hub_button(s, 'Add years'); closer(s); done(s, '05b-empty.png')
main()

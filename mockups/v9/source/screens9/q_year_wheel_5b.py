"""5b No dates at all: the ball is full, and the wheel holds one soft wedge with all 19. Two ways on, one line."""
from q_year_wheel_common import *
def empty(s, words=True):
    counts_row(s, (19, 23, None)); put(s, 1, 317, 98, 'display', WHITE, 'center'); put(s, 'city', 317, 118, 'caption', T.rgba(WHITE, .86), 'center')
    dial(s, None, [], waiting=ORDER, wait_deg=120.)
    if words: line(s, [('Add a year to see it here', 1)])
if __name__ == '__main__':
    s = planet_screen(ORDER, STATES, [c for c in WEEK_CITIES if c['name'] == 'Chicago']); empty(s)
    button(s, 'Add years', True, y=731); button(s, 'Look in my photos', y=789); closer(s); done(s, '05b-empty.png')

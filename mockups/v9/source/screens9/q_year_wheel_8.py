"""8 Add years: no detour through a list. The wheel sinks and the date sheet comes up in its place for the first country, and the ball shows which one is meant. Save or Not now goes
to the next; each answer sends its bead from the soft wedge to its year."""
from q_year_wheel_common import *
from q_year_wheel_5 import WAITING
from u_kit import *
from x_shared import date_sheet
if __name__ == '__main__':
    s = planet_screen([k for k in ORDER if k != 'CAN'], STATES, WEEK_CITIES, lon0=-80, lat0=44, numbers=False)
    behind(s)
    raised(s, 'CAN', ORDER)
    counts_row(s, (19, 23, len(WEEK_CITIES))); line(s, [('1 of 16', 1)], over='Add years')
    print('   sheet', date_sheet(s, 'Canada'), wide('When were you')); assert 'CAN' in WAITING; done(s, '08-add-a-year.png')

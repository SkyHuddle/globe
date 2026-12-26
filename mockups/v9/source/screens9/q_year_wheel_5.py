"""5 The first week: 19 countries ticked at first launch, three of them with a year. The other sixteen are not lost: they wait together on one soft wedge."""
from q_year_wheel_common import *
WAITING = [k for k in ORDER if k not in [c for _, c in DATED]]
if __name__ == '__main__':
    s = planet_screen(ORDER, STATES, WEEK_CITIES, stand={5: 'Chicago'}); counts_row(s, (19, 23, len(WEEK_CITIES))); assert (len(WEEK_CITIES), len(WAITING)) == (6, 16)
    dial(s, len(DATED) - 1, [(str(y), [CONT[k]]) for y, k in DATED], waiting=WAITING); y, k = DATED[-1]; line(s, [(NAME[k], 1)], over=f'New in {y}')
    key(s, lead=False); button(s, 'Add years', True); closer(s); done(s, '05-no-year-yet.png')

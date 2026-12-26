"""2 The first year, 2014. The wheel has been turned all the way back; the ball has spun to North America and almost emptied."""
from q_year_wheel_common import *
if __name__ == '__main__':
    y = 2014; s = year_screen(y, lon0=-88); counts_row(s, totals(y)); dial(s, YEARS.index(y), slots()); line(s, [(NAME[k], 1) for k in new_in(y)], over=f'New in {y}')
    key(s); button(s, f'Share {y}'); closer(s); done(s, '02-first-year.png')

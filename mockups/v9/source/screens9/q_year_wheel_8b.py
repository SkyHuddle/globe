"""8b Add years, one country after another, with a way past a country whose year is forgotten. Screen 8 exactly, but in the sheet the left button is "Skip": it
goes to the next country. "Not now" meant "end this", so it becomes "Stop" and moves to the sheet's corner, where things are closed. Years already saved stay.
The shared sheet (x_shared.date_sheet) is called as it is; only the word on its quiet button is changed for this call."""
from q_year_wheel_common import *
from u_kit import *
import x_shared as X


def run_sheet(s, place, **k):
    keep = X.quiet_button; X.quiet_button = lambda s_, label, *a, **kw: keep(s_, 'Skip', *a, **kw)
    try: x, y, w, h = X.date_sheet(s, place, **k)
    finally: X.quiet_button = keep
    bw = wide('Stop', 'body', True) + 36; bx, by = x + w - 12 - bw, y + 12; glass(s, bx, by, bw, 44, 22); put(s, 'Stop', bx + bw / 2, by + 28.1, 'body', WHITE, 'center', strong=True); return x, y, w, h


if __name__ == '__main__':
    s = planet_screen([k for k in ORDER if k != 'CAN'], STATES, WEEK_CITIES, lon0=-80, lat0=44, numbers=False)
    behind(s)
    raised(s, 'CAN', ORDER)
    counts_row(s, (19, 23, len(WEEK_CITIES))); line(s, [('1 of 16', 1)], over='Add years'); print('   sheet', run_sheet(s, 'Canada')); done(s, '08b-skip.png')

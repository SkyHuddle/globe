"""2 The first year, 2014."""
from y_year_wheel_common import *
CAM = dict(cx=603, cy=470 + 960, radius=960, lat0=24, lon0=-95, roll_deg=0)
def main(y=2014):
    s = Screen(); st = states_by(y); g, px = planet(CAM, new_in(y), st); s.blit(sink(px, 520, 598), 0, 0); space(s)
    pins(s, g, cities_by(y), gap=15, h=14); counts_row(s, totals(y)); wheel(s, YEARS.index(y), slots())
    names(s, [(NAME[k], 1) for k in new_in(y)], over=f'New in {y}'); play(s); closer(s); done(s, '02-first-year.png')
main()

"""4 Today: the globe whole, the year's line, the wheel, and one thing to do."""
from y_year_wheel_common import *
def main(y=2026):
    s = Screen(); g, px = planet(CAM_WHOLE, ORDER, STATES); s.blit(px, 0, 0); space(s)
    pins(s, g, CITIES, gap=24, h=10.8, bottom=540); counts_row(s, totals(y)); wheel(s, YEARS.index(y), slots())
    names(s, [('No new countries', 1), (f'{len(back_in(y))} return trips', 1)])
    hub_button(s, 'Share your years'); closer(s); round_button(s, 'arrow-counter-clockwise', 364, ENDS); done(s, '04-today.png')
main()

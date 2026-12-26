"""5 Countries ticked without a year: the same traveller, had Italy, Morocco and Costa Rica been ticked on the first launch."""
from w_year_wheel_common import *
LOOSE = ['CRI', 'MAR', 'ITA']
def main():
    s = Screen(); cs = [c for c in CITIES if c['country'] in LOOSE]; g, px = planet(CAM_WHOLE, LOOSE, []); s.blit(px, 0, 0); space(s)
    pins(s, g, cs, gap=20, bottom=540)
    put(s, len(LOOSE), 201, 98, 'display', WHITE, 'center'); put(s, 'countries without a year', 201, 118, 'caption', T.rgba(WHITE, .86), 'center')
    sl = [('Sometime', [CONT[k] for k in LOOSE])] + [(str(y), [CONT[k] for k in new_in(y) if k not in LOOSE]) for y in YEARS]
    wheel(s, 0, sl, loose=True); names(s, [(NAME[k], 1) for k in LOOSE]); hub_button(s, 'Add a year'); closer(s); done(s, '05-sometime.png')
main()

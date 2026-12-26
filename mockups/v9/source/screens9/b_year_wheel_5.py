"""5 Countries ticked without a year. The same traveller, had Italy, Morocco and Costa Rica been ticked on the first launch."""
from b_year_wheel_common import *
from kit.icons import icon
CAM = dict(cx=603, cy=150 * 3 + 590, radius=590, lat0=18, lon0=-36, roll_deg=0)
LOOSE = ['CRI', 'MAR', 'ITA']
def main():
    s = Screen(); cs = [c for c in CITIES if c['country'] in LOOSE]; g, px = planet(CAM, LOOSE, []); s.blit(sink(px, 500, 640), 0, 0)
    pins(s, g, cs, gap=20); counts(s, [3, 0, len(cs)])
    sl = [('Sometime', [CONT[k] for k in LOOSE])] + [(str(y), [CONT[k] for k in new_in(y) if k not in LOOSE]) for y in YEARS]
    wheel(s, 0, sl); names(s, [(NAME[k], CONT[k], 1) for k in LOOSE], y=590)
    t = 'Add a year to place these'; w = measure(t, size=16, weight='medium', width='normal'); x = 201 - (w + 16) / 2
    text(s, t, x, 619, size=16, weight='medium', width='normal', color=nav.SECOND); icon(s, 'caret-right', x + w + 11, 613.5, 12, nav.SECOND, weight='bold')
    play(s); ends(s); save(s, '05-sometime.png')
main()

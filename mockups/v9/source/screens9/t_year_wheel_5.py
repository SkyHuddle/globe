"""5 Countries ticked without a year. The same traveller, had Italy, Morocco and Costa Rica been ticked on the first launch."""
from t_year_wheel_common import *
from kit.icons import icon
CAM = dict(cx=603, cy=150 * 3 + 590, radius=590, lat0=18, lon0=-36, roll_deg=0)
LOOSE = ['CRI', 'MAR', 'ITA']
def main():
    s = Screen(); cs = [c for c in CITIES if c['country'] in LOOSE]; g, px = planet(CAM, LOOSE, []); s.blit(sink(px, 480, 610), 0, 0)
    pins(s, g, cs, gap=20); counts(s, [3, 0, len(cs)])
    sl = [('Sometime', [CONT[k] for k in LOOSE])] + [(str(y), [CONT[k] for k in new_in(y) if k not in LOOSE]) for y in YEARS]
    wheel(s, 0, sl); names(s, [(NAME[k], CONT[k], 1) for k in LOOSE], y=573)
    t = 'Add a year to place these'; st = dict(size=15, weight='semibold', width='normal'); w = measure(t, **st); W = w + 46; x = 201 - W / 2; y, h = 588, 38
    nav.dark_glass(s, x, y, W, h, shadow=0); nav._seen(s, 'add', x + 16, y + 12, w, 14, T.WHITE); text(s, t, x + 16, y + h / 2 + 5.2, **st); icon(s, 'caret-right', x + W - 18, y + h / 2, 12, T.WHITE, weight='bold')
    s.changed(); play(s); ends(s); save(s, '05-sometime.png')
main()

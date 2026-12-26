"""One sheet 2: the sheet pulled to half; the globe steps back until all of it stands above the list."""
from b_one_sheet_common import *
ROWS = [('PER', 'peru', 'Peru', 'November 2026'), ('MAR', 'morocco', 'Morocco', 'October 2026'), ('GBR', 'united_kingdom', 'United Kingdom', 'July 2026'), ('BRA', 'brazil', 'Brazil', 'May 2026')]
s = globe_screen(HALF_CAMERA, markers='groups'); wheel_button(s); sheet(s, 'half', subtitle='Latest first')
with clip_sheet(s, 'half'):
    y = 550
    for r in ROWS: bar(s, y, 90, *r); y += 99
save(s, OUT + '02-places-half.png')

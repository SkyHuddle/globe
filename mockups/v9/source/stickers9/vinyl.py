"""All 20 Real vinyl country stickers behind one call.

    import sys; sys.path.insert(0, '/home/user/v2/stickers9'); import vinyl
    vinyl.draw(canvas, 'japan', cx, cy, size)     # canvas scaled so 1 unit = 1 pt; size = sticker width in pt
    vinyl.COUNTRIES                                # 19 keys, in passport order
    vinyl.NAMES['united_states'] -> 'United States'
"""
import sys
sys.path.insert(0, '/home/user/v2/stickers9')
import style_b
import vinyl_americas, vinyl_mixed, vinyl_europe_west, vinyl_europe_central, vinyl_oceania

_MOD = {}
for m in (vinyl_americas, vinyl_mixed, vinyl_europe_west, vinyl_europe_central, vinyl_oceania):
    for c in m.COUNTRIES:
        _MOD[c] = m
for c in ('japan', 'mexico', 'peru'):
    _MOD[c] = style_b

VERSION = 9                    # raise it when any sticker's look changes; screens9/q_stickers_cache.py stamps every cached picture with it

COUNTRIES = ['united_states', 'canada', 'mexico', 'costa_rica', 'bahamas', 'colombia', 'peru', 'brazil',
             'united_kingdom', 'france', 'iceland', 'italy', 'spain', 'portugal', 'netherlands', 'germany', 'greece',
             'morocco', 'japan']
EXTRA = ['australia']          # drawn for the 20th-country moments; not among the sample traveller's 19
NAMES = {c: c.replace('_', ' ').title() for c in COUNTRIES + EXTRA}


def draw(canvas, country, cx, cy, size):
    return _MOD[country].draw(canvas, country, cx, cy, size)

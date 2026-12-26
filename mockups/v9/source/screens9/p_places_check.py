"""Contrast of every word on the new sea, measured on the ground under it (the drawn tile without its words), and a proof of all twenty tiles."""
from p_places_kit import *
from q_places_list_common import ALL
use(True); bright_tiles()
def lum(c): c = np.asarray(c, float) / 255; c = np.where(c <= .03928, c / 12.92, ((c + .055) / 1.055) ** 2.4); return c @ np.array([.2126, .7152, .0722])
def ratio(bg, a=1., fg=(255, 255, 255)):
    f = np.array(fg) * a + bg * (1 - a); return ((lum(f) + .05) / (lum(bg) + .05)).min()
s = Screen(402, 1930, 3); ground(s); L = [*ALL, 'australia']; low = []
for i, c in enumerate(L): map_tile(s, c, 8 + i * 96)
A = s.snapshot()[..., :3].astype(float)
for i, c in enumerate(L):
    y = 8 + i * 96 + 44; w = max(wide(tile_name(c), 'row'), wide(facts_line(c), 'caption')); bg = A[int((y - 22) * 3):int((y + 24) * 3), int((X + TX) * 3):int((X + TX + w) * 3)].reshape(-1, 3); low.append((round(ratio(bg), 2), c)); Q.bar_words(s, c, 8 + i * 96, facts_line(c))
print('tiles, white words, lowest:', sorted(low)[:5]); s.save('/tmp/places/all.png')
sea = np.array([MT._rgb(SEA), MT._rgb(FAR), MT._rgb(O.LIFT)]) * 255
for n, a, fg in (('years, quiet white .82', .82, (255,) * 3), ('city names .74', .74, (255,) * 3), ('sub .9', .9, (255,) * 3), ("today's red", 1, (0xFF, 0x5F, 0x6B)), ('lighter red', 1, (0xFF, 0x8F, 0x96))): print(n, [round(ratio(b[None], a, fg), 2) for b in sea])
s = uk_page([], show=False)[0] if 0 else newscreen(); y = Y0; country_card(s, 'united_kingdom', y, UK, '', show=False)
A = s.snapshot()[..., :3].astype(float); rows = A[int((y + 92) * 3):int((y + 88 + 9 * 44) * 3), int((X + 140) * 3):int((X + 188) * 3)]; q = rows.reshape(-1, 3); q = q[lum(q) < np.percentile(lum(q), 80)]; print('year column, ground', q.max(0), round(ratio(q, .82), 2))
print('white on red bin', round(ratio(np.array([[0xE5, 0x40, 0x4E]], float)), 2), 'ink on yellow', round((lum(np.array([255, 0xC5, 0x3D])) + .05) / (lum(np.array([0x14, 0x11, 0x0A])) + .05), 1), 'white on + Visit pill', round(ratio((sea * .84 + 255 * .16)[:2]), 2), 'white on row', round(ratio(np.array([[0x1D, 0x57, 0xA3]], float)), 2))

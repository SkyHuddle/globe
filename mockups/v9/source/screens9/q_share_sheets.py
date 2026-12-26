"""The sticker sheets: all time (on three test grounds and the chosen one), 2026, 2025 (for the "New" tag), first week. v9: no strip, 2025 in coral, packed again."""
from q_share_common import *
import vinyl
from passport.data import VISITS
KEY = dict(USA='united_states', CAN='canada', MEX='mexico', CRI='costa_rica', BHS='bahamas', COL='colombia', PER='peru', BRA='brazil', GBR='united_kingdom', FRA='france', ISL='iceland', ITA='italy', ESP='spain', PRT='portugal', NLD='netherlands', DEU='germany', GRC='greece', MAR='morocco', JPN='japan')
# v9: no picture carries the continent strip; its room is the stickers'. Every arrangement was packed again for the new outlines (q_share_pack with WHOLE: no sticker covers another,
# only white rims may touch) and then refined (q_share_pack.refine; its regions are in out/v9/share/refine_v9c.py). kept(name) reads out/v9/share/pack_v9c_<name>.json and stops if one pixel of a drawing is covered.
def kept(name):
    import q_share_pack as K; L = [tuple(q) for q in json.load(open(D + f'pack_v9c_{name}.json'))]; c = K.hidden(L); assert not c, (name, 'drawing covered, px', c); print('   ', name, 'nothing covered'); return L

def all_time(bg=COL['EU'], f=OUT + 'picture-all-time.png', story=False):
    ink = WHITE if bg == NIGHT else INK; s = canvas(bg); head_all(s, 19, 'countries', 'Still packs\nthe night before.', ink, STORY_DY * story); lid(s, kept('alls' if story else 'allp'), SHADE[bg])
    foot(s, '23 states · 164 cities', 'Skyler', ink, INK, STORY_FOOT if story else FOOT_Y); return s.save(f)

def tag_on(s, L, k, dx, dy, tilt, z=1.15):
    """Half on the sticker's white rim, half beside it, where it covers no part of the drawing. dx, dy: from the sticker's middle, in its own width and height."""
    _, x, y, w, t = next(q for q in L if q[0] == k); im = raw(k); h = w * im.height / im.width; a = math.radians(t); u, v = dx * w, dy * h
    new_tag(s, (x + u * math.cos(a) - v * math.sin(a)) / 3, (y + u * math.sin(a) + v * math.cos(a)) / 3, tilt, z)

def year(yr, line, bg, places, f, lay, new=(), story=False, z=1.15):
    """bg: the year's colour on the wheel, which is that of the countries new that year; for a year with none, the continent with the most countries in it, and of two the one visited last."""
    s = canvas(bg); head_year(s, yr, len(places), line, INK, STORY_DY * story); L = kept(lay); assert {q[0] for q in L} == {KEY[k] for k in places}; lid(s, L, SHADE[bg])
    for k, dx, dy, tilt in new: tag_on(s, L, KEY[k], dx, dy, tilt, z)
    foot(s, places_line(yr), 'Skyler', INK, INK, STORY_FOOT if story else FOOT_Y); return s.save(f)

def places_line(yr):
    from scenes import world_data as WD
    C = [c for c in WD.cities(year=yr) if c['country'] != 'USA']; st = {c['state'] for c in WD.cities(year=yr) if c['state'] and c['state'] != 'IL'}; print('   ', yr, sorted({c['country'] for c in C}), len(WD.cities(year=yr)), st)
    return f'{len(st)} states · {len(WD.cities(year=yr))} cities' if st else f'{len(WD.cities(year=yr))} cities'

def y2026(f=OUT + 'picture-2026.png', story=False): return year(2026, 'The plants survived.', COL['SA'], ('ISL', 'MEX', 'BRA', 'GBR', 'MAR', 'PER'), f, 'y26s' if story else 'y26p', story=story)
def y2025(f=OUT + 'picture-2025.png', story=False):
    """Coral: Costa Rica and the Bahamas were new that year, as on the wheel."""
    return year(2025, 'Sand in every pocket.', COL['NA'], ('CRI', 'PRT', 'BHS', 'DEU'), f, 'y25s' if story else 'y25p', new=(('CRI', .485, .365, -7), ('BHS', .375, -.37, 6)), story=story, z=.95 if story else 1.15)
def week(f=OUT + 'picture-first-week.png', story=False):
    bg = COL['NA']; s = canvas(bg); head_all(s, 3, 'countries', 'It starts\nwith one suitcase.', INK, STORY_DY * story); lid(s, kept('w3s' if story else 'w3p'), SHADE[bg])
    foot(s, '6 cities', None, INK, INK, STORY_FOOT if story else FOOT_Y); return s.save(f)
def stories():
    """The same pictures for a story app, which lays its own controls over the top 250 px and the bottom 340 px: nothing to be read lies there."""
    for g, n in ((all_time, 'all-time'), (y2026, '2026'), (y2025, '2025'), (week, 'first-week')): print(g(f=OUT + f'story-{n}.png', story=True))
def grounds(f=OUT + '00-ground-tests.png'):
    """Three grounds side by side, large; under each the size it has while a thumb is moving."""
    from kit.canvas import linear
    T3 = (('Near-black', NIGHT), ('Passport cream', CREAM), ('Sunflower (Europe leads)', COL['EU'])); I = []
    for n, bg in T3: p = D + f'_g_{n[:4]}.png'; all_time(bg, p); I.append(Image.open(p).convert('RGB'))
    S = Screen(1000, 752, 3, bg=0xFF8C8E94); c = S.c
    for i, ((n, bg), im) in enumerate(zip(T3, I)):
        x = 24 + i * 324; W, H = 304, round(304 * 16 / 9); q = np.dstack([np.asarray(im.resize((W * 3, H * 3), Image.LANCZOS)), np.full((H * 3, W * 3), 255, np.uint8)]); S.blit(q, x, 24)
        say(S, n, x, 24 + H + 28, 17, INK); z = 62; h = round(z * 16 / 9); q = np.asarray(im.resize((z * 3, h * 3), Image.LANCZOS)); S.blit(q, x, 24 + H + 44)
        for k, l in enumerate({'Nea': ('Strongest rims, but most rivals', 'post a dark card, and it goes', 'quiet in a dark feed.'), 'Pas': ('The gentlest. White rims sink', 'into the paper, and in a white', 'feed the picture has no edge.'), 'Sun': ('Seen first at any size. Rims stay', 'crisp, black type stays strong,', 'and it is our colour for Europe.')}[n[:3]]): say(S, l, x + z + 12, 24 + H + 62 + k * 18, 13.5, INK, 'normal', 'medium')
    S.changed(); return S.save(f)
if __name__ == '__main__':
    for n in sys.argv[1:]: print(globals()[n]())

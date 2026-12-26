"""Map tab 7: zoomed in until Portugal fills the screen. Its six cities have names; the globe button takes you back out."""
from w_map_tab_common import *
from r2_04_zoom_country import pin_big
import w_map_tab_zoom as Z
from u_kit import *
LABEL = {'Lisbon': (14, -10, 'left', 'row'), 'Sintra': (-1, -26, 'center', 'body'), 'Porto': (13, -9, 'left', 'body'), 'Coimbra': (13, -9, 'left', 'body'), 'Évora': (0, 20, 'center', 'body'), 'Lagos': (13, -9, 'left', 'body'), 'Seville': (-12, -8, 'right', 'caption')}


def halo(s, t, x, y, style, align):
    st = dict(TYPE[style]); w = wide(t, style); x0 = {'left': x, 'center': x - w / 2, 'right': x - w}[align]
    if style == 'body': st['weight'] = 'bold'
    for a, r in ((.70, 3.0), (.85, 1.2)):                     # a soft dark plate the shape of the words
        l = skia.Paint(ImageFilter=skia.ImageFilters.DropShadowOnly(0, .4, r, r, skia.ColorSetARGB(int(a * 255), 10, 14, 22)))
        for _ in range(2): s.c.saveLayer(None, l); text(s, t, x0, y, **st); s.c.restore()
    text(s, t, x0, y, **st); s.changed()


f = SCRATCH + 'portugal.png'
if os.path.exists(f):
    s = Screen(); from PIL import Image; s.blit(np.asarray(Image.open(f).convert('RGB')), 0, 0)
else: s = Z.land(); s.save(f)
c = s.c; clear = T.rgba(GROUND, 0)
c.drawRect(skia.Rect.MakeWH(402, 176), paint(shader=linear(0, 0, 0, 176, [GROUND, T.rgba(GROUND, .96), T.rgba(GROUND, .84), clear], [0, .45, .66, 1])))
c.drawRect(skia.Rect.MakeLTRB(0, 770, 402, 874), paint(shader=linear(0, 770, 0, 874, [clear, T.rgba(GROUND, .5)], [0, 1]))); s.changed()
put(s, 'Spain', 338, 395, 'body', T.rgba(INK, .80), 'center')
cs = sorted([q for q in cities() if q['name'] in LABEL], key=lambda q: -q['lat']); pt = [q for q in cs if q['country'] == 'PRT']; assert len(pt) == 6 == count('PRT')
for q in cs:
    x, y = Z.P(q['lat'], q['lon']); q['xy'] = float(x) / 3, float(y) / 3; far = q['country'] != 'PRT'
    pin_big(s, *q['xy'], r=8.4 if q['name'] == 'Lisbon' else 6 if far else 7.2, fill=0xFFD9D7CF if far else 0xFFFFFFFF)
s.changed()
for q in cs: dx, dy, a, z = LABEL[q['name']]; halo(s, q['name'], q['xy'][0] + dx, q['xy'][1] + dy, z, a)
put(s, 'Portugal', 201, 92, 'headline', align='center'); put(s, '6 cities · Dec 2025', 201, 115, 'caption', T.rgba(WHITE, .86), 'center')
glass(s, 16, 70, 68, 44); icon(s, 'caret-left', 35, 92, 17, WHITE, weight='bold'); icon(s, 'globe-hemisphere-west', 58, 92, 25, WHITE, weight='fill'); s.changed(); chrome(s, 0); save(s, OUT + '07-zoom-country.png')

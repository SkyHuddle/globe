"""04 Found: 38 places, grouped by country, everything ticked. 05: the end of the same list, "Were you here?", nothing ticked."""
from q_photos_common import *


def buttons(s, y0=752, y1=794):
    fade_bottom(s, y0, y1); w = wide('Not now', 'body', True) + 40; quiet_button(s, 'Not now', MARGIN, FOOT, w); primary_button(s, f'Add {N} places', MARGIN + w + 8, FOOT, CONTENT_W - w - 8)


def found():
    s = Screen(); ground(s); y = 171
    for k in ('peru', 'morocco', 'united_kingdom'): y = group(s, k, y) + QP.GAP
    put(s, f'{N} places', MARGIN, 97, 'title'); put(s, 'in your photos', MARGIN, 133, 'title'); put(s, f'In {COUNTRIES_N} countries. Untick any that are wrong.', MARGIN, 157, 'caption', TEXT_2)
    buttons(s, 774, 789); finish(s, '04-found.png')


MT_SLATE = 0xFF000000 | int(''.join('%02X' % int(round(float(v) * 255)) for v in np.ravel(MT.slate())), 16)
THUMB = 44                                                  # the small map at the end of a doubtful row
# two countries this traveller has not been to: shape by number, colour the slate of all land not visited; where_map lights their edge
for _k, _iso, _n in (('ireland', 'IRL', '372'), ('switzerland', 'CHE', '756')):
    MT._ISO[_k] = _iso; MT._WID.setdefault(_iso, _n); MT.CONTINENT_COLOUR[_k] = QP.hexa(QP._dark(COL['EU'], .55))


def where_map(s, k, at, cx, cy, d=THUMB, new=False):
    """Where it would go: the country, whole, in its own small piece of the map, with a marker that is not filled in yet.
    new: a country not visited before. It is slate like all such land, with a bright edge and a glow in its continent's colour, as a country under the pin is (pull-a-pin/02)."""
    R = [p[0] for p in MT._own(k)]; m = R[0]; R = [r for r in R if abs(r[:, 0].mean() - m[:, 0].mean()) < 8 and abs(r[:, 1].mean() - m[:, 1].mean()) < 8]; lo0, la0 = np.min([r.min(0) for r in R], 0); lo1, la1 = np.max([r.max(0) for r in R], 0)
    q = float(np.cos(np.radians((la0 + la1) / 2))); r = 4.7; x, y = cx - d / 2, cy - d / 2
    for z in np.geomspace(60, 1, 400):                       # the country and its marker together fill the piece, 4 clear all round
        a, b, e, f = (lo0 * q * z, lo1 * q * z, -la1 * z, -la0 * z); mx, my = at[1] * q * z, -at[0] * z; a, b, e, f = min(a, mx - r - 1), max(b, mx + r + 1), min(e, my - r * 3.28 - 1), max(f, my)
        if b - a <= d - 8 and f - e <= d - 8: break
    z = float(z); la, lo = -float(e + f) / 2 / z, float(a + b) / 2 / q / z; q_ = float(np.cos(np.radians(la))); lo = at[1] - (at[1] - lo) * q / q_
    MT._lay(s, MT._cached((k, f'-qwhere{d}', round(la, 3), round(lo, 3), round(z, 3), MT.CONTINENT_COLOUR[k]), lambda: MT._map(k, d, d, la, lo, z, d / 2, d / 2, 1.4)[0]), x, y, d, d, 12, 0)
    if new:
        P = skia.Path(); c = s.c
        for r_ in R: P.addPoly([skia.Point(float(cx + (a - lo) * q_ * z), float(cy - (b - la) * z)) for a, b in r_], True)
        c.save(); c.clipPath(rrect(x, y, d, d, 12), True); c.drawPath(P, paint(COL['EU'], .55, stroke=7, blur=2.6)); c.drawPath(P, paint(MT_SLATE)); c.drawPath(P, paint(WHITE, .10)); e = paint(COL['EU'], stroke=1.7); e.setPathEffect(skia.CornerPathEffect.Make(4)); c.drawPath(P, e); c.restore(); s.changed()
    u, v = cx + (at[1] - lo) * q_ * z, cy - (at[0] - la) * z; c = s.c; c.save(); c.translate(u, v); p = drop_path(r); c.drawPath(p, paint(0xFF14161B, .55)); c.drawPath(p, paint(0xFF14161B, .9, stroke=2.8)); c.drawPath(p, paint(WHITE, stroke=1.4)); c.restore(); s.changed()


def doubt_row(s, y, name, where, why, picture, k, at, line):
    """The same row as a sure find: its photo in full colour, its place, its year. Only the ring is empty and the marker hollow."""
    find_row(s, y, name, why, picture, False, WHITE, line=line, end=RIGHT - 12, ground_=NAVY, lit=True)
    put(s, where, MARGIN + TX + wide(name, 'body', True) + 6, y + ROWH / 2 - 2.6, 'caption', T.rgba(WHITE, .82)); where_map(s, k, at, RIGHT - 12 - THUMB / 2, y + ROWH / 2, new=k in ('ireland', 'switzerland'))


def doubtful():
    s = Screen(); ground(s); y = group(s, 'canada', 110)
    put(s, f'{N} places in your photos', MARGIN, 89.5, 'headline')
    put(s, 'Were you here?', MARGIN, y + 44, 'headline'); put(s, 'Tick the ones that count', MARGIN, y + 67, 'caption', TEXT_2); y += 81
    h = len(DOUBT) * ROWH + 12; card = rrect(MARGIN, y, CONTENT_W, h, RADIUS.card); QP.sea_card(s, y, h); s.c.save(); s.c.clipPath(card, True); s.c.drawPath(card, paint(WHITE, .16, stroke=1.4)); s.c.restore(); s.changed()
    for i, d in enumerate(DOUBT): doubt_row(s, y + 6 + i * ROWH, *d, line=i > 0)
    put(s, 'Chicago is home, so it is left out', 201, y + h + 25, 'caption', TEXT_2, 'center'); print('list ends', y + h); buttons(s, 784, 796); finish(s, '05-were-you-here.png')


if __name__ == '__main__': found(); doubtful()

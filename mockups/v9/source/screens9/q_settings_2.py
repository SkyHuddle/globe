"""02 What is a country?: the one rule, in plain words."""
from q_settings_common import *
from passport.util import _area, world


def para(s, lines, x, y, col=T.rgba(WHITE, .86), lead=22):
    for i, t in enumerate(lines): put(s, t, x, y + i * lead, 'body', col)
    return y + (len(lines) - 1) * lead


def swatch(s, i, col, x, y, w, h, box=None, only=None, dot=False, line=1.4, least=1.5):
    """A small piece of the map for a place the tiles do not know: `i` is its number in the world outlines."""
    P = [p for p in Q._fine_world()[i] if only is None or only(p[0])]; R_ = [p[0] for p in P]; a = np.min([r.min(0) for r in R_], 0); b = np.max([r.max(0) for r in R_], 0); la, lo = (a[1] + b[1]) / 2, (a[0] + b[0]) / 2; q = float(np.cos(np.radians(la)))
    k = min((w - 26) / ((b[0] - a[0]) * q), (h - 14) / (b[1] - a[1])); c = s.c; c.save(); c.clipPath(rrect(x, y, w, h, 12), True)
    c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(shader=linear(0, y, 0, y + h, [0xFF13508F, 0xFF0F3C78])))
    p = skia.Path()
    for r in R_: p.addPoly([skia.Point(float(x + w / 2 + (u - lo) * q * k), float(y + h / 2 - (v - la) * k)) for u, v in r], True)
    # as on our large maps, inlets too narrow to show are filled and the white edge follows that shore (here a creek is only a knot of white line)
    H_, W_ = round(h * 3), round(w * 3); a = np.zeros((H_, W_, 4), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(W_, H_, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, W_ * 4); m = f.getCanvas(); m.scale(3, 3); m.translate(-x, -y)
    m.drawPath(p, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF)); f.flushAndSubmit(); del f; A = Q._shut(a[..., 3].astype(np.float32) / 255, 1.3); A = np.maximum(A, ndi.binary_fill_holes(A > .5))
    lab, n = ndi.label(A > .5); size = np.bincount(lab.ravel()); A = A * (size[lab] >= least * 9); E = Q._edge(A, line * 2)
    c.drawPath(p, paint(0xFF1874B6, stroke=9, blur=4)); rgb = np.array([col >> 16 & 255, col >> 8 & 255, col & 255], np.float32); T_ = np.maximum(A, E); out = np.dstack([(rgb * A[..., None] + 255 * np.clip(T_ - A, 0, 1)[..., None]) , T_ * 255])
    im = skia.Image.fromarray(np.ascontiguousarray((out + .5).clip(0, 255).astype(np.uint8)), skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType); c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True)); c.restore(); c.drawPath(rrect(x + .5, y + .5, w - 1, h - 1, 11.5), paint(WHITE, .14, stroke=1)); s.changed()


def draw():
    s = page('What is a country?', back=True); x, r = X + 16, RIGHT - 16
    # 197, as many dots: the 193 members, and four rings
    y = 124; h = 267; sea_card(s, y, h); edge(s, y, h); figure_line(s, 197, 'countries', x, y + 56, WHITE)
    seq = [c for c, n in (('AF', 54), ('AS', 46), ('EU', 44), ('NA', 23), ('OC', 14), ('SA', 12)) for _ in range(n)]; assert len(seq) == 193
    seq += ['AS', 'AS', 'EU', 'EU']; n = 27; st = (r - x - 8.4) / (n - 1)
    for i, c in enumerate(seq):
        j = i if i < 193 else i + 1; cx, cy = x + 4.2 + (j % n) * st, y + 80 + (j // n) * 12.4
        s.c.drawCircle(cx, cy, 4.2 if i < 193 else 3.5, paint(COL[c]) if i < 193 else paint(WHITE, stroke=1.6))
    s.changed(); para(s, ['The 193 members of the United Nations,', 'and four more: Vatican City, Palestine,', 'Taiwan and Kosovo.'], x, y + h - 69)
    # territories
    y += h + 12; h = 224; card(s, y, h); put(s, 'Territories have their own line', x, y + 36, 'body', strong=True); w = (r - x - 20) / 3
    for k, (name, i, c, only) in enumerate((('Puerto Rico', '630', 'NA', lambda q: _area(q) > .05), ('Greenland', '304', 'NA', lambda q: _area(q) > 5), ('Hong Kong', '344', 'AS', None))):
        a = x + k * (w + 10); swatch(s, i, COL[c], a, y + 52, w, 66, only=only); put(s, name, a + w / 2, y + 138, 'caption', T.rgba(WHITE, .9), 'center')
    put(s, 'Add two and your count reads', x, y + 170, 'caption', SUB); put(s, '19 countries · 2 territories', x, y + 200, 'row'); 
    # states
    y += h + 12; h = 86; card(s, y, h); put(s, 'Fifty states stay fifty', x, y + 36, 'body', strong=True); put(s, 'Washington DC is on the map, not in the count', x, y + 61, 'caption', T.rgba(WHITE, .86))
    y += h; put(s, 'This list will not change under you', 201, y + 48, 'body', align='center', strong=True); put(s, 'Your count moves only when you add a place', 201, y + 72, 'caption', SUB, 'center'); print('ends', y + 76); return s


if __name__ == '__main__': save(draw(), OUT + '02-what-counts.png')

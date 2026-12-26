"""Stick it in yourself, inside the Passport tab. The booklet3 page rect (18, 119, 380, 702); tab bar and plus always at home.
Everything the v5 round drew well (held sticker, touch, landing outline, backing paper) is imported; the page is put back to its old height."""
import sys, json; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import b_stick_it_in_common as B5
from b_stick_it_in_common import *
P4.H = 583                                                    # v5 had stretched it to 623
import t_common as TC
SC6 = '/home/user/v2/out/v6/passport-tab/'; OUT6 = '/mnt/project-files/mockups/v6/passport-tab/'
load = lambda n: json.load(open(SC6 + n + '.json'))
FOOT = 702                                                    # also the paper's top edge: over the rim of the book, under the last row
GREY = 0xFF454B53                                             # quiet words on the paper

def tray(s, k='australia', cx=90, cy=794, w=95, tilt=-4, hole=True, sticker=True, holes=None):
    """Release paper, up from behind the tab bar and over the foot of the book. As in v5, with a smaller curl that stays clear of the button."""
    c = s.c; q = skia.Path(); T0 = 702                                            # the top edge bows a little: paper that was rolled
    q.moveTo(-10, 890); q.lineTo(-10, T0 + 7); q.quadTo(110, T0 - 5, 230, T0 + 1); q.quadTo(330, T0 + 6, 412, T0 - 1); q.lineTo(412, 890); q.close()
    fx, fy, ang = 386, T0 + 9, -42                                                # corner curl: fold line through (fx, fy)
    F = skia.Matrix().setRotate(ang).postTranslate(fx, fy); inv = skia.Matrix(); F.invert(inv); B = 900
    keep = skia.Path(); keep.addRect(skia.Rect.MakeLTRB(-B, -B, 0, B)); keep.transform(F); flat = skia.Op(q, keep, skia.PathOp.kIntersect_PathOp)
    for dy, b, a in ((-9, 17, .42), (-2, 4, .30)): shadow(s, flat, dy=dy, blur=b, alpha=a)
    c.drawPath(flat, paint(BACK)); c.save(); c.clipPath(flat, True)
    for i in range(-3, 13): c.drawLine(i * 44 - 40, 890, i * 44 + 123, T0 - 10, paint(0xFFDCE4EC, stroke=11))
    lin = lambda a, b, cs, st: skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(*a), skia.Point(*b)], cs, st))
    c.drawRect(skia.Rect.MakeLTRB(-10, T0 - 10, 412, T0 + 30), lin((0, T0 - 2), (0, T0 + 30), [0xB0FFFFFF, 0x38FFFFFF, 0x140A1420, 0x00000000], [0, .22, .5, 1]))      # it rises toward its edge
    c.drawPath(flat, paint(0x80FFFFFF, stroke=1.6)); c.save(); c.concat(F); c.drawRect(skia.Rect.MakeLTRB(-60, -B, 0, B), lin((-60, 0), (0, 0), [0x00FFFFFF, 0x66FFFFFF, 0x20000000], [0, .6, 1])); c.restore(); c.restore()
    mir = skia.Matrix(); mir.preConcat(F); mir.preScale(-.8, 1); mir.preConcat(inv); far = skia.Path(); far.addRect(skia.Rect.MakeLTRB(0, -B, B, B)); far.transform(F)
    flap = skia.Op(q, far, skia.PathOp.kIntersect_PathOp); lim = skia.Path(); lim.addRect(skia.Rect.MakeLTRB(-10, T0 - 40, 430, 850)); flap = skia.Op(flap, lim, skia.PathOp.kIntersect_PathOp); flap.transform(mir)
    c.save(); c.clipPath(flat, True); shadow(s, flap, dy=4, blur=5, alpha=.34); c.restore()
    c.save(); c.clipPath(flap, True); c.concat(F); c.drawRect(skia.Rect.MakeLTRB(-60, -B, 1, B), lin((-34, 0), (0, 0), [0xFFFFFFFF, 0xFFF3EEE2, 0xFFCFC8B8, 0xFFEFE9DC, 0xFFB9B2A2], [0, .3, .72, .9, 1])); c.restore()
    if hole:
        c.save(); c.translate(cx, cy); c.rotate(tilt); p = outline(k, w); c.drawPath(p, paint(0xFFFCFDFE)); c.save(); c.clipPath(p, True)      # the paper without its sticker: glossier, a step down at the top edge
        c.drawPath(skia.Path(p).makeTransform(skia.Matrix.Translate(0, 1.6)) if hasattr(p, 'makeTransform') else p, paint(0xFFC6D0DA, stroke=2.4)); c.drawLine(-60, 50, 40, -70, paint(0x66E3EAF0, stroke=16)); c.restore(); c.drawPath(p, paint(BACK_LINE, stroke=1)); c.restore()
    if sticker: stick(c, k, cx, cy, w, tilt)
    s.changed()

def end6(s, name, dark=False, dot=None, over=None):
    """Chrome last; `over` draws what is in the hand, above even the bar."""
    if dark:                                                  # pale paper behind the glass: tint under it, so bar and plus keep the look they have everywhere else
        x, y, w, h = TC.BAR; s.c.drawPath(rrect(x, y, w, h, h / 2), paint(GROUND, .86)); s.c.drawCircle(*TC.ADD_C, 31, paint(GROUND, .86))
    s.changed(); TC.chrome(s, 2, dot=dot); s.changed()
    if over: over(s.c); s.changed()
    status_bar(s); home_indicator(s, dark); print(s.save(OUT6 + name)); print('smallest', sorted({(round(z, 1), t) for t, _, z in WORDS})[:2], list(dict.fromkeys(P.RATIO))[:9])

def report(items, move={}, extra=(), foot=FOOT, skip=()):
    """Which name has anything over it, measured on the masks. extra: things lying on top, (label, key, x, y, w, tilt)."""
    from t_passport_tab_layout import big, ext
    I = [(k, k, x + move.get(k, (0, 0))[0], y + move.get(k, (0, 0))[1], w, t) for k, x, y, w, t in items if k not in skip] + list(extra); M = [big([i[1], *i[2:]]) for i in I]; out = []
    for a in range(len(I)):
        for b in range(a + 1, len(I)):
            v = int((M[a][2] & M[b][0]).sum())
            if v: out.append(f'{I[a][0]} name under {I[b][0]}: {v} pt2 of {int(M[a][2].sum())}')
    e = [ext(m[0]) for m in M[:len(M) - len(extra)]]; print('names covered:', out or 'none', '| wall box', min(i[0] for i in e), min(i[1] for i in e), max(i[2] for i in e), max(i[3] for i in e))

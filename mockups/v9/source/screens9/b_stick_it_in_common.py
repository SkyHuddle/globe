"""Stick it in, built out: the Countries page of the booklet with a hand-placed sticker wall, the backing-paper tray, a held sticker, the finger.
The booklet has no tab bar under it any more, so its page is 40 pt taller (bottom y 742 instead of 702)."""
import sys, json; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import p4_booklet_common as P4
P4.H = 623
import c_passport_common as K
from c_passport_common import *
from kit.icons import icon
SC5 = '/home/user/v2/out/v9/stickers/9/'; OUT5 = '/mnt/project-files/mockups/v5/stick-it-in/'
PINK = 0xFFFF7AB8; HINT = 0xFF5E584B

@lru_cache(None)
def body(k):
    a = skia.Image.open((SC5 if k == 'australia' else K.SC) + f'st_{k}.png').toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).copy()
    al = a[..., 3].astype(np.float32); a[..., 3] = (np.clip((al - 190) / 55, 0, 1) * 255).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()
K.body = body                                                                   # stick, tinted, outline_of look it up there
load = lambda n: json.load(open(SC5 + n + '.json'))
outline = lru_cache(None)(outline_of)

def page(n=None, shown=None):
    """The open Countries page. n: the big count."""
    s = new_screen(); page_frame(s, 2, 'United States', total=3)
    if n is not None: big_count(s, shown or n)
    return s

def wall(c, items, skip=(), move={}, flat=False):
    for k, x, y, w, t in items:
        if k in skip: continue
        dx, dy = move.get(k, (0, 0)); stick(c, k, x + dx, y + dy, w, t)

def capsule_btn(s, words, right=386, y=65, h=40, ic=None):
    """Dark glass capsule, right-aligned, twin of "Cover". Returns its left edge."""
    f = font(15, 100, 650); w = 18 + (22 if ic else 0) + ink_bounds(words, f).width() + 18; x = right - w; dark_glass(s, x, y, w, h, shadow=0); s.changed()
    if ic: icon(s, ic, x + 24, y + h / 2, 17, WHITE, weight='bold')
    put(s, words, x + 18 + (22 if ic else 0), y + h / 2 + 15 * CAP / 2, f, WHITE); return x

def round_btn(s, ic, cx, cy, d=40): dark_glass(s, cx - d / 2, cy - d / 2, d, d, shadow=0); s.changed(); icon(s, ic, cx, cy, 19, WHITE, weight='bold'); s.changed()

def hint(s, lines, col=HINT, y=199):
    for i, w in enumerate(lines): put(s, w, R, y + 17 * i, font(14, 100, 600), col, 'r')
    ratio('hint', col, CREAM)

# ---------- the backing paper ----------
TOP = 727
def tray(s, k='australia', cx=90, cy=794, w=95, tilt=-4, hole=True, sticker=True, holes=None):
    """Release paper lying over the foot of the book: printed stripes on the glossy side, a corner lifting at the top right."""
    c = s.c; q = skia.Path(); T0 = TOP                                            # the top edge bows a little: paper that was rolled
    q.moveTo(-10, 890); q.lineTo(-10, T0 + 7); q.quadTo(110, T0 - 5, 230, T0 + 1); q.quadTo(330, T0 + 6, 412, T0 - 1); q.lineTo(412, 890); q.close()
    fx, fy, ang = 379, T0 + 12, -42                                                # corner curl: fold line through (fx, fy)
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

# ---------- a sticker in the air ----------
def held(c, k, cx, cy, w, tilt, fold, high=1.):
    """One corner bent back. fold: ((x, y) in sticker widths, direction of the bent corner in degrees)."""
    n = w * BOX; r = skia.Rect.MakeXYWH(-n / 2, -n / 2, n, n); (px, py), ang = fold; px *= w; py *= w; B = 900
    F = skia.Matrix().setRotate(ang).postTranslate(px, py); inv = skia.Matrix(); F.invert(inv)
    half = skia.Rect.MakeLTRB(-B, -B, 0, B); keep = skia.Path(); keep.addRect(half); keep.transform(F)
    mir = skia.Matrix(); mir.preConcat(F); mir.preScale(-.84, 1); mir.preConcat(inv)
    for dx, dy, b, al in ((12 * high, 36 * high, 16 * high, .40), (5 * high, 15 * high, 7 * high, .26), (1, 3, 2, .18)):
        c.save(); c.translate(cx + dx, cy + dy); c.rotate(tilt); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(b, b), Alphaf=al)); c.clipPath(keep, True); tinted(c, k, r, T.BLACK); c.restore(); c.restore()
    g = lambda a, cs, st: skia.GradientShader.MakeLinear([skia.Point(a, 0), skia.Point(0, 0)], cs, st)
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.save(); c.clipPath(keep, True); c.drawImageRect(body(k), r, LIN)
    c.saveLayer(); tinted(c, k, r, T.WHITE); c.concat(F); c.drawRect(half, skia.Paint(BlendMode=skia.BlendMode.kSrcIn, Shader=g(-w * .34, [0x00FFFFFF, 0x00FFFFFF, 0x50FFFFFF, 0x18000000], [0, .3, .8, 1]))); c.restore(); c.restore()
    c.save(); c.clipPath(keep, True); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(4, 4), Alphaf=.5)); c.translate(-2, 5); c.concat(mir); tinted(c, k, r, T.BLACK); c.restore(); c.restore()
    c.save(); c.clipPath(keep, True); c.saveLayer(); c.save(); c.concat(mir); tinted(c, k, r, 0xFFF3F5F8); c.restore(); c.concat(F)
    c.drawRect(half, skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=g(-w * .3, [0xFFFFFFFF, 0xFFF2F5F8, 0xFFC3CCD6, 0xFFE3E9EF, 0xFFAEB8C4], [0, .35, .72, .9, 1]))); c.restore(); c.restore(); c.restore()

def touch(c, x, y, r=21):
    """Where the finger is: a soft disc, no hand."""
    c.drawCircle(x, y + 2, r + 2, skia.Paint(AntiAlias=True, Color=0x59000000, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 6)))
    c.drawCircle(x, y, r, paint(0x8CFFFFFF)); c.drawCircle(x, y, r - 1, paint(0xF2FFFFFF, stroke=2)); c.drawCircle(x, y, r + .6, paint(0x4014110A, stroke=1))

def landing(c, k, cx, cy, w, tilt, fill=.05):
    """Faint outline of where it would lie."""
    p = outline(k, w); c.save(); c.translate(cx, cy); c.rotate(tilt); c.drawPath(p, paint(COVER, fill)); q = paint(T.rgba(COVER, .62), stroke=1.6); q.setPathEffect(skia.DashPathEffect.Make([5, 4], 0)); c.drawPath(p, q); c.restore()

def slot(items, k='australia'): return next(i for i in items if i[0] == k)

def end5(s, name, dark=False):
    s.changed(); status_bar(s); home_indicator(s, dark); print(s.save(OUT5 + name)); print('smallest', sorted({(round(z, 1), t) for t, _, z in WORDS})[:2], list(dict.fromkeys(P.RATIO))[:9])

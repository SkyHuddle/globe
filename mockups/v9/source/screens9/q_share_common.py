"""The share picture: one design, 360 x 640 units at 3x = 1080 x 1920. Colour to the edge, a huge number, and right under it the
stickers like a laptop lid (v9: no continent strip, its room is the stickers'), one line at the foot. sheet() draws it; everything else here is a part of it."""
import q_air                                                 # more air after a figure that ends in 1
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import numpy as np, skia, functools, math, json, os
from PIL import Image
from kit.canvas import Screen, paint, rrect, capsule
from kit.text import measure, text, text_path
from kit import tokens as T
from q_share_pack import pack, D
OUT = '/mnt/project-files/mockups/v9/share/'
WHITE, INK, CREAM, NIGHT = 0xFFFFFFFF, 0xFF14110A, 0xFFF6F1E7, 0xFF0B0C0E
COL = dict(NA=0xFFFF6A5A, SA=0xFF34D17F, EU=0xFFFFC53D, AF=0xFFFF9A3D, AS=0xFF9B8CFF, OC=0xFFFF7AB8)
SHARE = (('NA', 5), ('SA', 3), ('EU', 9), ('AF', 1), ('AS', 1)); CAP = .729; M = 24
LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

@functools.lru_cache(None)
def raw(k):
    f = D + f'flat_{k}.png'                                  # Japan and USA without a folded corner: a fold means "this sticker has a photo" (q_passport_flat.py)
    return Image.open(f if os.path.exists(f) else D + f'st_{k}.png').convert('RGBA')

@functools.lru_cache(None)
def body(k, wpx):
    """The sticker at about the size it is needed: premultiplied, area-averaged, so small ones stay crisp."""
    a = raw(k); w = int(min(a.width, max(16, round(wpx)))); p = np.asarray(a).astype(np.float32) / 255; p[..., :3] *= p[..., 3:]
    h = round(a.height * w / a.width); q = np.dstack([np.asarray(Image.fromarray(p[..., i]).resize((w, h), Image.LANCZOS)) for i in range(4)]); q = np.clip(q, 0, 1); q[..., :3] = np.minimum(q[..., :3], q[..., 3:])
    q = np.pad(q, ((2, 2), (2, 2), (0, 0))); return skia.Image.fromarray(np.ascontiguousarray((q * 255 + .5).astype(np.uint8)), skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType, None, True).withDefaultMipmaps(), w, h

def stick(c, k, cx, cy, w, t, scale, shade=0xFF000000, lift=1., deep=1.):
    """w in canvas units; scale = device px per unit. Three shadows: the contact line, the thickness, the soft fall."""
    im, pw, ph = body(k, w * scale * 1.35); f = w / pw; r = skia.Rect.MakeXYWH(-(pw + 4) / 2 * f, -(ph + 4) / 2 * f, (pw + 4) * f, (ph + 4) * f); u = w / 100
    for dx, dy, b, a in ((.1, .5, .45, .50), (.5, 1.9 * lift, 1.5 * lift, .32), (1.4 * lift, 5.0 * lift, 4.6 * lift, .30)):
        p = skia.Paint(AntiAlias=True, ImageFilter=skia.ImageFilters.Blur(b * u, b * u), ColorFilter=skia.ColorFilters.Blend(T.rgba(shade, min(1, a * deep)), skia.BlendMode.kSrcIn))
        c.save(); c.translate(cx + dx * u, cy + dy * u); c.rotate(t); c.drawImageRect(im, r, LIN, p); c.restore()
    c.save(); c.translate(cx, cy); c.rotate(t); c.drawImageRect(im, r, LIN); c.restore()

def say(s, words, x, y, size, color=INK, width='semiexpanded', weight='bold', align='left', track=None): return text(s, str(words), x, y, size=size, width=width, weight=weight, color=color, align=align, tracking_em=track)
def wide(words, size, width='semiexpanded', weight='bold', track=None): return measure(str(words), size=size, width=width, weight=weight, tracking_em=track)

def ink(words, size, width='semiexpanded', weight='bold', track=None):
    """(left, right) edges of the ink itself, for a line starting at 0. say(align='left') already puts the first letter's ink on x."""
    b = text_path(str(words), 0, 0, size=size, width=width, weight=weight, tracking_em=track).computeTightBounds(); return b.left(), b.right()

def ink_w(*a, **k): l, r = ink(*a, **k); return r - l

def canvas(bg):
    s = Screen(360, 640, 3, bg=bg); return s

def strip(s, y, share, x0=M, x1=360 - M, h=11.5, shade=0xFF000000):
    """The app's one continent bar (u_kit.continent_bar) in this file's measures. No share picture carries it since v9; the year clip (q_year_wheel_9) still may."""
    from u_kit import continent_bar; continent_bar(s, x0, y, x1 - x0, h + 6.5, share=share, shade=shade); s.changed()

def new_tag(s, x, y, tilt=-8, z=1.):
    c = s.c; w, h = 46 * z, 25 * z; c.save(); c.translate(x, y); c.rotate(tilt); o = rrect(-w / 2, -h / 2, w, h, h / 2)
    c.save(); c.translate(.6, 2); c.drawPath(o, paint(0xFF000000, .34, blur=1.8)); c.restore(); c.drawPath(o, paint(INK)); c.drawPath(o, paint(WHITE, stroke=2.2 * z)); say(s, 'New', 0, 15 * z * CAP / 2, 15 * z, WHITE, align='center'); c.restore(); s.changed()

def mark(s, cx, cy, r, line):
    """The passport's globe, small: the app's own sign (the app has no name yet)."""
    c = s.c; c.save(); q = skia.Path(); q.addCircle(cx, cy, r); c.drawCircle(cx, cy, r + .9, paint(line)); c.clipPath(q, True); g = r * .075; y = cy - r; u = (2 * r - 4 * g) / 19
    c.drawRect(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), paint(line))
    for k, n in SHARE: c.drawRect(skia.Rect.MakeLTRB(cx - r - 1, y, cx + r + 1, y + n * u + (2 if k == 'AS' else 0)), paint(COL[k])); y += n * u + g
    p = paint(line, stroke=g); c.drawLine(cx, cy - r, cx, cy + r, p); a, b = r * .58, r * 1.06; c.drawOval(skia.Rect.MakeLTRB(cx - a, cy - b, cx + a, cy + b), p); c.restore(); s.changed()

# ---------- the sheet ----------
SHADE = {0xFFFFC53D: 0xFF3A1D00, 0xFF34D17F: 0xFF012A12, 0xFFFF6A5A: 0xFF3A0500, 0xFF9B8CFF: 0xFF12084A, CREAM: 0xFF2A1F08, NIGHT: 0xFF000000}
FOOT_Y = 640 - 19.5; STORY_FOOT = 1566 / 3; STORY_DY = (260 - 72) / 3      # a story app covers the top 250 px and the bottom 340 px: there the number starts at 260 and the last line stands on 1566
LINE_Z = 14.5                                                # the sentence, one size on every picture

def foot(s, left, name, col, line, y0=FOOT_Y):
    say(s, left, M, y0, 15.5, col); y = y0 - 15.5 * CAP / 2; x = 360 - M
    if name: w = wide(name, 15.5); say(s, name, x, y0, 15.5, col, align='right'); x -= w + 7
    mark(s, x - 9.5, y, 9.5, line); s.changed()

def head_all(s, n, word, line, col, dy=0.):
    """19, and beside it the word on its baseline and the sentence on its shoulder. The word is as wide as the room its ink has, so it ends where the strip ends."""
    size = 146; base = 24 + dy + size * CAP; track = -.05; w = wide(n, size, 'expanded', track=track); say(s, n, M, base, size, col, 'expanded', track=track)
    x = M + w + 10; room = 360 - M - x; z = min(46, 40 * room / ink_w(word, 40, track=-.02)); say(s, word, x, base, z, col, track=-.02)
    y = base - size * CAP + LINE_Z * CAP
    for i, l in enumerate(line.split('\n')): say(s, l, x + .5, y + i * 18, LINE_Z, col, 'normal', 'semibold')
    print('   countries', round(z, 1), 'room', round(room)); return base

YEAR_Z, YEAR_BASE = 120.4, 25 + 120.4 * CAP                  # every year stands on one line at one height; only the space between its figures changes, so that its ink runs from margin to margin
def big_year(s, yr, col, dy=0.):
    lo, hi = -.12, .06
    for _ in range(40): t = (lo + hi) / 2; lo, hi = (lo, t) if ink_w(yr, YEAR_Z, 'expanded', track=t) > 360 - 2 * M else (t, hi)
    say(s, yr, M, YEAR_BASE + dy, YEAR_Z, col, 'expanded', track=t); print('   year', yr, 'tracking', round(t, 4)); return YEAR_BASE + dy

def head_year(s, yr, n, line, col, dy=0.):
    base = big_year(s, yr, col, dy); b2 = base + 33; say(s, n if isinstance(n, str) else f'{n} countries', M, b2, 27, col, track=-.015); say(s, line, 360 - M, b2, LINE_Z, col, 'normal', 'semibold', align='right'); return b2

def lid(s, L, shade, deep=1.):
    for k, x, y, w, t in L: stick(s.c, k, x / 3, y / 3, w / 3, t, 3, shade=shade, deep=deep)
    s.changed()

"""Idea 3, Turn it over: Portugal lifted off the page and flipped to its backing paper."""
from c_passport_common import *
if __name__ == '__main__':
    s = new_screen(); page_frame(s, 2, 'United States', total=3); big_count(s, 19); c = s.c; wall(c, ('portugal',))
    c.save(); c.translate(243, 286); c.rotate(-4); q = outline_of('portugal', 85); c.drawPath(q, paint(0xFFE2DCCB)); c.restore()   # where it sat
    c.drawRect(skia.Rect.MakeLTRB(0, 716, 402, 780), paint(GROUND)); s.changed(); top_bar(s); nav3.tab_bar3(s, 2); add_button4(s); c.drawRect(skia.Rect.MakeWH(402, 874), paint(0xFF08080A, .74)); WORDS.clear(); COVERS.clear(); INKED.clear()
    k, w, cx, cy, tilt = 'portugal', 372, 201, 396, 2; n = w * BOX; r = skia.Rect.MakeXYWH(-n / 2, -n / 2, n, n)
    cutsh = skia.Path(); cutsh.addRect(skia.Rect.MakeLTRB(-900, -900, 0, 900)); cutsh.transform(skia.Matrix().setRotate(-40).postTranslate(132, -92))
    for dx, dy, b, al in ((0, 34, 24, .7), (0, 9, 6, .45)): c.save(); c.translate(cx + dx, cy + dy); c.rotate(tilt); c.clipPath(cutsh, True); c.scale(-1, 1); cast_shadow(c, k, r, 0, 0, b, al); c.restore()
    F = skia.Matrix().setRotate(-40).postTranslate(132, -92); inv = skia.Matrix(); F.invert(inv); B = 900        # one corner bends forward and shows the front
    keep, off = skia.Path(), skia.Path(); keep.addRect(skia.Rect.MakeLTRB(-B, -B, 0, B)); keep.transform(F)
    mir = skia.Matrix(); mir.preConcat(F); mir.preScale(-.86, 1); mir.preConcat(inv); mir.preScale(-1, 1)
    c.save(); c.translate(cx, cy); c.rotate(tilt); c.save(); c.clipPath(keep, True); c.scale(-1, 1); c.save(); c.translate(-1.2, 2.4); tinted(c, k, r, 0xFFAAB3BE); c.restore(); tinted(c, k, r, 0xFFFFFFFF); c.saveLayer(); tinted(c, k, r, 0xFFEFF2F5)
    p = paint(0xFFE3E8ED, stroke=11); p.setBlendMode(skia.BlendMode.kSrcATop)
    for i in range(-9, 10): c.drawLine(i * 46 - 120, 260, i * 46 + 120, -260, p)
    c.restore(); c.restore()
    c.save(); c.clipPath(keep, True); c.saveLayer(None, skia.Paint(ImageFilter=skia.ImageFilters.Blur(7, 7), Alphaf=.45)); c.translate(-4, 7); c.concat(mir); tinted(c, k, r, T.BLACK); c.restore()
    c.saveLayer(); c.save(); c.concat(mir); c.drawImageRect(body(k), r, LIN); c.restore(); c.concat(F)
    c.drawRect(skia.Rect.MakeLTRB(-B, -B, 0, B), skia.Paint(BlendMode=skia.BlendMode.kSrcATop, Shader=skia.GradientShader.MakeLinear([skia.Point(-70, 0), skia.Point(0, 0)], [0x00FFFFFF, 0x55FFFFFF, 0x00000000, 0x50000000], [0, .45, .75, 1]))); c.restore(); c.restore()
    l, rr = -136, 136
    put(s, 'Portugal', l, -74, font(40, 108, 800), INK)
    put(s, '5 cities, 3 visits', l + 1, -49, font(15, 102, 650), 0xFF4A5058)
    # one line of your own, in marker, on a printed rule
    hand(c, 'rode tram 28', l + 2, 3, 34, COVER, 2.8); hand(c, 'twice in the rain', l + 2, 42, 34, COVER, 2.8, 5)
    c.restore(); s.changed()
    # visits as ink, turned with the sticker
    a = math.radians(tilt)
    def at(x, y): return cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)
    for (x, y), city, day, col, t in (((-92, 106), 'Lisbon', '12 Sep 2019', 'blue', -7), ((0, 112), 'Porto', '4 May 2023', 'red', 6), ((92, 105), 'Lisbon', '20 Dec 2025', 'green', -4)): entry_stamp(s, *at(x, y), city, day, col, 'ring', tilt + t, r=42)
    ratio('soft on liner', 0xFF4A5058, 0xFFEFF2F5); ratio('marker', COVER, 0xFFE3E8ED)
    pill(s, 60, 636, 136, 50, 'Edit line', None, WHITE, 16); pill(s, 206, 636, 136, 50, 'Share', None, WHITE, 16)
    put(s, 'Tap to turn it back', 201, 740, font(15, 100, 650), 0xFFD6D6DC, 'c'); end(s, '03-turn-it-over.png')

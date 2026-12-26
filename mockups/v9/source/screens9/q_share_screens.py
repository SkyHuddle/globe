"""01 and 02: the open passport, its share button pressed, and the share screen risen over it. 03: a sticker held on the Countries page."""
import q_air                                                 # more air after a figure that ends in 1
from q_passport_common import *
from q_passport_2 import overview
from q_passport_3 import countries
import q_share_common as Q
from PIL import Image
OUTS = Q.OUT; SHEET_DARK, SHEET, TOP = 0xFF17181D, 0xFF0F1A30, 161;      # the sheet takes the colour of the page it rises over: navy over the Passport, grey over the Map
PY, PHH = 241, 524; PWW = PHH * 9 / 16

def switch(s, words, on, cx, y, w, h=44):
    c = s.c; x = cx - w / 2; c.drawPath(capsule(x, y, w, h), paint(WHITE, .10)); sw = (w - 6) / len(words)
    c.drawPath(capsule(x + 3 + on * sw, y + 3, sw, h - 6), paint(WHITE)); s.changed()
    for i, t in enumerate(words): say(s, t, x + 3 + (i + .5) * sw, y + h / 2 + 5.4, 'caption', INK if i == on else WHITE, 'center', strong=True)

def picture(s, f, x, y, h, r=20, dim=0., sheet=None):
    a = Image.open(f).convert('RGB'); w = h * a.width / a.height; q = np.asarray(a.resize((round(w * 3), round(h * 3)), Image.LANCZOS)); q = np.dstack([q, np.full(q.shape[:2], 255, np.uint8)])
    im = skia.Image.fromarray(np.ascontiguousarray(q), skia.kRGBA_8888_ColorType); p = rrect(x, y, w, h, r); shadow(s, p, dy=10, blur=16, alpha=.45, color=NAVY_SHADE)
    s.c.save(); s.c.clipPath(p, True); s.c.drawImageRect(im, skia.Rect.MakeXYWH(x, y, w, h), skia.SamplingOptions(skia.FilterMode.kLinear))
    if dim: s.c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), paint(SHEET if sheet is None else sheet, dim))
    s.c.restore(); s.changed(); return w

def share_screen(on, name, veil=NAVY_VEIL, top=None):
    """veil: what dims the screen behind. top: the sheet's upper edge; the picture takes what is left (the wheel asks for a lower one, so its ball stays in sight)."""
    sheet = SHEET if veil == NAVY_VEIL else SHEET_DARK; TOP_ = TOP if top is None else top; PY_ = PY + TOP_ - TOP; PHH_ = PHH - (TOP_ - TOP); PWW_ = PHH_ * 9 / 16
    s = overview(); chrome(s, 2); s.changed(); c = s.c; c.drawRect(skia.Rect.MakeWH(402, 874), paint(*veil)); s.changed()
    p = rrect(0, TOP_, 402, 900, (RADIUS.sheet, RADIUS.sheet, 0, 0)); shadow(s, p, dy=-6, blur=20, alpha=.5); c.drawPath(p, paint(sheet)); c.drawPath(capsule(201 - 18, TOP_ + 7, 36, 5), paint(WHITE, .3)); s.changed()
    first = Q.OUT + ('picture-all-time.png', 'picture-2026.png')[on]; x = 201 - PWW_ / 2
    if on == 0: picture(s, Q.OUT + 'picture-years.png', x + PWW_ + 14, PY_ + 14, PHH_ - 28, 18, .25, sheet=sheet)      # the second design, one swipe away
    picture(s, first, x, PY_, PHH_)
    switch(s, ('All time', '2026'), on, 201, TOP_ + 20, 208); round_button(s, 'x', 364, TOP_ + 42)
    if on == 0:
        for x_, w_, a_ in ((186, 18, 1), (210, 6, .38)): c.drawPath(rrect(x_, PY_ + PHH_ + 13, w_, 6, 3), paint(WHITE, a_))      # the passport's own page dots, 13 from the picture and from the buttons
        s.changed()
    w = (CONTENT_W - 8) / 2; y = 797; quiet_button(s, 'Save image', MARGIN, y, w); primary_button(s, 'Share', MARGIN + w + 8, y, w, icon_name='export')      # side by side: one gap everywhere, 8
    status_bar(s); home_indicator(s); print(s.save(OUTS + name))

def held(name='03-share-sticker.png', k='iceland'):
    """Iceland, because it has no photo behind it yet: hence "Add photo". A sticker that has one: sticker-photo/06. It rises straight up from its own place, the menu under it."""
    s = countries(); c = s.c; chrome(s, 2); s.changed(); c.drawRect(skia.Rect.MakeWH(402, 874), paint(*NAVY_VEIL)); s.changed()
    import q_stickers_page as SP; _, x, y, w, t = SP.slot(k); cy, z = 267, 160; cx = round(x)      # clear of the header's rule
    Q.stick(c, k, cx, cy, z, t * .5, 3, shade=NAVY_SHADE, lift=2.6, deep=1.2); s.changed()
    menu(s, max(16, min(166, cx - 110)), 372, 220, (('Share sticker', 'export', False, WHITE), ('Turn over', 'flip-horizontal', False, WHITE), ('Add photo', 'image', False, WHITE)))
    status_bar(s); home_indicator(s); print(s.save(OUTS + name))
if __name__ == '__main__': share_screen(0, '01-share-from-passport.png'); share_screen(1, '02-share-2026.png'); held()

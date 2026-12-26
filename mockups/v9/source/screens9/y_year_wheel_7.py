"""7 The poster 'Share your years' makes. One line a year: the year and its new countries, in the colour of their continent. A year with more countries is a
taller band, the figures stay one size, and a year with nothing new is a slim grey line without words."""
from y_year_wheel_common import *
PX, PY, PW, PH = 16, 122, 370, 659                              # the poster on the screen; saved at 1080 wide it has the same shape
HEAD, FOOT, GAP, SLIM, ONE = 84, 108, 3, 5, 29                  # title block, totals, between bands, a year with nothing new, a band with one country
NIGHT, GLOBE = 0xFF17181D, 56


def small_globe(s, cx, cy, d):
    """The real globe with everything coloured, made small: averaged down, not redrawn, so it matches screen 4."""
    from PIL import Image
    _, px = planet(CAM_WHOLE, ORDER, STATES); r = CAM_WHOLE['radius'] + 3; x0, y0 = 603 - r, CAM_WHOLE['cy'] - r
    im = np.array(Image.fromarray(px[y0:y0 + 2 * r, x0:x0 + 2 * r]).resize((int(d * 3),) * 2, Image.LANCZOS)).astype(np.float32) * 1.12
    a = s.snapshot(); n = im.shape[0]; X, Y = int((cx - d / 2) * 3), int((cy - d / 2) * 3); v, u = np.mgrid[0:n, 0:n] + .5
    k = np.clip(n / 2 - 1 - np.hypot(u - n / 2, v - n / 2), 0, 1)[..., None]; b = a[Y:Y + n, X:X + n, :3]; b[...] = (b * (1 - k) + np.clip(im, 0, 255) * k + .5).astype(np.uint8); s.changed()


def main(name='Skyler'):
    s = Screen(); ground(s); c = s.c
    put(s, 'Your poster', MARGIN, 93.5, 'headline'); round_button(s, 'x', 364, 84)
    c.save(); c.clipPath(rrect(PX, PY, PW, PH, RADIUS.card), skia.ClipOp.kIntersect, True); c.drawRect(skia.Rect.MakeXYWH(PX, PY, PW, PH), paint(NIGHT)); s.changed()
    put(s, f'{name}\u2019s years' if name else 'My years', INSET, PY + HEAD / 2 + 12, 'title')
    full = [v for v in YEARS if new_in(v)]; slim = len(YEARS) - len(full); more = sum(len(new_in(v)) - 1 for v in full)
    each = (PH - HEAD - FOOT - GAP * (len(YEARS) - 1) - SLIM * slim - ONE * len(full)) / more; print('each further country adds', round(each, 1))
    y = PY + HEAD
    for yr in YEARS:
        ks = new_in(yr); h = ONE + each * (len(ks) - 1) if ks else SLIM; m = y + h / 2
        cols = list(dict.fromkeys(COL[CONT[k]] for k in ks)); assert len(cols) < 2                # two continents in one year: the band is split, as on the wheel
        c.drawRect(skia.Rect.MakeXYWH(PX, y, PW, h), paint(cols[0] if ks else 0xFF434753)); s.changed()
        if ks:
            year(s, yr, INSET, m + 7.2, 'row', INK); t = ' \u00b7 '.join(NAME[k] for k in ks); w = put(s, t, 370, m + 5.4, 'caption', INK, 'right', strong=True); assert w < 250, t
        y += h + GAP
    y -= GAP; counts_row(s, totals(2026), y=y + 58)
    c.restore(); s.changed(); small_globe(s, 370 - GLOBE / 2, PY + HEAD / 2, GLOBE)
    w = (CONTENT_W - 12) / 2; quiet_button(s, 'Save image', MARGIN, 797, w); primary_button(s, 'Share', MARGIN + w + 12, 797, w, icon_name='export'); done(s, '07-poster.png')
if __name__ == '__main__': main()

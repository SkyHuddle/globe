"""7 The poster that 'Share your years' makes: every year a band, a line in it for each new country, in the colour of its continent."""
from w_year_wheel_common import *
PX, PY, PW, PH = 16, 118, 370, 650                              # the poster on the screen; saved at 1080 wide it has the same shape
HEAD, FOOT, U, GAP = 108, 84, 22, 3
NIGHT = 0xFF17181D
GLOBE = 84


def small_globe(s, cx, cy, d):
    """The real globe with everything coloured, made small: averaged down, not redrawn, so it matches screen 4."""
    from PIL import Image
    _, px = planet(CAM_WHOLE, ORDER, STATES); r = CAM_WHOLE['radius'] + 3; x0, y0 = 603 - r, CAM_WHOLE['cy'] - r
    im = np.array(Image.fromarray(px[y0:y0 + 2 * r, x0:x0 + 2 * r]).resize((int(d * 3),) * 2, Image.LANCZOS)).astype(np.float32) * 1.12
    a = s.snapshot(); n = im.shape[0]; X, Y = int((cx - d / 2) * 3), int((cy - d / 2) * 3); v, u = np.mgrid[0:n, 0:n] + .5
    k = np.clip(n / 2 - 1 - np.hypot(u - n / 2, v - n / 2), 0, 1)[..., None]; b = a[Y:Y + n, X:X + n, :3]; b[...] = (b * (1 - k) + np.clip(im, 0, 255) * k + .5).astype(np.uint8); s.changed()


def main():
    s = Screen(); ground(s); c = s.c
    round_button(s, 'x', 38, 88); put(s, 'Your poster', 201, 94, 'body', WHITE, 'center', strong=True)
    c.save(); c.clipPath(rrect(PX, PY, PW, PH, RADIUS.card), skia.ClipOp.kIntersect, True); c.drawRect(skia.Rect.MakeXYWH(PX, PY, PW, PH), paint(NIGHT)); s.changed()
    put(s, 'Skyler\u2019s', PX + 16, PY + 48, 'title'); put(s, 'years', PX + 16, PY + 84, 'title')
    y = PY + HEAD; n_units = sum(max(1, len(new_in(v))) for v in YEARS); unit = (PH - HEAD - FOOT - GAP * (len(YEARS) - 1)) / n_units; print('unit', unit)
    for yr in YEARS:
        ks = new_in(yr); n = max(1, len(ks)); h = unit * n; style = {1: 'row', 2: 'title', 3: 'display'}[min(n, 3)]
        col = COL[CONT[ks[0]]] if ks else 0xFF33363F; ink = INK if ks else WHITE
        c.drawRect(skia.Rect.MakeXYWH(PX, y, PW, h), paint(col)); s.changed()
        cap = {'row': 20, 'title': 34, 'display': 44}[style] * .715; year(s, yr, PX + 16, y + h / 2 + cap / 2, style, ink)
        for j, k in enumerate(ks or [None]):
            t = NAME[k] if k else f'{len(back_in(yr))} return trips'
            put(s, t, PX + PW - 16, y + unit * (j + .5) + 5.4, 'caption', ink, 'right', strong=True)
        y += h + GAP
    y -= GAP; T_ = totals(2026)
    for i, (v, w) in enumerate(zip(T_, ('countries', 'states', 'cities'))):
        al = ('left', 'center', 'right')[i]; x = (PX + 16, 201, PX + PW - 16)[i]
        put(s, v, x, y + 48, 'display', WHITE, al); put(s, w, x, y + 68, 'caption', T.rgba(WHITE, .86), al)
    c.restore(); s.changed(); small_globe(s, PX + PW - 16 - GLOBE / 2, PY + HEAD / 2, GLOBE)
    w = (CONTENT_W - 12) / 2; quiet_button(s, 'Save image', MARGIN, 786, w); primary_button(s, 'Share', MARGIN + w + 12, 786, w, icon_name='export'); done(s, '07-poster.png')
main()

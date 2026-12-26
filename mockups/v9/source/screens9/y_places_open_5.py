"""10 A city tapped: its sheet. The date is a row that opens the one date sheet."""
from y_places_open_common import *

if __name__ == '__main__':
    fine(); s, y, b, py, P = uk_page(UK); header(s); fade_bottom(s, 762, 789); j = [q['name'] for q in UK].index('Edinburgh'); q = UK[j]; assert q['years'] == [2016]; yy = py + j * ROW
    dim(s, .60); s.c.drawPath(rrect(X + 8, yy + 2, 180, ROW - 4, RADIUS.tile), paint(0xFF31507F)); s.changed(); put(s, 'Edinburgh', TXT, yy + 28, 'body'); chevron(s, X + 180, yy + 22, size=11, col=WHITE); fig(s, 2016, X + 169, yy + 27.4, WHITE)
    x, w = 8, 386; mh, rh = 114, 48; h = mh + 8 + 3 * rh + 10 + rh + 24; TOP = 849 - h; box = nav._sdf
    glass(s, x, TOP, w, h, RADIUS.sheet, sdf=lambda X_, Y_, W_, H_, rt, rb: box(X_, Y_, W_, H_, RADIUS.sheet, RADIUS.sheet_bottom)); k = 46; cx, cy = 262, 84; lat, lon = q['lat'], q['lon']
    def make():
        img, _ = MT._map('united_kingdom', w, mh, lat, lon, k, cx, cy, 1.9, big=True); px = (np.arange(img.shape[1]) + .5) / 3; t = (MT._ramp(px, 130, 236) * .9)[None, :, None]; return img * (1 - t) + NAVY * t
    im = MT._cached(('united_kingdom', 'place-edinburgh-10m-c', (w, mh, k, cx, cy)), make); s.c.save(); s.c.clipPath(rrect(x + .8, TOP + .8, w - 1.6, 300, RADIUS.sheet - .8), True); s.c.clipRect(skia.Rect.MakeLTRB(x, TOP, x + w, TOP + mh))
    s.c.drawImageRect(im, skia.Rect.MakeXYWH(x, TOP, w, mh), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True)); s.c.restore(); s.changed()
    pin(s, x + cx, TOP + cy, 34); L, R = 32, 370
    put(s, 'Edinburgh', L, TOP + 50, 'headline'); put(s, 'United Kingdom', L, TOP + 74, 'caption', T.rgba(WHITE, .9)); round_button(s, 'x', x + w - 12 - 22, TOP + 12 + 22)
    y = TOP + mh + 8; s.c.drawPath(rrect(24, y, 354, 3 * rh, RADIUS.tile), paint(WHITE, .08)); s.changed(); a, t = L + 10, L + 34
    def row(yy, ic, words, line=True, arrow=True, col=WHITE):
        if line: hairline(s, t, R, yy)
        icon(s, ic, a, yy + rh / 2, 20, col if col != WHITE else QUIET, weight='bold'); s.changed(); put(s, words, t, yy + rh / 2 + 6, 'body', col)
        if arrow: chevron(s, R - 5, yy + rh / 2, size=13)
    icon(s, 'calendar-blank', a, y + rh / 2, 20, QUIET, weight='bold'); w0 = text(s, '2016', t, y + rh / 2 + 6, color=WHITE, **TYPE['body']); put(s, ' · Add month', t + w0, y + rh / 2 + 6, 'body', TEXT_2); chevron(s, R - 5, y + rh / 2, size=13)
    row(y + rh, 'plus', 'Add another visit', arrow=False); row(y + 2 * rh, 'globe-hemisphere-west', 'Show on map'); y += 3 * rh + 10
    s.c.drawPath(rrect(24, y, 354, rh, RADIUS.tile), paint(WHITE, .08)); s.changed(); row(y, 'trash', 'Remove Edinburgh', line=False, arrow=False, col=RED); print('sheet', TOP, y + rh); save(s, OUT + '10-place-sheet.png')

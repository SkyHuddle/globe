"""Places 10: a city tapped. Its small sheet is the one place where a date or a mistake is fixed."""
from w_places_open_common import *
from kit import nav

if __name__ == '__main__':
    s = newscreen(); C = by_latest(tile_cities('united_kingdom')); n = ORDER.index('united_kingdom'); tile_bar(s, ORDER[n - 1], Y0)
    y1, py, _ = uk(s, Y0 + TILE_H + TILE_GAP, C, UK_FACTS.format(8)); tile_bar(s, ORDER[n + 1], y1 + TILE_GAP); header(s); fade_bottom(s, 762, 789); chrome(s, 1)
    j = [q['name'] for q in C].index('Edinburgh'); yy = py + j * ROW; keep = s.snapshot()[int(yy * 3):int((yy + ROW) * 3), int(PX * 3):int((PX + PW) * 3)].copy()
    s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(GROUND, .60)); s.changed(); a = s.snapshot(); a[int(yy * 3):int(yy * 3) + keep.shape[0], int(PX * 3):int(PX * 3) + keep.shape[1]] = keep; s.changed()
    s.c.drawRect(skia.Rect.MakeXYWH(PX, yy, PW, ROW), paint(WHITE, .14)); s.changed()      # the row it belongs to stays lit
    q = C[j]; assert q['years'] == [2016]
    x, w = 8, 386; TOP = 506; h = 866 - TOP; box = nav._sdf
    glass(s, x, TOP, w, h, RADIUS.sheet, sdf=lambda X_, Y_, W_, H_, rt, rb: box(X_, Y_, W_, H_, RADIUS.sheet, RADIUS.sheet_bottom)); body = 0xFF1B1C20
    # its piece of the map across the top, sinking into the sheet
    mh = 128; k = 46; cx, cy = 262, 78; lat, lon = q['lat'], q['lon']
    def make():
        img, _ = MT._map('united_kingdom', w, mh, lat, lon, k, cx, cy, 1.9, big=True); px = (np.arange(img.shape[1]) + .5) / 3; t = (MT._ramp(px, 120, 236) * .84)[None, :, None]; img = img * (1 - t) + NAVY * t
        yy_ = (np.arange(img.shape[0]) + .5) / 3; t = np.clip((yy_ - 84) / 44, 0, 1); t = (t * t * (3 - 2 * t))[:, None, None]; return img * (1 - t) + MT._rgb('#1B1C20') * t
    im = MT._cached(('united_kingdom', 'place-edinburgh', (w, mh, k, cx, cy)), make); s.c.save(); s.c.clipPath(rrect(x + .8, TOP + .8, w - 1.6, 200, RADIUS.sheet - .8), True)
    s.c.drawImageRect(im, skia.Rect.MakeXYWH(x, TOP, w, mh), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint(AntiAlias=True)); s.c.restore(); s.changed()
    pin(s, x + cx, TOP + cy, 34)
    L, R = x + 24, x + w - 24
    put(s, 'Edinburgh', L, TOP + 52, 'headline'); put(s, 'United Kingdom', L, TOP + 76, 'caption', T.rgba(WHITE, .9))
    round_button(s, 'x', x + w - 12 - 22, TOP + 12 + 22)
    # the visit, and one more
    y = TOP + 118; s.c.drawPath(rrect(L - 8, y, R - L + 16, 104, 20), paint(WHITE, .08)); s.changed(); a, b = L + 8, R - 8
    icon(s, 'calendar-blank', a + 9, y + 26, 20, QUIET, weight='bold'); put(s, '2016', a + 30, y + 32, 'body', strong=True)
    bw = wide('Add month', 'caption', True) + 28; s.c.drawPath(capsule(b + 8 - bw, y + 4, bw, 44), paint(WHITE, .15)); s.changed(); put(s, 'Add month', b + 8 - bw / 2, y + 31.4, 'caption', align='center', strong=True)
    hairline(s, a + 30, b, y + 52); icon(s, 'plus', a + 9, y + 78, 17, QUIET, weight='bold'); put(s, 'Add another visit', a + 30, y + 84, 'body')
    y += 104 + 14; primary_button(s, 'Show on map', L - 8, y, R - L + 16); y += 50 + 6
    icon(s, 'trash', 201 - 42, y + 22, 18, RED_TEXT, weight='bold'); put(s, 'Remove', 201 - 26, y + 28, 'body', RED_TEXT, strong=True); print('remove ends', y + 44, 'sheet', TOP + h)
    save(s, OUT + '10-place-sheet.png')

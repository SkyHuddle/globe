"""07 Passport: page 3 of the traveller's own book.   cd /home/user/v2 && python3 screens/s07_passport.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
import datetime as dt, numpy as np
from scipy import ndimage as ndi
from kit import *
import skia
from passport import page as PG
from passport.data import VISITS, ORDER, page_visits
from passport.stamps import draw_country_stamp

FINAL = '/mnt/project-files/mockups/v2/07-passport.png'
PX, PY, PW, PH = 36, 150, 340, 544           # the page in screen points: ends at 694

# ---- one lamp, upper left, close: brightest on Portugal, a stop darker at the far corner. Set in this page's points; a larger
#      page (screen 08) is the same book seen closer, so the lamp's fall-off scales with it --------------------------------
_sheet0 = PG._sheet; ZX = ZY = 1
def lit_sheet(w, h, k, side, lines, seed, light=1.0):
    im = _sheet0(w, h, k, side, lines, seed, light); H, W = im.shape[:2]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / k
    if side == 'l': xx = xx - w                                           # same lamp for the facing page
    d = np.hypot((xx * ZX - 95) / 400, (yy * ZY - 85) / 560)
    f = 1.035 - .22 * np.clip(d, 0, 1.4) ** 1.5
    if side == 'r':                                                       # the free edge bows away from the lamp
        e = w - xx; f = f * (1 - .10 * np.exp(-e / 7.0)) * (1 + .018 * np.exp(-((e - 26) / 12) ** 2))
    f = f[..., None]
    return np.clip(im * f * (1 - (1 - np.minimum(f, 1)) * np.array([.05, .015, 0], np.float32)), 0, 252)
PG._sheet = lit_sheet
PG.draw_holes = lambda *a, **q: None                                      # three round holes in a row read as a "more" button

# ---- page number: a perforated numeral, the way real passport books are numbered ----------------------------------------
DIGITS = {3: ('01110', '10001', '00001', '00110', '00001', '10001', '01110'), 7: ('11111', '00001', '00010', '00100', '01000', '01000', '01000')}
def perforate(c, n, x, y, pitch=3.0, r=.95):
    P = lambda col, a=1.: skia.Paint(AntiAlias=True, Color4f=skia.Color4f(col[0], col[1], col[2], a))
    for j, row in enumerate(DIGITS[n]):
        for i, v in enumerate(row):
            if v == '1':
                cx, cy = x + i * pitch, y + j * pitch
                c.drawCircle(cx + .25, cy + .30, r + .20, P((1, 1, 1), .40))
                c.drawCircle(cx, cy, r, P((.42, .45, .47)))
                c.save(); c.clipPath(skia.Path().addCircle(cx, cy, r), True)
                c.drawCircle(cx - .28, cy - .34, r, P((.02, .02, .025))); c.restore()

def show_through(s, strength):
    """The back of this leaf is page 4 (Brazil, Netherlands, Germany, Greece): its ink ghosts through, mirrored, out of focus."""
    k = 3; sf = skia.Surface(PW * k, PH * k); c = sf.getCanvas(); c.clear(skia.ColorWHITE); c.scale(-k, k); c.translate(-PW, 0)
    for v in PG.auto_layout(page_visits(4), PW, PH, 1.12):
        draw_country_stamp(c, v['cx'], v['cy'], scale=1.12, **{q: w for q, w in v.items() if q not in ('cx', 'cy', 'returns')})
    m = ndi.gaussian_filter(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3].astype(np.float32) / 255, (2.4, 2.4, 0))
    m = 1 - (1 - m.mean(-1, keepdims=True)) * strength * np.array([1.0, .97, .94])
    from passport.util import blit_multiply
    blit_multiply(s.c, m, PX, PY, k)

def cover(s, PX=PX, PY=PY, PW=PW, PH=PH):
    """The case the book is bound in: a dark bottle green the owner picked, a sliver outside the pages. No lettering, no crest."""
    c = s.c; y0, y1, x1 = PY - 2.4, PY + PH + 7.4, PX + PW + 8.4
    path = rrect(-30, y0, x1 + 30, y1 - y0, 8)
    c.drawPath(path, paint(shader=linear(60, y0, x1, y1, [0xFF3E5A50, 0xFF29423A, 0xFF16261F], [0, .5, 1])))
    c.save(); c.clipPath(path, True)
    c.drawPath(rrect(-30.4, y0 - .4, x1 + 30, y1 - y0, 8), paint(0xFFBFD6CB, .30, stroke=.5))              # lamp on the near edge
    c.drawPath(rrect(-30, PY, PX + PW + 30 + 4.5, PH + 4, 6), paint(T.BLACK, .75, blur=1.6))               # the block of pages sits on it
    c.restore()

def turned(s, PX=PX, PY=PY, PH=PH):
    """Edges of the pages already turned, under the facing page."""
    c = s.c; yb = PY + PH
    for i, g in ((2, .40), (1, .50)):
        c.drawRect(skia.Rect.MakeLTRB(0, yb, PX - 1.5 * i, yb + 1.25 * i), paint(shader=linear(0, 0, PX, 0, [T.mix(T.BLACK, T.PAPER, g), T.mix(T.BLACK, T.PAPER, g * .4)])))
        c.drawRect(skia.Rect.MakeLTRB(0, yb + 1.25 * i - .4, PX - 1.5 * i, yb + 1.25 * i), paint(T.WHITE, .16))

def main(out=FINAL):
    s = Screen(); c = s.c
    v = {q['country']: q for q in page_visits(3)}
    st = [dict(v['PRT'], cx=101, cy=80, bars=[(84, 152), (106, 180)]),
          dict(v['COL'], cx=231, cy=178),
          dict(v['MAR'], cx=98, cy=306, bars=[(88, 390)]),
          dict(v['PER'], cx=233, cy=404, bars=[(216, 500)])]
    PG.draw_ground(c, -40, PY, PX + PW + 48, PH + 8)
    cover(s)
    PG.draw_sheet(c, PX, PY, PW, PH, 'PRT', ground=False)
    turned(s)
    show_through(s, .032)
    # stamps only, on the sheet just drawn
    sheet, PG.draw_sheet = PG.draw_sheet, lambda *a, **q: None
    PG.draw_page(c, PX, PY, PW, PH, stamps=st); PG.draw_sheet = sheet
    # the facing page is page 2: what shows of Iceland and Spain at its inner edge
    c.save(); c.clipRect(skia.Rect.MakeXYWH(0, PY, PX - 1, PH))
    for iso, cx, cy in (('ISL', -63, 186), ('ESP', -70, 441)):
        q = {a: b for a, b in VISITS[iso].items() if a != 'returns'}
        draw_country_stamp(c, cx, PY + cy, scale=1.12, **q)
    c.restore()
    perforate(c, 3, PX + PW - 29, PY + 18)

    # ---- the life line: one tick per country, on the day of the first photo there
    t = lambda iso: t_date(dt.date.fromisoformat(VISITS[iso]['first_date']), sample.LIFE0, sample.LIFE1)
    here = [q['country'] for q in st]
    ticks = [(t(i), 14, T.hour_color(VISITS[i]['arrival_hour'])) if i in here else (t(i), 6, T.rgba(T.WHITE, .62)) for i in ORDER]
    time_line(s, ticks=ticks, labels=sample.year_labels(), graduations=sample.year_graduations(), mark=t('PRT'), min_sep=3)

    print('toolbar text', contrast_ratio(s, 16, 74, 200, 20))
    text(s, '19 countries, 23 states', 16, 90, size=17, weight='semibold')
    glass_button(s, 'dots-three', 364); tab_bar(s, 1)
    status_bar(s); home_indicator(s)
    print(s.save(out))

if __name__ == '__main__':
    main(*sys.argv[1:])

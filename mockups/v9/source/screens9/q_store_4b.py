"""Store 4: Drop a pin. Fill a country. No phone: the app's own ball, so close that it fills the picture from edge to edge, one large pin planted on Sydney, and Australia filling with
pink behind the one wave of pull-a-pin/03 (q_pull_a_pin_3.wave, the same code). Under it the app's own message with the new sticker. flock /tmp/globe.lock python3 screens9/q_store_4b.py"""
import q_pull_a_pin_3 as P3
import q_pull_a_pin_common as PC
from q_sticker_toast import sticker_toast
import numpy as np
from u_kit import *
SCR = '/home/user/v2/out/v9/app-store/'                       # q_store_common comes in only after the scene is drawn: it swaps in larger sticker pictures, and the message would measure its sticker wrongly
Z = 430 / 402                                                # the scene is drawn as a phone screen, 402 wide, and shown Z times as large
TOP, R = 236 / Z, 475                                        # the ball's top edge on the scene, and its radius, in points
CAM = dict(cx=603, cy=(TOP + R) * 3, radius=R * 3, lat0=-43.5, lon0=140, roll_deg=0)
LOOK = dict(glow=0., halo=0., sky=0., sea='#1656A8', shoal='#2487C4', shelf=.66, land='#678094', shine=.26, bounce=.30)      # the bright sea of a ball seen whole, as on picture 1; no blue air on the green
WAVE, FILL = 23.4, 19.                                      # the front must end behind the message: at 24.5 its glow looked out under it as a brown smear


def big_pin(s, x, y, h, lean):
    """The app's one teardrop (q_globe._tear and its proportions: fine edge, sharp tip), large, lit from the upper left, with its shade on the land."""
    from kit.canvas import radial
    c = s.c; r = h / 3.28; hy = -r * 2.28; body, rim = PC.G._tear(0, 0, r), PC.G._tear(0, 0, r, 2.28, r * .026)
    c.save(); c.translate(x, y); c.rotate(24); c.drawOval(skia.Rect.MakeLTRB(-r * .16, -r * .12, r * 1.15, r * .17), paint(0xFF020812, .34, blur=r * .12)); c.restore()
    c.drawOval(skia.Rect.MakeLTRB(x - r * .13, y - r * .05, x + r * .18, y + r * .075), paint(0xFF020812, .60, blur=r * .035))
    c.save(); c.translate(x, y); c.rotate(lean); c.save(); c.translate(6, 14); c.drawPath(body, paint(0xFF020812, .34, blur=11)); c.restore()
    c.drawPath(rim, paint(0xFF14161B, .92)); c.drawPath(body, paint(WHITE)); c.drawPath(body, paint(shader=radial(-r * .42, hy - r * .50, r * 3.3, [0xFFFFFFFF, 0xFFFFFFFF, 0xFFDDE4EF, 0xFFA9B6CA], [0, .36, .66, 1])))
    c.drawCircle(0, hy, r * .40, paint(0xFF14161B)); c.restore(); s.changed()


def scene():
    """(the ball with its wave, H x W x 3; its coverage; Sydney in points)."""
    g, rest = PC.G.picture(CAM, PC.VISITED, **LOOK); _, lit = PC.G.picture(CAM, PC.VISITED + ('AUS',), **LOOK); rest, lit = PC.G.seen(rest), PC.G.seen(lit); m, ln = PC.masks(g, line=3.2); keep = P3.WAVE, P3.FILL
    P3.WAVE, P3.FILL = WAVE, FILL
    try: a = P3.wave(g, rest, lit, m, ln)
    finally: P3.WAVE, P3.FILL = keep
    yy, xx = np.mgrid[0:2622, 0:1206]; cov = np.clip(g.R - np.hypot(xx + .5 - g.cx, yy + .5 - g.cy) + .5, 0, 1); x, y = g.project(*PC.SYDNEY)[:2]; return a, cov, float(x) / 3, float(y) / 3


def screen(ground=None):
    """The whole picture but its headline and its pin, on the picture's green, at the picture's own sharpness."""
    a, cov, x, y = scene(); s = Screen(402, 874, 3 * Z, bg=COL['SA'] if ground is None else ground); c = s.c
    c.drawCircle(201, TOP + R + 2, R, paint(0xFF06351D, .34, blur=16)); c.drawCircle(201, TOP + R + 1, R, paint(0xFF06351D, .30, blur=4))      # the green's own shade behind the ball's edge
    im = skia.Image.fromarray(np.ascontiguousarray(np.dstack([np.clip(a + .5, 0, 255), cov * 255]).astype(np.uint8)), skia.kRGBA_8888_ColorType, skia.kUnpremul_AlphaType)
    c.drawImageRect(im, skia.Rect.MakeWH(402, 874), skia.SamplingOptions(skia.CubicResampler.Mitchell())); s.changed()
    c.save(); c.translate(0, 43); sticker_toast(s, 'australia', 'Sydney added', 'Australia sticker is waiting', ('Add date', 'Undo')); c.restore(); s.changed()
    f = SCR + 'screen-4b.png'; s.save(f); return f, x, y


if __name__ == '__main__':
    f, x, y = screen(); from q_store_common import *; s = page(COL['SA'], ('Drop a pin.', 'Fill a country.')); c = s.c
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 196, W, H)); c.drawImageRect(skia.Image.open(f), skia.Rect.MakeWH(402 * Z, 874 * Z), skia.SamplingOptions(skia.FilterMode.kLinear)); c.restore(); s.changed()
    print('sydney', x * Z, y * Z); big_pin(s, x * Z, y * Z, 256, 10); done(s, '04-drop-a-pin.png')

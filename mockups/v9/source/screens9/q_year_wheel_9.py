"""9 LATER, an idea only: the wheel saved as a short silent clip. Three moments of it: the ground takes each year's colour, the ball turns and fills, and it ends on the big number.
Drawn with the share picture's own type and foot (q_share_common), so clip and picture are one family."""
from q_year_wheel_common import *
import q_share_common as SH
from PIL import Image


def ball_of(y, lon=None, lat=None):
    f = SCRATCH + f'clip_v{QG.VERSION}_{y}_{lon}_{lat}.png'
    if not os.path.exists(f): Image.fromarray(ball(960, [k for k in ORDER if YEAR[k] <= y], states_by(y), dict(lat0=REST['lat0'] if lat is None else lat, lon0=REST['lon0'] if lon is None else lon), glow=0, halo=0)).save(f)
    return np.asarray(Image.open(f)).copy()


def frame(y, bg, end=False, **cam_):
    s = SH.canvas(bg); sh = SH.SHADE[bg]; n = totals(y)
    if end: b = SH.head_all(s, n[0], 'countries', 'Still packs\nthe night before.', INK)
    else:
        t = -.045; z = min(100 * (360 - 48 + 4) / SH.wide(q, 100, 'expanded', track=t) for q in YEARS); b = 25 + z * SH.CAP      # one size and one baseline for every year, so nothing under it jumps
        SH.say(s, y, 24 - 1.5, b, z, INK, 'expanded', track=t); b += 33; SH.say(s, f'{n[0]} countries', 24, b, 27, INK, track=-.015)
    im = ball_of(y, **cam_); d = 312; w = d * 1.2; cy = 394; c = s.c
    c.drawOval(skia.Rect.MakeLTRB(180 - 128, cy + 128, 180 + 146, cy + 180), paint(sh, .55, blur=15))
    q = skia.Image.fromarray(np.ascontiguousarray(im), skia.kRGBA_8888_ColorType, skia.kUnpremul_AlphaType, None, True); c.drawImageRect(q, skia.Rect.MakeXYWH(180 - w / 2, cy - w / 2, w, w), SH.LIN); s.changed()
    SH.foot(s, f'{n[1]} states \u00b7 {n[2]} cities', 'Skyler', INK, INK); return s.snapshot()[..., :3].copy()


if __name__ == '__main__':
    F = [frame(2014, COL['NA'], lon=-88), frame(2022, COL['SA'], lon=-41, lat=2), frame(2026, COL['EU'], True)]
    S = Screen(684, 456, 3, bg=GROUND); c = S.c; w, h = 200, 200 * 16 / 9
    for i, (f, a) in enumerate(zip(F, ('0 s', '4 s', '7 s, and it holds'))):
        x = 24 + i * (w + 18); q = np.dstack([np.asarray(Image.fromarray(f).resize((w * 3, round(h * 3)), Image.LANCZOS)), np.full((round(h * 3), w * 3), 255, np.uint8)]); im = skia.Image.fromarray(np.ascontiguousarray(q), skia.kRGBA_8888_ColorType)
        c.save(); c.clipPath(rrect(x, 24, w, h, 18), True); c.drawImageRect(im, skia.Rect.MakeXYWH(x, 24, w, h), SH.LIN); c.restore(); S.changed(); put(S, a, x + w / 2, 24 + h + 22, 'caption', TEXT_2, 'center')
    y = 24 + h + 40; T0, T1 = 24 + w / 2, 24 + 2.5 * w + 36; c.drawPath(capsule(24, y, 636, 4), paint(WHITE, .16)); c.drawPath(capsule(24, y, T1 - 24, 4), paint(WHITE)); [c.drawCircle(24 + (i + .5) * w + i * 18, y + 2, 5.5, paint(WHITE)) for i in range(3)]; S.changed()
    S.save(OUT + '09-clip.png'); print('09-clip.png')

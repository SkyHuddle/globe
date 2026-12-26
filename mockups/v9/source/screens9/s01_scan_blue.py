"""01 First scan, blue planet. cd /home/user/v2 && python3 screens/s01_scan_blue.py [out.png] [camera]

The app is reading September 2019 and has just found Lisbon. The planet is lit as it was when that photograph was taken,
9:20 AM in Lisbon (08:20 UTC): morning in Europe, night in the Americas, where the places already read are alight.
The camera turns the planet so that night lies under the words and the time line. Renders are cached in out/s01b per camera."""
import hashlib, json, os, sys
sys.path.insert(0, '/home/user/v2')
import numpy as np
from PIL import Image
from kit import *
from scenes.globe3 import Globe, SCAN
from scenes.world_data import cities, stops

OUT = '/home/user/v2/out/s01b'
FINAL = '/mnt/project-files/mockups/v2/01-first-scan.png'
LISBON = (38.72, -9.14)
NOW = (2019, 9, 14)
# R, centre latitude, centre longitude, roll, and where Lisbon stands on the screen (pt)
CAMERAS = {
    'o': (1180, 27, -64, 6, 350, 446),     # chosen: turned west, so the read lights come in, Greenland goes behind the print, night fills the lower half
    'm': (1180, 27, -65, 11, 350, 450),    # Florida's lights run into the word Lisbon
    'i': (1180, 27, -55, 13, 344, 450),    # calm under the words, but few lights and a bright Greenland beside the print
    'g': (1110, 27, -53, 8, 344, 446)}     # good lights; Brazil's dawn sits under the last word of the privacy line
LOOK = dict(exposure=1.10, limb=.28, moon=.6)                          # a stop's fraction under the default and a quieter edge: the photograph leads


def globe(name):
    R, la, lo, roll, tx, ty = CAMERAS[name]; k = dict(radius=R, lat0=la, lon0=lo, roll_deg=roll, when=SCAN['when'])
    x, y = Globe(1206, 2622, cx=0, cy=0, **k).project(*LISBON)[:2]
    k.update(cx=round(tx * 3 - x), cy=round(ty * 3 - y)); g = Globe(1206, 2622, **k)
    L = [dict(c, nights=4) if c['name'] == 'Lisbon' else c for c in cities(upto_year=2019)]     # one visit so far, just arriving
    f = os.path.join(OUT, 'globe-' + hashlib.md5(json.dumps([k, LOOK, [str(c) for c in L]]).encode()).hexdigest()[:8] + '.npy')
    if not os.path.exists(f):
        np.save(f, g.render(L, stops(upto_year=2019), **LOOK))
    return g, np.load(f)


PX, PY, PW, PH = 150, 78, 220, 220 * 4 / 3                    # the print, pt
CROP = (141, 230, 1206, 1650)                                # 3:4 of the source: window light above, table below
FOOT = .66                                                   # where the line leaves the lower edge


def main(out=FINAL, cam='o'):
    s = Screen(); c = s.c
    g, px = globe(cam); s.blit(px)
    lx, ly, _, _ = g.project(*LISBON); lx /= 3; ly /= 3
    sx, sy, up = g.sun_on_screen(*LISBON); n = (sx * sx + sy * sy) ** .5
    print('camera', g.cx, g.cy, g.R, 'sun', round(up, 1), 'deg up, shadow falls', round(sx / n, 2), round(sy / n, 2))

    # the print's shadow on the planet, away from the sun of that morning; space takes no shadow
    disc = skia.Path(); disc.addCircle(g.cx / 3, g.cy / 3, g.R / 3)
    c.save(); c.clipPath(disc, True)
    for off, a, b in ((7, .34, 4), (24, .46, 13)):
        c.drawRect(skia.Rect.MakeXYWH(PX + sx / n * off, PY + sy / n * off + off * .35, PW, PH), paint(0xFF00040C, a, blur=b))
    c.restore()

    # the line: from the print down to the ground, stopping just short of the point
    fx, fy = PX + PW * FOOT, PY + PH; d = ((lx - fx) ** 2 + (ly - fy) ** 2) ** .5; k = 1 - 5.0 / d
    for w, col, a in ((1.7, 0xFF000810, .38), (2 / 3, T.WHITE, .92)):
        c.drawLine(fx, fy, fx + (lx - fx) * k, fy + (ly - fy) * k, paint(col, a, stroke=w, cap='butt'))

    # Lisbon, the place arriving: the same fine daylight point as the rest, in its morning colour, a size up while it is being read
    c.drawCircle(lx, ly, 3.0, paint(0xFF000810, .55)); c.drawCircle(lx, ly, 2.3, paint(T.mix(T.hour_color(9.33), T.WHITE, .55)))

    pic = Image.open('/home/user/v2/assets/photos2/cafe-2019-09-14.png').convert('RGB').crop(CROP)
    draw_photo(s, pic, PX, PY, PW, PH, radius=3, finish=False)

    # words: pure white, or 82% white for the second voice
    print('contrast:', {k: round(contrast_ratio(s, *b), 1) for k, b in {
        'Lisbon': (16, 640, 150, 34), 'September 2019': (16, 676, 160, 20), 'labels': (16, 744, 370, 16, T.TEXT_2P),
        'labels right end': (290, 744, 96, 16, T.TEXT_2P), 'mark and ticks': (16, 724, 370, 16), 'privacy': (16, 776, 300, 18, T.TEXT_2P), 'button': (16, 808, 220, 20)}.items()})
    text(s, 'Lisbon', 16, 670, size=40, width='semiexpanded', weight='semibold')
    text(s, 'September 2019', 16, 696, size=20, width='condensed')
    time_line(s, 740, ticks=sample.life_ticks(until=NOW), labels=sample.year_labels(), graduations=sample.year_graduations(),
              mark=t_date(NOW, sample.LIFE0, sample.LIFE1), color=T.TEXT_2P)
    text(s, 'Reading on this iPhone. Photos stay here.', 16, 792, size=15, color=T.TEXT_2P)
    text(s, 'Continue in background', 16, 828, size=17, weight='semibold')
    status_bar(s); home_indicator(s)
    print('Lisbon at', round(lx), round(ly), s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])

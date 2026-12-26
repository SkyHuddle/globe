"""01 First scan. cd /home/user/v2 && python3 screens/s01_scan.py [out.png]

The app is reading September 2019 and has just found Lisbon. One photograph is held above the planet; it is about to
go down its line to the ground and leave a light there. The globe is cached in out/s01 per camera."""
import hashlib, json, os, sys
sys.path.insert(0, '/home/user/v2')
import numpy as np
from PIL import Image
from kit import *
from scenes.globe2 import Globe
from scenes.world_data import cities, stops

OUT = '/home/user/v2/out/s01'
FINAL = '/mnt/project-files/mockups/v2/01-first-scan.png'
CAM = dict(cx=520, cy=1640, radius=1050, lat0=30, lon0=-38, roll_deg=-13)
LISBON = (38.72, -9.14)
NOW = (2019, 9, 14)


def globe():
    g = Globe(1206, 2622, **CAM)
    L = [dict(c, nights=4, color='#F6C3B0') if c['name'] == 'Lisbon' else c for c in cities(upto_year=2019)]
    f = os.path.join(OUT, 'globe-' + hashlib.md5(json.dumps([CAM, [str(c) for c in L]]).encode()).hexdigest()[:8] + '.npy')
    if not os.path.exists(f):
        np.save(f, g.render(L, stops(upto_year=2019)))
    return g, np.load(f)


PX, PY, PW, PH = 150, 78, 220, 220 * 4 / 3                    # the print, pt
CROP = (141, 230, 1206, 1650)                                # 3:4 of the source: window light above, table below
FOOT = .62                                                   # where the line leaves the lower edge


def main(out=FINAL):
    s = Screen(); c = s.c
    g, px = globe(); s.blit(px)
    lx, ly, _, _ = g.project(*LISBON); lx /= 3; ly /= 3

    # the print's shadow on the planet: far from it, so soft and well offset; space takes no shadow
    disc = skia.Path(); disc.addCircle(CAM['cx'] / 3, CAM['cy'] / 3, CAM['radius'] / 3)
    c.save(); c.clipPath(disc, True)
    c.drawRect(skia.Rect.MakeXYWH(PX + 16, PY + 26, PW, PH), paint(T.BLACK, .78, blur=11))
    c.restore()

    # the line: from the print down to the ground, stopping just short of the light
    fx, fy = PX + PW * FOOT, PY + PH; d = ((lx - fx) ** 2 + (ly - fy) ** 2) ** .5; k = 1 - 3.6 / d
    c.drawLine(fx, fy, fx + (lx - fx) * k, fy + (ly - fy) * k, paint(T.WHITE, .62, stroke=2 / 3, cap='butt'))

    pic = Image.open('/home/user/v2/assets/photos2/cafe-2019-09-14.png').convert('RGB').crop(CROP)
    draw_photo(s, pic, PX, PY, PW, PH, radius=3, finish=False)

    # words
    print('contrast: Lisbon', contrast_ratio(s, 16, 640, 150, 34), 'September 2019', contrast_ratio(s, 16, 676, 160, 20),
          'privacy', contrast_ratio(s, 16, 776, 300, 18, T.TEXT_2), 'labels', contrast_ratio(s, 16, 746, 370, 14, T.TEXT_2), 'button', contrast_ratio(s, 16, 808, 220, 20))
    text(s, 'Lisbon', 16, 670, size=40, width='semiexpanded', weight='semibold')
    text(s, 'September 2019', 16, 696, size=20, width='condensed')
    time_line(s, 740, ticks=sample.life_ticks(until=NOW), labels=sample.year_labels(), graduations=sample.year_graduations(),
              mark=t_date(NOW, sample.LIFE0, sample.LIFE1))
    text(s, 'Reading on this iPhone. Photos stay here.', 16, 792, size=15, color=T.TEXT_2)
    text(s, 'Continue in background', 16, 828, size=17, weight='semibold')
    status_bar(s); home_indicator(s)
    print('Lisbon at', round(lx), round(ly), s.save(out))


if __name__ == '__main__':
    main(*sys.argv[1:])

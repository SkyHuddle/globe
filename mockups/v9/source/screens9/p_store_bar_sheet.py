from p_store_lib import *
from PIL import ImageDraw
CW, CH, G = 1000, 420, 60
C = (('On the passport page', 'passport/02-overview.png', 'after-bar-passport.png', (30, 1230, 1176)), ('On the share picture', 'share/01-share-from-passport.png', None, (161, 945, 1045)), ('On the Home Screen widget', 'widgets/01-home-screen.png', 'after-bar-widgets.png', (66, 512, 594)))
S = Image.new('RGB', (3 * CW + 4 * G, 1290), (11, 12, 14))
def put_row(y, head, new):
    cap_(S, head, G, y + 40)
    for i, (t, a, b, (x0, y0, x1)) in enumerate(C):
        im = Image.open(OUT9 + b if new and b else NOW + a).convert('RGB'); h = (x1 - x0) * CH / CW; im = im.crop((x0, y0, x1, round(y0 + h))).resize((CW * 1, CH), Image.LANCZOS); m = Image.new('L', (CW * 4, CH * 4)); ImageDraw.Draw(m).rounded_rectangle((0, 0, CW * 4 - 1, CH * 4 - 1), 144, fill=255); S.paste(im, (G + i * (CW + G), y + 74), m.resize((CW, CH), Image.LANCZOS))
        cap_(S, t, G + i * (CW + G), y + 74 + CH + 54, 36, 0xFFC9CBD1)
put_row(64, 'Now', False); put_row(64 + 74 + CH + 54 + 80, 'Proposed', True); S.save(OUT9 + 'continent-bar.png'); print(S.size)

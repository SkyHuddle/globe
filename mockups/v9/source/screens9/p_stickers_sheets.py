"""The sticker sheets: one sticker large on the page's paper, now and proposed; and the cut line, close up."""
from p_stickers_common import *
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
def panel(a):
    mode, k, W, H, px, cy = a
    if mode == 'new': import p_stickers_vinyl as V
    else: import vinyl as V; V.style_b.FOLD.clear()              # the app already shows Japan and USA without the baked fold
    s = skia.Surface(W, H); c = s.getCanvas(); c.clear(CREAM); z = px / 112; c.scale(z, z); V.draw(c, k, W / 2 / z, cy / z, 112); return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]
if __name__ == '__main__':
    J = [(m, k, 1206, 1300, 900, 640) for k in ('japan', 'greece', 'united_kingdom', 'costa_rica') for m in ('now', 'new')] + [(m, k, 1206, 1300, 1080, 610) for k in ('portugal', 'brazil', 'australia') for m in ('now', 'new')]
    with ProcessPoolExecutor(2, max_tasks_per_child=1) as p: I = [Image.fromarray(a) for a in p.map(panel, J)]
    for i, k in enumerate(('japan', 'greece', 'united_kingdom', 'costa_rica')): sheet(I[2 * i], I[2 * i + 1], f"ba-sticker-{dict(united_kingdom='uk').get(k, k.replace('_', '-'))}.png"); I[2 * i + 1].save(OUTT + f'after-sticker-{k}.png')
    P = []
    for m in (0, 1):                                             # the lower part of each, where the cut runs under the name
        o = Image.new('RGB', (1206, 3 * 640 + 2 * 30), (0x0B, 0x0C, 0x0E)); [o.paste(I[8 + 2 * j + m].crop((0, 660, 1206, 1300)), (0, 670 * j)) for j in range(3)]; P.append(o)
    sheet(*P, 'ba-cut-line.png'); P[1].save(OUTT + 'after-cut-line.png')

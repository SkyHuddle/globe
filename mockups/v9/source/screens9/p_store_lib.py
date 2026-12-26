"""Shared by the 'store' tests of the polish round: the folder, the before-and-after sheet, a caption in the app's text font."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import numpy as np, skia
from PIL import Image
OUT9 = '/home/user/v2/out/v9t/store/'; NOW = '/mnt/project-files/mockups/v9/'
def rgb(f): return Image.open(f).convert('RGB') if isinstance(f, str) else f
def cap_(im, words, x, y, size=54, color=0xFFFFFFFF, align='left', **k):
    """im: PIL picture, changed in place; x, y in its pixels, baseline."""
    from kit.canvas import Screen
    from kit.text import text
    h = int(size * 2); w = im.width; s = Screen(w, h, 1, bg=0xFF000000); s.blit(np.asarray(im.crop((0, y - int(size * 1.4), w, y - int(size * 1.4) + h)).convert('RGBA')).copy(), 0, 0)
    text(s, words, x, int(size * 1.4), size=size, width='semiexpanded', weight='semibold', color=color, align=align, tracking_em=-.01, **k); s.changed(); im.paste(Image.fromarray(np.asarray(s.snapshot())[..., :3].copy()), (0, y - int(size * 1.4)))
def ba_sheet(now, new, name, gap=60, head=64):
    a, b = rgb(now), rgb(new); assert a.size == b.size, (a.size, b.size); w, h = a.size; S = Image.new('RGB', (2 * w + 3 * gap, h + 2 * gap + head), (11, 12, 14))
    S.paste(a, (gap, gap + head)); S.paste(b, (2 * gap + w, gap + head)); cap_(S, 'Now', gap, 88); cap_(S, 'Proposed', 2 * gap + w, 88); S.save(OUT9 + name); print(OUT9 + name, S.size)

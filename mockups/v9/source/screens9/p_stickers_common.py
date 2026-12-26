"""What the 'stickers' polish tests share: the second-pass stickers in place of today's on every wall, the header with its count on one line, the roomier wall, and the before-and-after sheet."""
import sys, json; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
from q_passport_common import *
import q_passport_common as Q8, c_passport_common as K_, b_stick_it_in_common as B_
OUTT = '/home/user/v2/out/v9t/stickers/'; CA = OUTT + 'cache/'; V8 = '/mnt/project-files/mockups/v9/'
@lru_cache(None)
def new_body(k):
    a = skia.Image.open(CA + f'st_{k}.png').toarray(colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kUnpremul_AlphaType).copy(); al = a[..., 3].astype(np.float32); a[..., 3] = (np.clip((al - 190) / 55, 0, 1) * 255).astype(np.uint8)
    return skia.Image.fromarray(np.ascontiguousarray(a), colorType=skia.kRGBA_8888_ColorType).withDefaultMipmaps()
def stickers(k): return skia.Image.open(CA + 'fold_portugal.png').withDefaultMipmaps() if k == 'portugal' and 'portugal' in Q8.HOLDS else new_body(k)
def use_new(): K_.body = B_.body = stickers; B_.outline.cache_clear()
wall_air = lambda name='air': [tuple(q) for q in json.load(open(CA + name + '.json'))]
def header_count(s, n):
    """The count at the right end of the page's own title line, on the title's baseline: one step larger and black, so it still leads."""
    say(s, n, R, PY0 + 21 + 7.2, 'headline', INK, 'right'); s.changed()
def save(s, name, dot=None, dot_color=PINK, over=None):
    s.changed(); chrome(s, 2, dot=dot, dot_color=dot_color); s.changed()
    if over: over(s.c); s.changed()
    status_bar(s); home_indicator(s); nav.report(); print(s.save(OUTT + name))
def sheet(now, new, out, gap=60, size=54, captions=('Now', 'Proposed')):
    """POLISH2.md's sheet: today's at the left, the proposed one at the right, 60 px of ground round and between, a plain caption over each."""
    from PIL import Image
    A, B = [(Image.open(f).convert('RGB') if isinstance(f, str) else f) for f in (now, new)]; assert A.size == B.size, (A.size, B.size); w, h = A.size; band = 54 + 40; W, H = 2 * w + 3 * gap, h + 2 * gap + band
    s = Screen(W / 3, H / 3, 3, bg=0xFF0B0C0E)
    for i, im in enumerate((A, B)): x = gap + i * (w + gap); s.blit(np.dstack([np.asarray(im), np.full((h, w), 255, np.uint8)]), x / 3, (gap + band) / 3); s.changed(); text(s, captions[i], x / 3, (gap + 40) / 3, size=size / 3, width='semiexpanded', weight='bold', color=WHITE)
    s.changed(); s.save(OUTT + out); print(OUTT + out, Image.open(OUTT + out).size)

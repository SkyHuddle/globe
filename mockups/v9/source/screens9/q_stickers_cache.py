"""Every picture of a country sticker that a screen reads, made once from stickers9/ (vinyl.VERSION) and put where the screens look for it.

    python3 screens9/q_stickers_cache.py                 draw what is missing or out of date, hand it out, stamp it (about 3 minutes from nothing)
    python3 screens9/q_stickers_cache.py check           are all of them new? Lists every file that is not

    import q_stickers_cache                              points the older shared modules at the new pictures in this process. Import it before you draw.
    q_stickers_cache.check()                             raises AssertionError when any picture is not this version's
    q_stickers_cache.fresh(path)                         True when that file is one of this version's pictures

NEW = /home/user/v2/out/v9/stickers/<VERSION>/ :
    st_<key>.png    900 px square, the sticker 600 wide, with its shadow          the wall, tiles, lists (c_passport_common.body, m_tiles._vinyl)
    big_<key>.png   1500 px square, the sticker 1000 wide, with its shadow        a sticker held large, the store pictures
    share_<key>.png 720 wide, cut out, no shadow, straight alpha                  the share pictures
    hi_<key>.png    1420 wide, the same                                           sticker-photo, the peel and the turn
    tile_<key>.png  1100 px square, the sticker 700 wide, with its shadow         the Places tiles and photo rows (m_tiles._vinyl). Its own square of 900 was too low for the
                    tall United Kingdom (930 high at that width) and sliced its rim off; it takes a picture that lies there under its stamp, so this one is put there
    fold_portugal.png, big_fold_portugal.png                                      Portugal with its photo's corner over ("has a photo")
    st_new_zealand_14.png, st_ireland_14.png                                      the plain stickers for countries without a drawing
    wall.json       the calmer page of twenty (q_stickers_page.py)
stamp.json there holds the hash of the sticker code and of every picture."""
import sys, os, json, hashlib, glob, shutil; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import numpy as np, skia
import vinyl
VERSION = vinyl.VERSION; V9 = '/home/user/v2/out/v9/'; NEW = V9 + f'stickers/{VERSION}/'; KEYS = vinyl.COUNTRIES + vinyl.EXTRA; PLAIN = ('new_zealand', 'ireland')
assert os.path.realpath(vinyl.__file__) == '/home/user/v2/stickers9/vinyl.py', 'an old sticker folder comes first on sys.path: ' + vinyl.__file__
os.makedirs(NEW, exist_ok=True)
sha = lambda f: hashlib.sha1(open(f, 'rb').read()).hexdigest()
def tile_stamp():
    """m_tiles._stamp(), the ending under which it looks for a sticker, worked out here without importing it (q_globe wants to come first)."""
    d = '/home/user/v2/stickers9/'; return hashlib.md5(b''.join(open(d + f, 'rb').read() for f in sorted(os.listdir(d)) if f.endswith('.py'))).hexdigest()[:8]
def code(): return hashlib.sha1(b''.join(open(f, 'rb').read() for f in sorted(glob.glob('/home/user/v2/stickers9/vinyl*.py') + ['/home/user/v2/stickers9/style_b.py']))).hexdigest()

def places():
    """Where screens look: {file: the new picture it must equal}."""
    out = {}
    for k in KEYS:
        out[V9 + f'share/st_{k}.png'] = f'share_{k}.png'; out[V9 + f'app-store/st_{k}.png'] = f'big_{k}.png'; out[V9 + f'sticker-photo/hi_{k}.png'] = f'hi_{k}.png'
        for d in ('tiles/', 'places-tab/tiles/'): out[V9 + d + f'st_{k}.png'] = f'st_{k}.png'
        out[V9 + f'tiles/st_{k}_{tile_stamp()}.png'] = f'tile_{k}.png'
    for k in ('japan', 'united_states'):                      # "flat" once meant "without the decorative corner": no sticker has one now, so these are the plain pictures under their old names
        out[V9 + f'passport/flat_{k}.png'] = f'st_{k}.png'; out[V9 + f'share/flat_{k}.png'] = f'share_{k}.png'; out[V9 + f'app-store/flat_{k}.png'] = f'big_{k}.png'
    out[V9 + 'passport/fold_portugal.png'] = 'fold_portugal.png'; return out

def use():
    """Point the older shared modules, which read out/v4, out/v5 and out/v7, at the new pictures. The new wall.json comes with it: load('wall') is the calmer page."""
    import c_passport_common as K, b_stick_it_in_common as B, y_stick_it_in_plain as P
    K.SC = B.SC5 = P.DIR = NEW; C, MT = sys.modules.get('c_places_common'), sys.modules.get('m_tiles')      # not imported here: q_globe wants to come before them
    if C: C.CACHE = NEW
    for m in list(sys.modules.values()):                      # copies of that name in modules that were imported earlier
        for n in ('CACHES',):
            v = getattr(m, n, None) if '/v2/screens9/' in (getattr(m, '__file__', '') or '') else None
            if isinstance(v, tuple) and v and all(isinstance(d, str) for d in v) and v[0] != NEW: setattr(m, n, (NEW, *v))
    for f in (K.body, B.body, B.outline, getattr(MT, '_vinyl', None)):
        if hasattr(f, 'cache_clear'): f.cache_clear()

def fresh(f): return os.path.exists(f) and sha(f) in _hashes()
def _hashes(): return set(json.load(open(NEW + 'stamp.json'))['files'].values())
def stale():
    if not os.path.exists(NEW + 'stamp.json'): return ['nothing drawn yet: run q_stickers_cache.py']
    s = json.load(open(NEW + 'stamp.json')); bad = [] if s['code'] == code() else ['the sticker code changed after the pictures were made']
    bad += [n for n, h in s['files'].items() if not os.path.exists(NEW + n) or sha(NEW + n) != h]
    return bad + [f for f, n in places().items() if not os.path.exists(f) or os.path.islink(f) or sha(f) != s['files'].get(n)]
def check(): b = stale(); assert not b, ('stickers are not all new (python3 screens9/q_stickers_cache.py): ', b[:5]); return True

def one(k):
    from PIL import Image
    for n, z in (('st', 3), ('big', 5)): s = skia.Surface(300 * z, 300 * z); c = s.getCanvas(); c.clear(0); c.scale(z, z); vinyl.draw(c, k, 150, 150, 200); s.makeImageSnapshot().save(NEW + f'{n}_{k}.png', skia.kPNG)
    a = np.zeros((1100, 1100, 4), np.uint8); s = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(1100, 1100, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, 4400); vinyl.draw(s.getCanvas(), k, 550, 550, 700); s.flushAndSubmit(); assert not a[[0, -1]].any() and not a[:, [0, -1]].any(), (k, 'runs out of its square'); s.makeImageSnapshot().save(NEW + f'tile_{k}.png', skia.kPNG)
    for n, w in (('share', 720), ('hi', 1420)):
        a, _, _ = vinyl.style_b.render(k, 1, w / 2); al = a[..., 3]; body = np.clip((al - .75) / .22, 0, 1); im = np.dstack([np.clip(a[..., :3] / np.maximum(al, 1e-4)[..., None], 0, 1), body]); ys, xs = np.where(body > .5); im = im[ys.min() - 4:ys.max() + 5, xs.min() - 4:xs.max() + 5]; Image.fromarray((im * 255 + .5).astype(np.uint8), 'RGBA').save(NEW + f'{n}_{k}.png')
    return k
def put(src, dst):
    """A copy that takes the place of what is there; a link to an older set is replaced, never written through."""
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copyfile(src, dst + '.new'); os.replace(dst + '.new', dst)
def fold():
    """Portugal with its photo looking out of the folded corner, by sticker-photo's own code from the new front."""
    import q_sticker_photo_common as C; C.TMPP = NEW; C.front_rgba.cache_clear(); import q_sticker_photo_7 as P, q_passport_flat as F
    a = np.asarray(skia.Image.open(NEW + 'st_portugal.png').toarray())[..., 3] > 217; n = a.shape[0]; ys, xs = np.nonzero(a.any(1))[0], np.nonzero(a.any(0))[0]; box = [v / n * 1.5 - .75 for v in (xs[0], ys[0], xs[-1] + 1, ys[-1] + 1)]
    b, q = P.peek('portugal'); F.seat(q.img, q.w, q.h, b.W, box, NEW + 'fold_portugal.png'); F.seat(q.img, q.w, q.h, b.W, box, NEW + 'big_fold_portugal.png', 1500)
def make(everything=False):
    from concurrent.futures import ProcessPoolExecutor
    old = json.load(open(NEW + 'stamp.json')) if os.path.exists(NEW + 'stamp.json') else {}; again = everything or old.get('code') != code()
    todo = [k for k in KEYS if again or not all(os.path.exists(NEW + f'{n}_{k}.png') for n in ('st', 'big', 'tile', 'share', 'hi'))]
    if todo:
        with ProcessPoolExecutor(3) as p: print('drawn', *p.map(one, todo))
    use(); import q_stick_it_in_plain, y_stick_it_in_plain as P      # the first puts its new recipe into the second
    for k in PLAIN:
        if again: P.plain.__globals__['os'].path.exists(NEW + f'st_{k}_{P.VERSION}.png') and os.replace(NEW + f'st_{k}_{P.VERSION}.png', NEW + f'old_{k}.png')
        P.plain(k)
    if again or not os.path.exists(NEW + 'fold_portugal.png'): fold()
    import q_stickers_page as SP; json.dump([list(q) for q in SP.WALL], open(NEW + 'wall.json', 'w'))
    for dst, src in places().items(): put(NEW + src, dst)
    files = {os.path.basename(f): sha(f) for f in sorted(glob.glob(NEW + '*.png')) if not os.path.basename(f).startswith('old_')}; json.dump(dict(version=VERSION, code=code(), files=files), open(NEW + 'stamp.json', 'w'), indent=1); check(); print('all new, version', VERSION, len(files), 'pictures,', len(places()), 'places')

if __name__ == '__main__':
    if 'check' in sys.argv: b = stale(); print('all new' if not b else '\n'.join(map(str, b)))
    else: make('all' in sys.argv)
else: use()

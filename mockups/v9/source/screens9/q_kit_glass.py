"""The one glass of the app (v9): it takes the colour of the page it lies on. u_kit.glass() and everything built on it use this; screens call u_kit, not this file.

    pane(s, x, y, w, h, rt, rb, tone=None, up=0, sdf=None)      draw a piece of glass over whatever is on the canvas
    page_tone(s, x, y, w, h)  -> tone                           the colour of the page round a rectangle, as three numbers 0..1
    body_of(tone, up=0)       -> the glass's own colour         one lightness on every page (up: a step lighter, for a button that lies on a navy card)

A screen whose page has one known colour says so once: s.page_tone = NAVY (q_kit_book.navy_ground does). Then every piece of glass on it is the same glass, also
where it touches cream paper (a dark grey sheet that rises over the page is looked at for itself). Without that, the page is looked at: near-black gives a cool near-neutral, the sea a navy, yellow land a warm dark grey.

VALUES  tint .72 on a dark page rising to .86 over anything bright behind it (it was .93 everywhere) · its own light .30 (.22) · shadow .16 (.13) · blur 24.
        body on navy #122440, on near-black #191B21. The strength of the hue is capped: .19 for blue and violet, .095 for green, .03 for yellow, orange, coral and cream,
        because a dark warm glass turns to brown."""
import numpy as np
from scipy import ndimage as ndi
LUM = np.array([.2126, .7152, .0722], np.float32)
_h = lambda v: np.array([v >> 16 & 255, v >> 8 & 255, v & 255], np.float32) / 255
NAVY, DARK = _h(0x0C2145), _h(0x0B0C0E)                        # the two pages of the app, as tones
TINT, BRIGHT, LIGHT, SHADOW, BLUR = .72, .86, .30, .16, 24.
LIFT = np.array([.098, .101, .112], np.float32)
_NAVY_BODY, _DARK_BODY = _h(0x122440), _h(0x191B21)


def body_of(tone, up=0.):
    t = np.asarray(tone, np.float32); d = t - float(t @ LUM); spread = float(np.ptp(t)); near = float(np.clip((spread - .015) / .13, 0, 1))
    warm = float(np.clip((t[0] - t[2]) / max(spread, 1e-3), 0, 1)) if spread > .02 else 0.      # 1 where red leads blue: yellow, orange, coral, cream
    blue = float(np.clip((t[2] - t[1]) / max(spread, 1e-3) * 2, 0, 1)); cap = (.095 + .092 * blue) * (1 - warm) + .030 * warm; hue = d / max(spread, 1e-3) * min(cap, spread * (1.05 - .6 * warm)); hue = hue - float(hue @ LUM)
    base = float(_DARK_BODY @ LUM) * (1 - near) + float(_NAVY_BODY @ LUM) * near; cool = _DARK_BODY - float(_DARK_BODY @ LUM)
    return np.clip(base + hue + up * np.array([.62, .98, 1.55], np.float32) + cool * (1 - near) * (1 - warm), 0, 1)


def cooled(a, keep=.25):
    """Warm colours taken most of the way to grey. Before anything is mixed or blurred: coral beside the sea would otherwise average to plum, and alone it gives brown."""
    lum = (a @ LUM)[..., None]; hot = np.clip((a[..., :1] - a[..., 2:]) / .30, 0, 1); return lum + (a - lum) * (1 - (1 - keep) * hot), hot


def page_tone(s, x, y, w, h, pad=26):
    S = s.s; a = s.snapshot(); x0, y0 = max(int((x - pad) * S), 0), max(int((y - pad) * S), 0); x1, y1 = min(int((x + w + pad) * S), a.shape[1]), min(int((y + h + pad) * S), a.shape[0])
    m = cooled(a[y0:y1:4, x0:x1:4, :3].reshape(-1, 3).astype(np.float32) / 255)[0].mean(0); known = getattr(s, 'page_tone', None)
    if known is None or (float(m @ LUM) < .25 and float(np.ptp(m)) < .06): return m      # a dark grey sheet that lies over the page has its own glass
    return np.asarray(known, np.float32)


def box_sdf(X, Y, w, h, rt, rb):
    r = np.where(Y < h / 2, rt, rb); qx = np.abs(X - w / 2) - (w / 2 - r); qy = np.abs(Y - h / 2) - (h / 2 - r)
    return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r


def pane(s, x, y, w, h, rt=None, rb=None, tone=None, up=0., sdf=None, tint=TINT, shadow=SHADOW):
    S = s.s; arr = s.snapshot(); cap = min(w, h) / 2; f_ = sdf or box_sdf
    rt = cap if rt is None else min(rt, w / 2); rb = rt if rb is None else min(rb, w / 2)
    body = body_of(page_tone(s, x, y, w, h) if tone is None else tone, up).astype(np.float32); M = 44
    x0, y0 = max(int((x - M) * S), 0), max(int((y - M) * S), 0); x1, y1 = min(int((x + w + M) * S), arr.shape[1]), min(int((y + h + M) * S), arr.shape[0])
    back = arr[y0:y1, x0:x1, :3].astype(np.float32) / 255; yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32); px, py = (xx + .5) / S - x, (yy + .5) / S - y
    f = lambda a, b: f_(a, b, w, h, rt, rb); d = f(px, py); cov = np.clip(.5 - d * S, 0, 1); e = .5
    nx, ny = f(px + e, py) - f(px - e, py), f(px, py + e) - f(px, py - e); ln = np.maximum(np.hypot(nx, ny), 1e-4); nx /= ln; ny /= ln; depth = np.clip(-d, 0, None)
    # shadow: a wide soft one that seats it and a close one that lifts the edge, in the page's own dark
    deep = body * .16; a = shadow * np.exp(-np.clip(f(px, py - 8) + 5, 0, None) ** 2 / (2 * 13.0 ** 2)); b = shadow * .55 * np.exp(-np.clip(f(px, py - 1.5), 0, None) ** 2 / (2 * 3.2 ** 2))
    k = (1 - (1 - a) * (1 - b))[..., None]; out = back * (1 - k) + np.minimum(back, deep) * k
    # what is behind, blurred: warm colours calmed in the middle, true in the lens at the edge
    q = 3; H, W = back.shape[:2]
    def less(a): a = np.pad(a, ((0, -H % q), (0, -W % q), (0, 0)), 'edge'); return a.reshape(a.shape[0] // q, q, a.shape[1] // q, q, 3).mean((1, 3))
    calm, hot = cooled(back); calm = less(np.dstack([np.clip(calm, 0, 1) ** 2.2])); true = less(back ** 2.2); hot = ndi.gaussian_filter(hot[..., 0], 8 * S, mode='nearest')[..., None]
    soft = lambda a, sig: ndi.gaussian_filter(a, (sig * S / q, sig * S / q, 0), mode='nearest')
    def sample(im, sx, sy): return np.dstack([ndi.map_coordinates(im[..., i], [(sy - 1) / q, (sx - 1) / q], order=1, mode='nearest') for i in range(3)])
    band = min(9.0, h * .2); t = np.clip(1 - depth / band, 0, 1); bend = (1 - np.sqrt(np.clip(1 - t * t, 0, 1))) * band * 2.6      # the lens: the edge gathers from further in
    sx, sy = (xx - x0) - nx * bend * S, (yy - y0) - ny * bend * S; k = (.72 * t ** 1.6)[..., None]
    g = np.clip(sample(soft(calm, BLUR), sx, sy) * (1 - k) + sample(soft(true, 1.6), sx, sy) * k, 0, None) ** (1 / 2.2)
    lum = (g @ LUM)[..., None]; g = np.clip(lum + (g - lum) * 1.38, 0, None) * (.98 / (1 + 1.15 * lum))
    # the body: thinner at the edge, where light travels, and denser over anything bright, so words keep their contrast and paper does not turn it grey
    full = tint + (BRIGHT - tint) * np.maximum(np.clip((lum - .18) / .5, 0, 1), hot); tt = full * (1 - .50 * t ** 1.5)[..., None]; g = g * (1 - tt) + body * tt
    v = np.clip(py / min(h, 90), 0, 1)[..., None]; g = g + LIFT * LIGHT * (1.12 - .42 * v) * np.exp(-lum * 7)
    # rim: a dark hairline, then the highlight, brightest up and left, a faint return at the lower right
    lit = np.clip(-(nx * .45 + ny * .893), 0, 1); far = np.clip(nx * .45 + ny * .893, 0, 1); amb = np.clip(lum[..., 0], 0, 1)
    g = g * (1 - .26 * np.exp(-np.clip(depth - .9, 0, None) / 1.5) * (1 - .6 * lit))[..., None]
    line = np.clip(1.2 - np.abs(depth - .60) / .40, 0, 1); glow = np.exp(-np.clip(depth - .6, 0, None) / 2.2)
    li = line * (.10 + (.50 + .55 * amb) * lit ** 1.6 + (.20 + .34 * amb) * far ** 3) + glow * (.09 + .10 * amb) * lit ** 2
    tone_ = np.clip(.72 + .28 * g / np.maximum(g.max(-1, keepdims=True), .05), 0, 1); g = g + (tone_ - g) * np.clip(li, 0, .9)[..., None]
    out = out * (1 - cov[..., None]) + np.clip(g, 0, 1) * cov[..., None]; ring = np.clip(1 - np.abs(d + .02) / .42, 0, 1) * .36 * (1 - .6 * lit); out = out * (1 - ring[..., None])
    n = np.random.default_rng(7).random(out.shape[:2])[..., None] - .5; res = np.clip(out * 255 + .5 + n * 1.1, 0, 255).astype(np.uint8)
    arr[y0:y1, x0:x1, :3] = np.where((d < 43)[..., None], res, arr[y0:y1, x0:x1, :3]); s.changed()

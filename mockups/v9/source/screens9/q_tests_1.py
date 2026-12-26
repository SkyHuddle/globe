"""Light test 1: the Map by day. The new globe's own ball (ball_home.png) and the new home's own markers, counts and bar, under a sky. Nothing is rendered."""
import q_globe as G
from q_globe import *
from kit.chrome import status_bar, home_indicator
from PIL import Image
SCR = '/home/user/v2/out/v9/tests/'; SKY = ((0, 0xFF0F4FB4), (.16, 0xFF1C63CB), (.42, 0xFF4F97E8), (.70, 0xFF9CCBF6), (1, 0xFFDCEEFB))


def day():
    s = Screen(); s.c.drawRect(skia.Rect.MakeWH(402, 874), paint(shader=linear(0, 0, 0, 874, [c for _, c in SKY], [p for p, _ in SKY])))
    g = Globe(1206, 2622, **CAMERA); s.globe = g; cx, cy, r = g.cx / 3, g.cy / 3, g.R / 3
    H = 60; f = lambda q: (r + q) / (r + H); s.c.drawCircle(cx, cy, r + H, paint(shader=radial(cx, cy, r + H, [0x00FFFFFF, 0x00FFFFFF, 0x7AFFFFFF, 0x40FFFFFF, 0x1AFFFFFF, 0x07FFFFFF, 0x00FFFFFF], [0, f(-6), f(0), f(9), f(22), f(40), 1])))      # the air round it
    a = np.asarray(Image.open('/home/user/v2/out/v9/ball_home.png').convert('RGBA')).astype(np.float32); n = a.shape[0]; yy, xx = np.mgrid[0:n, 0:n] - (n - 1) / 2; d = np.hypot(yy, xx); R = n / 2.4
    c = a[..., :3]; hi, lo = c.max(-1), c.min(-1); own = np.clip(((hi - lo) / np.maximum(hi, 1) - .30) / .25, 0, 1) * (c[..., 2] < hi - 12)      # the visited colours stay as they are
    own = own[..., None]; lit = 255 * (c / 255) ** np.float32([.80, .66, .60]) * np.float32([.98, 1.04, 1.06]); c[:] = lit * (1 - own) + np.minimum(c * 1.06, 255) * own      # sea and empty land in daylight; the far side is no longer night
    c += (np.float32([176, 214, 250]) - c) * (np.clip((d / R - .80) / .20, 0, 1) ** 2.2 * .62)[..., None]; a[..., 3] = 255 * np.clip(R - d + .5, 0, 1)      # by day the edge is haze, not shade
    im = skia.Image.fromarray(np.ascontiguousarray(np.clip(a, 0, 255).astype(np.uint8)), skia.kRGBA_8888_ColorType, skia.kUnpremul_AlphaType).withDefaultMipmaps(); z = r * 1.2
    s.c.drawImageRect(im, skia.Rect.MakeXYWH(cx - z, cy - z, 2 * z, 2 * z), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); s.changed()
    G._markers(s, 'auto'); counts_row(s); wheel_button(s); chrome(s, 0); status_bar(s); home_indicator(s, True); s.changed(); return s


if __name__ == '__main__':
    def no(*a, **k): raise RuntimeError('no rendering here')
    Globe.render = no; s = day(); print(s.save(SCR + 'map-day.png'))

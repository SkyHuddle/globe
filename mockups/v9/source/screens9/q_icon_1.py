"""The app icon (A): the passport cover's striped ball on the cover's cobalt. The ball is drawn by the cover's own function, p4_00_cover.globe4 (the one q_kit_cover.cover() calls), with the
cover's own colours, belt order and joints, so if the cover's ball changes, the icon changes with it. An icon is seen at 60 px, so three things are asked of that function here:
  four fat belts instead of five (Africa's hair-thin orange one is left out), fat joints, and no centre line. No gold, no cloth grain, no shadow: iOS lays its own light on icons.
python3 q_icon_1.py          writes app-icon/icon-1024.png, a full square without transparency, and icon-preview.png"""
from q_store_common import *
import p4_00_cover as V
from PIL import ImageDraw, ImageFilter
N = 1024; OUT_ICON = '/mnt/project-files/mockups/v9/app-icon/'; os.makedirs(OUT_ICON, exist_ok=True)
R_BALL, JOINT = 372, 34                                      # the ball's radius and the width of the lines between its belts, of 1024
BELTS = dict(NA=26, SA=20, EU=33, AS=21)                     # their heights in parts of 100, for the eye: on the cover each belt is the countries' true share
CURVE = (.56 / .58, 1.10 / 1.06)                            # the curved lines against the cover's
SKY = [0xFF3A4CD6, 0xFF2230A2]                               # the cobalt, lit from above
LINE = 0xFF2B3ABB                                            # its middle: what shows between the belts


class _NoCentre:
    """The canvas as globe4 sees it: without its straight centre line, and with the two curved lines a little straighter at the poles, where fat lines would otherwise close up (the approved icon)."""
    def __init__(self, c): self._c = c
    def __getattr__(self, k): return getattr(self._c, k)
    def drawLine(self, *a): pass
    def drawOval(self, r, p): w, h = r.width() / 2 * CURVE[0], r.height() / 2 * CURVE[1]; self._c.drawOval(skia.Rect.MakeLTRB(r.centerX() - w, r.centerY() - h, r.centerX() + w, r.centerY() + h), p)
class _On:
    def __init__(self, c): self.c = _NoCentre(c)


def ball(c, cx, cy, r, joint, line=LINE):
    """The cover's ball with the icon's belts."""
    order = [k for k, _ in V.SHARE if k in BELTS]; assert order == list(BELTS), order      # the cover's own order, north to south
    h = 2 * r - joint * (len(order) - 1); unit = (2 * r - 4 * joint) / 19; keep = V.SHARE; V.SHARE = [(k, h * BELTS[k] / 100 / unit) for k in order]
    c.drawCircle(cx, cy, r - .5, paint(line))                # one even tone between the belts, whatever the ground does behind them
    try: V.globe4(_On(c), cx, cy, r, line, joint)
    finally: V.SHARE = keep


def icon_art():
    s = Screen(N, N, 4, bg=V.COVER); s.c.drawRect(skia.Rect.MakeWH(N, N), skia.Paint(Dither=True, Shader=linear(0, 0, 0, N, SKY, [0, 1]))); ball(s.c, N / 2, N / 2, R_BALL, JOINT); s.changed(); return Image.fromarray(np.asarray(s.snapshot())[..., :3].copy()).reduce(4)      # drawn four times as large: where a line meets the ball's edge no hair of the belt's colour is left


# ---- the preview sheet ---------------------------------------------------------------
def masked(im, z):
    """The icon at z px and iOS's rounded mask for it."""
    k = 4; m = Screen(z, z, k, bg=0xFF000000); m.c.drawPath(rrect(0, 0, z, z, z * .2237, .32), paint(WHITE)); m.changed(); al = Image.fromarray(np.asarray(m.snapshot())[..., 0].copy()).resize((z, z), Image.LANCZOS); return im.resize((z, z), Image.LANCZOS), al


def put_icon(P, im, z, x, y, shade=.0):
    q, m = masked(im, z)
    if shade: d = Image.new('L', P.size); d.paste(m, (x, y + round(z * .035))); P.paste((14, 20, 40), (0, 0), d.filter(ImageFilter.GaussianBlur(z * .05)).point(lambda v: int(v * shade)))
    P.paste(q, (x, y), m)


def round_(im, r):
    k = 3; m = Image.new('L', (im.width * k, im.height * k)); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width * k - 1, im.height * k - 1), r * k, fill=255); return m.resize(im.size, Image.LANCZOS)


def preview(im):
    """Left: at 180, 120 and 60 px on a dark and on a light wallpaper, true pixels. Right: the icon beside the cover it comes from."""
    G_, W1, H1 = 60, 620, 540; S = Image.new('RGB', (3 * G_ + W1 + 1240, 3 * G_ + 2 * H1), (11, 12, 14))
    for i, (t, u, sh) in enumerate((((18, 26, 48), (52, 34, 84), .5), ((190, 211, 236), (244, 222, 200), .22))):
        g = np.linspace(0, 1, H1)[:, None, None]; P = Image.fromarray((np.array(t) * (1 - g) + np.array(u) * g + np.zeros((H1, W1, 3)) + .5).astype(np.uint8)); x = 75
        for z in (180, 120, 60): put_icon(P, im, z, x, H1 // 2 - z // 2, sh); x += z + 55
        S.paste(P, (G_, G_ + i * (H1 + G_)), round_(P, 60))
    import q_kit_cover as KC
    P = Image.new('RGB', (1240, 2 * H1 + G_)); s = KC.cover(person=False); c = Image.fromarray(np.asarray(s.snapshot())[..., :3].copy()); top = c.crop((0, 262, 1206, 2202)); k = P.height / top.height; top = top.resize((round(top.width * k), P.height), Image.LANCZOS)
    from scipy import ndimage as ndi
    col = lambda q: np.repeat(ndi.gaussian_filter1d(np.asarray(top)[:, q].astype(np.float32).mean(1, keepdims=True), 30, axis=0), 1240, 1); x0 = 36; e = np.concatenate([col(slice(0, 4))[:, :x0], col(slice(-4, None))[:, x0:]], 1)
    P.paste(Image.fromarray((e + np.random.default_rng(1).random(e.shape[:2])[..., None]).clip(0, 255).astype(np.uint8)), (0, 0)); P.paste(top, (x0, 0)); z = 420; put_icon(P, im, z, (x0 + top.width + 1240 - z) // 2 - 14, P.height // 2 - z // 2, .5); S.paste(P, (2 * G_ + W1, G_), round_(P, 60)); return S


if __name__ == '__main__':
    im = icon_art(); im.save(OUT_ICON + 'icon-1024.png'); a = np.asarray(im); print(im.mode, im.size, 'corners', a[0, 0], a[-1, -1])
    old = np.asarray(Image.open('/home/user/v2/out/v9t/store/icon-a.png').convert('RGB')).astype(int); d = np.abs(old - a).max(-1); print('against the approved A: pixels that differ by more than 8 of 255:', round(float((d > 8).mean() * 100), 2), '%')
    preview(im).save(OUT_ICON + 'icon-preview.png')

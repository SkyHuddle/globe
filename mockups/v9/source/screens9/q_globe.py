"""THE GLOBE (v9): the whole ball, north up, lit from the upper left, standing in its own lit navy air. Import it, do not edit it.

HOW ANOTHER SCRIPT GETS A GLOBE SCREEN
    import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
    import q_globe                      # FIRST, before any y_/w_/t_/b_ module: those then draw the new globe by themselves
    from y_whatever_common import *     # your flow's own helpers, as before
    from q_globe import *               # LAST: brings the kit (u_kit) and the new globe_screen(), home(), CAMERA ...

    s = home()                                          # the Map at rest: whole ball, merged numbered markers, counts, wheel button
    s = globe_screen(camera, dim, counts, highlight, markers=..., colors=...)      # same arguments as u_kit.globe_screen
        camera     a Globe dict (px of a 1206 x 2622 canvas); None = CAMERA, the rest view. TOUCHED = a pinch in on North America.
        markers    'auto' (default): numbered drops at world distance, single ones from radius 850 px | 'pins' | 'groups' | None
        visited=, states=    which places are coloured; default the sample traveller's 19 countries and 23 states. visited=() is the empty ball.
        dots=False           leave out the ringed dots of tiny countries
    g, px = picture(camera, visited, states)            # drop-in for `planet()` in the year wheel: the globe and its H x W x 3 picture.
                                                        # As with the old globes: s.blit(px, 0, 0); space(s)   (space() must follow, once)
    Globe(1206, 2622, **camera).render(visited, states) # the same without the disk cache; .project(lat, lon) as before
    ball(size=1200, visited=None, states=None) -> RGBA uint8, the lit ball alone on transparent, for posters, store pictures, icons
    marker(s, x, y, h=18)   drop(s, x, y, n)            # one place; a group with its number. Tip at x, y (points). Both cast a soft contact shadow.

    wheel_button(s)      wheel_icon(s, cx, cy)          # the button that opens the year wheel, with the wheel's own small coloured picture
    stepped(colour or picture, amount=1.)               # LAND THAT STEPS BACK. The one way to dim a globe: see below
    step_back(s, amount=1., keep=None, stay=None)       # the same, for everything drawn on a Screen so far

THE AIR             picture(), globe_screen() and home() put a wide soft navy glow behind a whole ball: no stars, and gone at the very top of the screen and at
                    the tab bar, where the ground is #0B0C0E. It goes by the camera alone: full up to a radius of 600 px, none from 940 px on (the ball then
                    fills the screen and keeps only its bright edge). Leave it out with sky=0. ball() never has it.
FAR AND NEAR        LOOK is the ball seen whole. Closer in, the values of NEAR take over between the same two radii: a deeper sea and calmer land, so that a
                    screen full of water is never brighter than a map tile in Places.
STEPPING BACK       never multiply a globe toward black or GROUND: coral turns brick, yellow mustard, orange brown. stepped() keeps every colour in its own hue and
                    takes about half its strength and some of its light (STEP), hills and white borders kept: coral stays a muted coral, yellow a muted warm yellow,
                    so a continent is still known by its colour. Sea and slate only grow darker, the ground stays as it is. amount: 1 = clearly behind (a count is tapped, a sheet stands in front),
                    .8 behind a lifted country and a sheet, .32 = a breath (neighbours on a map one still reads). It takes 0xFFRRGGBB, '#RRGGBB' or an H x W x 3 array of 0..255, and gives back the same kind.
MARKERS             the places of one continent share a marker while they lie within 100 points, and also while the continent shows less than ROOM square
                    points of colour for each marker: so Europe is one number at rest and splits by itself on the way in.
ON A LIGHT GROUND   ball(glow=0, halo=0) leaves out the blue halo, which looks grey on yellow or paper; bounce=0 the blue light on the far edge.
CAREFUL             Helpers with picture files of their own may still load an OLD globe: name such files after VERSION, or use picture(...).

KEEP      roll_deg=0 (north up) in every camera, and at rest the whole ball in view: CAMERA = radius 570 px (190 pt), centre (201, 456) pt.
PICTURES  are cached in /home/user/v2/out/v9/globes/. Raise VERSION when the look changes. Render ONE at a time.
LOOK      visited places are exactly their continent's colour and keep it on the far side. render(**{key: value}) overrides any entry of LOOK, near or far.
"""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import functools, hashlib, os
import numpy as np, skia
from scipy import ndimage as ndi
import b_common as _B
from u_kit import *
import u_kit as _K
from scenes import globe4b as _G4
from scenes.globe2 import lin, srgb, vec, smooth
from scenes.globe4 import CONTINENT, CONT, STATES, _rings, _state_rings
from scenes.world_data import cities, COUNTRIES

VERSION = 6
CACHE = '/home/user/v2/out/v9/globes/'; os.makedirs(CACHE, exist_ok=True)
CAMERA = dict(cx=603, cy=1368, radius=570, lat0=35, lon0=-51, roll_deg=0)
TOUCHED = dict(cx=640, cy=1572, radius=1158, lat0=40, lon0=-83, roll_deg=0)
VISITED = tuple(k for k, *_ in COUNTRIES)
SPLIT = 850                                                  # px radius from which markers stand alone

LOOK = dict(
    light=(-.56, .56, .61),            # towards the lamp: x right, y up, z to the viewer
    ambient=.20, reach=(-.44, .56),    # what the far side keeps (linear light); where the light starts and where it is full
    sea='#1656A8', shoal='#2B9AD6', shelf=.80,
    land='#678094', ground=.80,        # unvisited land, and how strongly hills show in it
    tint_relief=.27,                   # hills in the visited colours
    borders=.16, coast=.20,            # faint lines between unvisited countries, and along their shores
    spot=(-.50, .52, .69), shine=.30, gleam=.085,        # the soft highlight: where on the ball, on water, on land
    rim=.75, halo=.42, glow=.030,      # the bright edge on the lit side: inside, just outside, and the wide soft halo
    under=.42,                         # soft shade a visited country throws on what lies beside it
    keep=.74,                          # visited land never keeps less light than this (linear), however far it lies from the lamp
    bounce=.42, bounce_col='#1D5FB4',  # the lit air shines back on the far edge, so that edge melts into it instead of ending as a dark line
    sky=1.0, sky_near=(20, 62, 120), sky_far=(17, 42, 92),      # the air behind the ball: close to it, and far out (screened over GROUND)
    dots=True)

EMPTY = dict(land='#7C97AC', ground=1.05, coast=.30, borders=.10)      # with nothing visited the land may shine a little: nothing competes with it
NEAR = dict(sea='#0F3F7B', shoal='#1A72B2', shelf=.68, land='#5E7588', shine=.12, glow=.040, bounce=0., sky=0.)      # the same ball so close that it fills the screen
ZOOM = 600, 940                                              # px radius: seen whole up to the first, close up from the second


def _mix_look(K, k):
    """LOOK on its way to NEAR, k = 0..1."""
    if k <= 0: return K
    hx = lambda c: np.array([int(c[j:j + 2], 16) for j in (1, 3, 5)], float); out = dict(K)
    for n, v in NEAR.items(): out[n] = '#%02X%02X%02X' % tuple(int(q + .5) for q in hx(K[n]) * (1 - k) + hx(v) * k) if isinstance(v, str) else K[n] * (1 - k) + v * k
    return out


class Globe(_G4.Globe):
    """globe4b's geometry and fills, a new light and new grounds. Same constructor, same render(visited, states)."""
    def __init__(self, width=1206, height=2622, cx=603, cy=1368, radius=570, lat0=35, lon0=-51, roll_deg=0, month=7):
        super().__init__(width, height, cx, cy, radius, lat0, lon0, roll_deg, month)
        self.args = dict(cx=cx, cy=cy, radius=radius, lat0=lat0, lon0=lon0, roll_deg=roll_deg)
        self.unit = width / 1206                             # canvas pixels per 3x pixel
        self.px = self.unit * float(np.clip((radius / self.unit / 1130) ** .5, .62, 1.15))      # lines grow slower than the ball
        self.shade = {k: CONTINENT[c] for k, c in CONT.items()}

    def _lamp(self, K):
        a = np.array(K['light'], np.float64); a /= np.linalg.norm(a); return a

    def look(self, visited=(), states=(), **look):
        """The light and grounds for this camera: LOOK, moved toward NEAR as the ball comes closer, then whatever the caller asked for."""
        return {**_mix_look({**LOOK, **({} if visited or states else EMPTY)}, float(smooth(*ZOOM, self.R / self.unit))), **look}

    def _light(self, nx, ny, nz, K):
        """Brightness 0..1 of the ball where its surface faces (nx, ny, nz) on screen, y up. Close up the falloff is milder."""
        a = self._lamp(K); near = float(smooth(750, 2300, self.R / self.unit)); amb = K['ambient'] + (.52 - K['ambient']) * near
        return amb + (1 - amb) * smooth(*K['reach'], nx * a[0] + ny * a[1] + nz * a[2])

    def layers(self, visited=(), states=(), **look):
        """(ball colour, its coverage, light around it), linear, over the whole canvas."""
        K = self.look(visited, states, **look); G = self._ground(); x0, y0, x1, y1 = G['box']; N, Z, land = G['N'], G['Z'], G['land']; u = self.unit; Rc = min(self.R, 900 * u)
        a = self._lamp(K); L = (a[0] * self.r + a[1] * self.u + a[2] * self.f).astype(np.float32)
        nx, ny = N @ self.r.astype(np.float32), N @ self.u.astype(np.float32); day = self._light(nx, ny, Z, K).astype(np.float32)
        low = (-.60 * self.r + .62 * self.u + .30 * self.f).astype(np.float32); nr = N - .28 * G['slope']; nr /= np.linalg.norm(nr, axis=-1, keepdims=True); hill = (nr - N) @ low
        tex = np.clip(G['tex'], -.6, .6)
        # water: one deep blue, a little paler along the shores
        w = Rc * .011; t = np.clip(ndi.gaussian_filter(land, w) * 1.15, 0, 1) * .55 + np.clip(ndi.gaussian_filter(land, w * 2.6), 0, 1) * .45
        img = lin(K['sea']) + (lin(K['shoal']) - lin(K['sea'])) * (t * K['shelf'])[..., None]
        # land not visited: one slate, soft hills
        m = np.clip(1 + K['ground'] * (1.5 * hill + .16 * tex), .62, 1.5)[..., None]; g = lin(K['land']) * m
        img = img * (1 - land[..., None]) + g * land[..., None]
        edge = smooth(.04, .34, Z)
        if K['coast']: img = img + (lin('#C6D2DC') - img) * (np.clip(self._lines('coast', 1.5 * self.px), 0, 1) * K['coast'] * edge)[..., None]
        if K['borders']: img = img + (lin('#C6D2DC') - img) * (self._lines('border', 1.3 * self.px) * K['borders'] * edge)[..., None]
        ink = np.zeros(land.shape, np.float32)
        if visited or states:
            C, A, EC, E = self._been(tuple(visited), tuple(states), 2.6 * self.px, .86); A = A * np.clip(land * 1.0 + (A > .98) * .0, 0, 1)
            sh = ndi.shift(ndi.gaussian_filter(A, 5.5 * self.px), (4.2 * self.px, 2.4 * self.px), order=1); img = img * (1 - K['under'] * np.clip(sh * 1.25, 0, 1) * (1 - A))[..., None]
            q = 1 + K['tint_relief'] * (1.55 * hill + .20 * tex); d = np.clip(1 - q, 0, .30)[..., None]; up = np.clip(q - 1, 0, .34)[..., None]
            c = C * (1 - d * np.array([.75, 1.25, 1.4], np.float32)); c = c + (1 - c) * up * .42
            img = img * (1 - A[..., None]) + c * A[..., None]; k = (E * .95 * edge)[..., None]; img = img * (1 - k) + EC * k; ink = np.maximum(A, E)
        dry = np.maximum(land, ink)
        day = day * (1 - ink) + (K['keep'] + (1 - K['keep']) * day) * ink; img = img * day[..., None]
        # the lamp's own soft reflection, and the bright edge of the air on the lit side only
        h = np.array(K['spot'], np.float64); h /= np.linalg.norm(h); nh = np.clip(N @ (h[0] * self.r + h[1] * self.u + h[2] * self.f).astype(np.float32), 0, 1)
        img = img + ((nh ** 9 * .75 + nh ** 34 * .45) * (K['shine'] * (1 - dry) + K['gleam'] * dry) * (1 - .72 * smooth(700, 2000, self.R / u)))[..., None] * lin('#8FC4FF')
        r = np.hypot(nx, ny); q2 = np.hypot(a[0], a[1]); side = (nx * a[0] + ny * a[1]) / np.maximum(r, 1e-4) / q2; on = smooth(-.05, .95, side)
        inn = (1 - np.clip(r, 0, 1)) * self.R; e = np.exp(-inn / (.0095 * Rc)) * .85 + np.exp(-inn / (.040 * Rc)) * .30
        img = img + (K['rim'] * e * on)[..., None] * (lin('#8CC6FF') - img * .75)
        far = 1 - smooth(-.55, .55, side); img = img * (1 - .30 * np.exp(-inn / (.10 * Rc)) * far * (1 - .6 * ink))[..., None]              # the far edge turns away
        if K['bounce']: img = img + (K['bounce'] * (np.exp(-inn / (.045 * Rc)) * .8 + np.exp(-inn / (.012 * Rc)) * .5) * far)[..., None] * (lin(K['bounce_col']) - img * .55)      # ... and catches the lit air behind it
        ball = np.zeros((self.h, self.w, 3), np.float32); cov = np.zeros((self.h, self.w), np.float32); ball[y0:y1, x0:x1] = np.clip(img, 0, 1); cov[y0:y1, x0:x1] = G['cov']
        yy, xx = np.mgrid[0:self.h, 0:self.w].astype(np.float32); X, Y = xx + .5 - self.cx, -(yy + .5 - self.cy); r = np.hypot(X, Y); out = np.clip(r - self.R, 0, None)
        side = (X * a[0] + Y * a[1]) / np.maximum(r, 1) / q2; on = smooth(-.10, .95, side)
        air = (np.exp(-out / (.0075 * Rc)) * K['halo'] * on)[..., None] * lin('#6FB4FF') + ((np.exp(-out / (.060 * Rc)) * .8 + np.exp(-out / (.20 * Rc)) * .35) * K['glow'] * (.10 + .90 * smooth(-.6, 1, side)))[..., None] * lin('#4C93F0')
        return ball, cov, air.astype(np.float32)

    def tiny(self, visited):
        """(x, y, colour) of every visited country too small to see at this distance, in canvas pixels."""
        out = []
        for i in visited:
            big = max((p[0] for p in _rings(i)), key=len); P = vec(big[:, 1], big[:, 0]); span = np.linalg.norm(P.max(0) - P.min(0)) * self.R
            whole = sum(np.linalg.norm(np.ptp(vec(p[0][:, 1], p[0][:, 0]), 0)) for p in _rings(i)) * self.R
            if span > 19 * self.unit or whole > 150 * self.unit: continue
            c = next((c for c in cities() if c['country'] == i), None); la, lo = (c['lat'], c['lon']) if c else (big[:, 1].mean(), big[:, 0].mean())
            x, y, v, z = self.project(la, lo)
            if v and z > .08: out.append((x, y, self.shade[i]))
        return out

    def _dots(self, rgb, visited, K):
        """The ringed dots, drawn into an H x W x 3 float picture (sRGB 0..255)."""
        D = self.tiny(visited)
        if not D: return rgb
        a = np.zeros((self.h, self.w, 4), np.uint8); f = skia.Surface.MakeRasterDirect(skia.ImageInfo.Make(self.w, self.h, skia.kRGBA_8888_ColorType, skia.kPremul_AlphaType), a, self.w * 4); c = f.getCanvas(); u = self.unit * 3
        for x, y, col in D:
            k = float(np.clip(self._light((x - self.cx) / self.R, -(y - self.cy) / self.R, np.sqrt(max(0, 1 - ((x - self.cx) ** 2 + (y - self.cy) ** 2) / self.R ** 2)), K), .45, 1)) ** (1 / 2.2); q = lambda v: skia.Color4f(*(float(b) * k for b in v), 1)
            hx = [int(col[j:j + 2], 16) / 255 for j in (1, 3, 5)]
            c.drawCircle(x + .5 * u, y + 1.0 * u, 4.7 * u, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(0, .02, .06, .45), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 1.4 * u)))
            c.drawCircle(x, y, 4.5 * u, skia.Paint(AntiAlias=True, Color4f=q((1, 1, 1)))); c.drawCircle(x, y, 3.15 * u, skia.Paint(AntiAlias=True, Color4f=q(hx)))
        f.flushAndSubmit(); del f; al = a[..., 3:].astype(np.float32) / 255; return rgb * (1 - al) + a[..., :3]

    def _rgba(self, visited, states, look):
        """(premultiplied sRGB float 0..255 of ball + air on black, ball coverage), at this canvas size; small balls are drawn twice as large and reduced."""
        K = dict(LOOK, **look); ss = 2 if self.R / self.unit < 800 and self.w < 3000 else 1
        g = self if ss == 1 else Globe(self.w * 2, self.h * 2, **{**self.args, 'cx': self.cx * 2, 'cy': self.cy * 2, 'radius': self.R * 2})
        ball, cov, air = g.layers(visited, states, **look)
        if ss == 2:
            half = lambda a: (a[::2, ::2] + a[1::2, ::2] + a[::2, 1::2] + a[1::2, 1::2]) / 4
            ball, cov, air = half(ball * cov[..., None]), half(cov), half(air); ball = ball / np.maximum(cov, 1e-4)[..., None]
        ball = _floor(srgb(ball) * 255)
        if K['dots'] and visited: ball = self._dots(ball, visited, K)
        return ball.astype(np.float32), cov, (srgb(air) * 255).astype(np.float32)

    def sky(self, K):
        """The lit air behind the ball, sRGB 0..255, to be screened over GROUND: a brighter breath close to the ball, a wide navy one that is gone at the
        screen's top and at the tab bar, a little stronger on the lamp's side."""
        yy, xx = np.mgrid[0:self.h, 0:self.w].astype(np.float32); u = self.unit; Rc = min(self.R, 900 * u); a = self._lamp(K); X, Y = xx + .5 - self.cx, -(yy + .5 - self.cy); r = np.hypot(X, Y)
        out = np.clip(r - self.R, 0, None); side = (X * a[0] + Y * a[1]) / np.maximum(r, 1) / np.hypot(a[0], a[1]); lean = .74 + .26 * smooth(-1, 1, side)
        near = np.exp(-out / (.15 * Rc)) * .16; wide_ = np.exp(-(out / (.98 * Rc)) ** 1.25) * .74
        y = yy / self.h * 874; edge = smooth(0, 180, y) * (1 - smooth(632, 800, y))
        n, f = (np.array(K[k], np.float32) for k in ('sky_near', 'sky_far')); return (K['sky'] * lean * edge)[..., None] * (near[..., None] * n + wide_[..., None] * f)

    def render(self, visited=(), states=(), pins=(), selected=None, seed=3, **look):
        """H x W x 3 uint8. Drawn so that the kit's space(s), called right after the blit, gives exactly the intended colours on GROUND."""
        ball, cov, air = self._rgba(tuple(visited), tuple(states), look); g0 = np.array([(GROUND >> k) & 255 for k in (16, 8, 0)], np.float32); cov = cov[..., None]; K = self.look(visited, states, **look)
        if K['sky'] > .004: air = 255 - (255 - air) * (1 - np.clip(self.sky(K), 0, 255) / 255)
        # on GROUND: light adds (screen), the ball covers
        full = (255 - (255 - g0) * (1 - air / 255)) * (1 - cov) + np.maximum(ball, g0) * cov
        out = 255 * (full - g0) / (255 - g0); rng = np.random.default_rng(seed); n = rng.random(out.shape[:2], np.float32) + rng.random(out.shape[:2], np.float32) - 1
        return np.clip(np.floor(out + .5 + n[..., None] * .9 * (out.max(-1, keepdims=True) > .4)), 0, 255).astype(np.uint8)


def _floor(a):
    """The darkest parts settle on the app's own ground, not on black, so the shaded side stays navy."""
    return a + np.array([11, 12, 14], np.float32) * np.exp(-a / 26)


# ---- pictures, kept on disk -----------------------------------------------------
def _picture(g, visited, states, **look):
    key = repr((VERSION, sorted((k, float(v)) for k, v in g.args.items()), g.w, g.h, sorted(visited), sorted(states), sorted(g.shade.items()), sorted(look.items()), sorted(LOOK.items()), sorted(NEAR.items()), ZOOM))
    f = CACHE + 'g_' + hashlib.sha1(key.encode()).hexdigest()[:16] + '.png'
    from PIL import Image
    if os.path.exists(f): return np.asarray(Image.open(f)).copy()
    a = g.render(visited, states, **look); q = f'{f}.{os.getpid()}.png'; Image.fromarray(a).save(q); os.replace(q, f); g._g = None; _B._free(); return a


def _clear(g, a, **look):
    """A whole ball that nearly fills the width: its halo has only a few points to the screen's edge. There it now ends by itself instead of being cut."""
    if g.look(**look)['sky'] > .3: return a                   # with the sky lit there is nothing to end: the air simply goes on
    gap = (min(g.cx, g.w - g.cx) - g.R) / g.w * 402
    if not 3 < gap < 40: return a
    xx = (np.arange(g.w, dtype=np.float32) + .5) / g.w * 402; k = smooth(0, min(11., gap), np.minimum(xx, 402 - xx))[None, :]
    n = int(np.ceil(min(11., gap) / 402 * g.w)) + 1; yy, x_ = np.mgrid[0:g.h, 0:g.w].astype(np.float32); out = np.clip(np.hypot(x_ + .5 - g.cx, yy + .5 - g.cy) - g.R, 0, 1)
    k = 1 - (1 - k) * out; a = a.copy(); q = np.r_[0:n, g.w - n:g.w]; a[:, q] = np.floor(a[:, q] * k[:, q, None] + .5).astype(np.uint8); return a


def picture(camera=None, visited=None, states=None, **look):
    cam = dict(camera or CAMERA); g = Globe(1206, 2622, **cam); g._cam = cam
    return g, _clear(g, _picture(g, VISITED if visited is None else tuple(visited), tuple(STATES) if states is None else tuple(states), **look), **look)


def ball(size=1200, visited=None, states=None, camera=None, pad=.10, **look):
    """RGBA uint8 (straight alpha): the lit ball, `size` px across, with room for its halo. visited=() is the empty ball."""
    c = dict(camera or CAMERA); w = int(size * (1 + 2 * pad)) // 2 * 2; g = Globe(w, w, cx=w / 2, cy=w / 2, radius=size / 2, lat0=c['lat0'], lon0=c['lon0'], roll_deg=c.get('roll_deg', 0))
    g.unit = size / 1140; g.px = g.unit * .71; b, cov, air = _big(g, VISITED if visited is None else tuple(visited), tuple(STATES) if states is None else tuple(states), look); _B._free()
    yy, xx = np.mgrid[0:w, 0:w]; r = np.hypot(xx + .5 - w / 2, yy + .5 - w / 2); air = air * (1 - smooth(size / 2 * (1 + pad * .8), size / 2 * (1 + pad * 2), r))[..., None]
    al = air.max(-1) / 255; A = cov + (1 - cov) * al; C = b * cov[..., None] + air * (1 - cov)[..., None]; C = C / np.maximum(A, 1e-4)[..., None]
    return np.dstack([np.clip(C + .5, 0, 255), np.clip(A * 255 + .5, 0, 255)]).astype(np.uint8)


def _big(g, v, st, look):
    G = Globe(g.w * 2, g.h * 2, cx=g.cx * 2, cy=g.cy * 2, radius=g.R * 2, **{k: g.args[k] for k in ('lat0', 'lon0', 'roll_deg')}); G.unit, G.px = g.unit * 2, g.px * 2
    b, c, a = G.layers(v, st, **look); half = lambda a: (a[::2, ::2] + a[1::2, ::2] + a[::2, 1::2] + a[1::2, 1::2]) / 4
    b, c, a = half(b * c[..., None]), half(c), half(a); b = _floor(srgb(b / np.maximum(c, 1e-4)[..., None]) * 255)
    if dict(LOOK, **look)['dots'] and v: b = g._dots(b, v, dict(LOOK, **look))
    return b.astype(np.float32), c, (srgb(a) * 255).astype(np.float32)


# ---- markers ---------------------------------------------------------------------
def _tear(x, y, r, stem=2.28, e=0.0):
    """A pointed teardrop as one smooth outline: head radius r, its centre stem * r above the tip."""
    hy = y - r * stem; R = r + e; a = np.radians(33); p = skia.Path()
    X, Y = R * np.cos(a), R * np.sin(a); p.arcTo(skia.Rect.MakeXYWH(x - R, hy - R, 2 * R, 2 * R), 180 - 33, 180 + 66, True)
    k = r * .62; p.quadTo(x + X - np.sin(a) * k, hy + Y + np.cos(a) * k, x + e * .3, y + e * 1.4); p.quadTo(x - X + np.sin(a) * k, hy + Y + np.cos(a) * k, x - X, hy + Y); p.close(); return p


def _stand(s, x, y, r, stem=2.28):
    """The marker's body: a shadow where its tip touches the ground, a softer one leaning away from the light, a fine dark edge, white."""
    c = s.c; c.save(); c.translate(x, y); c.rotate(24)
    c.drawOval(skia.Rect.MakeLTRB(-r * .35, -r * .20, r * 1.45, r * .24), paint(0xFF020812, .26, blur=r * .20)); c.restore()
    c.drawOval(skia.Rect.MakeLTRB(x - r * .30, y - r * .12, x + r * .42, y + r * .16), paint(0xFF020812, .60, blur=r * .09))
    c.drawPath(_tear(x, y, r, stem).makeOffset(r * .10, r * .16) if hasattr(skia.Path, 'makeOffset') else _tear(x + r * .10, y + r * .16, r, stem), paint(0xFF020812, .34, blur=r * .20))
    c.drawPath(_tear(x, y, r, stem, max(.5, r * .042)), paint(0xFF14161B, .92)); c.drawPath(_tear(x, y, r, stem), paint(WHITE)); s.changed()


def marker(s, x, y, h=18):
    """One place. Tip at x, y (points); h = its whole height."""
    r = h / 3.28; _stand(s, x, y, r); s.c.drawCircle(x, y - r * 2.28, r * .40, paint(0xFF14161B)); s.changed()


def head(n): return 10.5 if n < 10 else 12.5


def drop(s, x, y, n):
    """Several places in one marker, with their number."""
    r = head(n); _stand(s, x, y, r, 2.05); text(s, str(n), x, y - r * 2.05 + 5.3, size=15, width='normal', weight='bold', color=INK, align='center', tracking_em=-.01); s.changed()


ROOM = 1000                                                  # square points of its continent's colour that each marker needs: about twice what its head hides


def _aside(best, k, r, M, done, reach=30, air=1.6, zoom=1.):
    """A group's head must not lie on another continent (Morocco's on southern Spain). Where no visited city allows that, the tip moves to the nearest spot of its own coloured land that does.
    Specks (the Canaries beside Morocco) do not count as long as the head hides less of them than one sees. zoom: markers drawn that much larger."""
    other = np.max([m for m, _, c in M if c != k] or [np.zeros((2622, 1206), np.float32)], 0); own = np.max([m for m, _, c in M if c == k], 0)
    w = int((r + air) * 3); yy, xx = np.mgrid[-w:w + 1, -w:w + 1]; disc = np.hypot(xx, yy) <= (r + air) * 3; SEEN = 40      # px at 3x, under 5 square points: nothing one sees
    def hidden(a, b):
        X, Y = int(a * 3), int((b - r * 2.05) * 3)
        return 0 if not (w <= X < 1206 - w and w <= Y < 2622 - w) else float((other[Y - w:Y + w + 1, X - w:X + w + 1] * disc).sum())
    a, b = best[1:]
    if hidden(a, b) < SEEN: return best
    Q = []
    for dy in np.arange(-reach, reach + .1, 1.):
        for dx in np.arange(-reach, reach + .1, 1.):
            u, v = a + dx, b + dy; X, Y = int(u * 3), int(v * 3); d = np.hypot(dx, dy)
            if d > reach or not (9 < X < 1197 and 9 < Y < 2613) or own[Y - 5:Y + 6, X - 5:X + 6].min() < .9 or (h := hidden(u, v)) >= SEEN: continue
            if any(np.hypot(u - p, (v - r * 2.05) - (q - head(n) * zoom * 2.05)) < r + head(n) * zoom + 8 for p, q, n in done): continue
            Q.append((h > 0, d, u, v))
    return min(Q)[1:] if Q else best


def groups(g, spread=100, skip=None, box=(6, 396, 128, 786), zoom=1.):
    """[(x, y, n)] for a globe seen from afar: places of one continent that lie within about `spread` points become one marker, and so do the nearest
    ones where the continent shows too little colour for two (ROOM). Its tip stands on a real visited city, the one from which the head hides least of
    any country, least of all of another continent's, and stays clear of the other heads. See _aside() for the one exception.
    zoom: the caller draws the markers this much larger (large text), so they need that much more room."""
    P = {}
    for c in cities():
        x, y, v, z = g.project(c['lat'], c['lon']); x, y = x / 3, y / 3
        if c['country'] != skip and v and z > .10 and box[0] < x < box[1] and box[2] < y < box[3]: P.setdefault(CONT[c['country']], []).append((x, y))
    x0, y0, x1, y1 = g._ground()['box']; M, seen_ = [], {}; area = lambda r: 0. if (p := g._path(r)).isEmpty() else float(g._cover(p).sum()) / 9
    for i in VISITED:
        m = np.zeros((2622, 1206), np.float32); path = g._path(_rings(i))
        if path.isEmpty(): continue
        m[y0:y1, x0:x1] = g._cover(path); t = float(m.sum()); M.append((m, max(t, 400.), CONT[i])); seen_[CONT[i]] = seen_.get(CONT[i], 0) + (sum(area(_state_rings(k)) for k in STATES) if i == 'USA' else t / 9)
    for i in VISITED:
        for x, y, _ in g.tiny((i,)): m = np.zeros((2622, 1206), np.float32); m[max(0, int(y) - 16):int(y) + 16, max(0, int(x) - 16):int(x) + 16] = 1; M.append((m, 1024., CONT[i]))
    G = []
    for k in P:
        C = [[p] for p in P[k]]; most = max(1, int(seen_.get(k, 0) // ROOM))
        while len(C) > 1:                                     # farthest members decide, so a group never strings out
            A = [np.array(q) for q in C]; best = min((float(np.hypot(*(A[i][:, None] - A[j][None]).transpose(2, 0, 1)).max()), i, j) for i in range(len(C)) for j in range(i))
            if best[0] > spread and len(C) <= most: break
            C[best[2]] += C.pop(best[1])
        G += [(k, q) for q in C]
    done = []
    for k, q in sorted(G, key=lambda t: len(t[1])):
        r = head(len(q)) * zoom; mid = np.mean(q, 0); best = None
        for a, b in sorted(set(q)):
            hx, hy = a, b - r * 2.05; X0, X1, Y0, Y1 = [int(v * 3) for v in (hx - r, hx + r, hy - r, b)]
            cost = sum(float(m[max(0, Y0):Y1, max(0, X0):X1].sum()) / t * (1 if c == k else 3) for m, t, c in M) + np.hypot(a - mid[0], b - mid[1]) / 30
            for u, v, n in done:
                w = head(n) * zoom; d = min(np.hypot(hx - u, hy - (v - w * 2.05)) - r - w - 8, np.hypot(hx - u, hy - v) - r - 5, np.hypot(a - u, b - (v - w * 2.05)) - w - 5); cost += 5 * max(0, -d)
            if best is None or cost < best[0]: best = (cost, a, b)
        best = _aside(best, k, r, M, done, zoom=zoom)
        done.append((best[1], best[2], len(q)))
    g._g = None; return sorted(done, key=lambda t: t[1])


def _markers(s, how, skip=None):
    g = s.globe
    if how == 'auto': how = 'pins' if g.R >= SPLIT else 'groups'
    if how == 'groups':
        for x, y, n in groups(g, skip=skip): marker(s, x, y) if n == 1 else drop(s, x, y, n)
    else: _B._markers(s, 'pins', skip)                      # a flow may have put its own choice of names there (y_map_tab_common.seat)


def seen(px):
    """A render() picture as it looks on GROUND, float 0..255: what blit + space(s) puts on the screen."""
    g0 = np.array([11, 12, 14], np.float32); return g0 + np.asarray(px)[..., :3].astype(np.float32) * (255 - g0) / 255


# ---- stepping back ------------------------------------------------------------------
STEP = {'#FF6A5A': '#AC6560', '#FF9A3D': '#B37F58', '#FFC53D': '#AF975F', '#34D17F': '#3D7355', '#9B8CFF': '#60589B', '#FF7AB8': '#A0617C', '#1656A8': '#143767'}      # each colour a full step back: its own hue, about half its strength, darker but never so dark that a warm one turns brown
_M1 = np.array([[.4122214708, .5363325363, .0514459929], [.2119034982, .6806995451, .1073969566], [.0883024619, .2817188376, .6299787005]], np.float32)
_M2 = np.array([[.2104542553, .7936177850, -.0040720468], [1.9779984951, -2.4285922050, .4505937099], [.0259040371, .7827717662, -.8086757660]], np.float32)
def _lab(a): return np.cbrt(np.clip(lin_(np.asarray(a, np.float32) / 255), 0, None) @ _M1.T) @ _M2.T
def _rgb255(q): return srgb(np.clip((q @ np.linalg.inv(_M2).T.astype(np.float32)) ** 3 @ np.linalg.inv(_M1).T.astype(np.float32), 0, 1)) * 255
def lin_(x): return np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055) ** 2.4)
_hex = lambda c: np.array([int(c[j:j + 2], 16) for j in (1, 3, 5)], np.float32)


_G0 = float(_lab(np.float32([11, 12, 14]))[0])                 # how light the ground is: nothing sinks below it


@functools.lru_cache(1)
def _steps():
    """For each colour of STEP, by hue: how much of its lightness and colour stays, and how far its hue turns."""
    out = []
    for a, b in STEP.items():
        p, q = _lab(_hex(a)), _lab(_hex(b)); h, i = np.arctan2(p[2], p[1]), np.arctan2(q[2], q[1]); out.append((h, (q[0] - _G0) / (p[0] - _G0), np.hypot(q[1], q[2]) / np.hypot(p[1], p[2]), (i - h + np.pi) % (2 * np.pi) - np.pi))
    out.sort(); return np.array([(o[0] - 2 * np.pi, *o[1:]) for o in out] + out + [(o[0] + 2 * np.pi, *o[1:]) for o in out], np.float64)


def stepped(c, amount=1.):
    """A colour, or a whole picture, one step back into the evening: see STEPPING BACK at the top. Same kind in, same kind out (arrays come back as float32).
    On the way (amount below 1) colour calms first and darkness comes last: a yellow that is dark and still strong is mustard."""
    if isinstance(c, (int, np.integer)): v = stepped(np.float32([[[(c >> 16) & 255, (c >> 8) & 255, c & 255]]]), amount)[0, 0]; r, g, b = (int(q + .5) for q in v); return (int(c) & 0xFF000000) | r << 16 | g << 8 | b
    if isinstance(c, str): return '#%02X%02X%02X' % tuple(int(q + .5) for q in stepped(_hex(c)[None, None], amount)[0, 0])
    a = np.asarray(c)[..., :3].astype(np.float32); q = _lab(a); L, C, h = q[..., 0], np.hypot(q[..., 1], q[..., 2]), np.arctan2(q[..., 2], q[..., 1]); T_ = _steps(); t = np.clip(np.asarray(amount, np.float32), 0, 1)
    kl, kc, dh = (np.interp(h, T_[:, 0], T_[:, j]).astype(np.float32) for j in (1, 2, 3)); w = smooth(.03, .10, C)      # greys (slate, white borders, words) have no hue of their own: they darken and take a breath of navy
    kl, kc = .62 * (1 - w) + kl * w, .8 * (1 - w) + kc * w; up = smooth(_G0, .34, L)
    L = _G0 + np.maximum(L - _G0, 0) * (1 - (1 - kl) * t ** 1.25) + np.minimum(L - _G0, 0); e = t ** .62; a1, b1 = C * kc * np.cos(h + dh * w), C * kc * np.sin(h + dh * w) - .022 * (1 - w) * up
    p = _rgb255(np.stack([L, q[..., 1] + (a1 - q[..., 1]) * e, q[..., 2] + (b1 - q[..., 2]) * e], -1).astype(np.float32)).astype(np.float32); z = t[..., None] if t.ndim else t; return np.where(z > 0, p, a).astype(np.float32)


def step_back(s, amount=1., keep=None, stay=None):
    """Everything drawn on s so far steps back (amount may be an H x W picture too). keep: H x W, 0..1, where it stays lit. stay: a picture (0..255) to show there instead of the present one."""
    a = s.snapshot()[..., :3].astype(np.float32); d = stepped(a, amount)
    if keep is not None: d = d + ((a if stay is None else np.asarray(stay, np.float32)) - d) * np.asarray(keep, np.float32)[..., None]
    s.blit(np.clip(d + .5, 0, 255).astype(np.uint8), 0, 0); s.changed()


# ---- the wheel's own button ------------------------------------------------------------
def wheel_icon(s, cx, cy, cols=None, n=5, step=33, gap=1.3, R1=15.6, R0=7.4, up=2.2, corner=.8, scale=1.):
    """The year wheel itself, small: five wedges in the continents' colours, the one at the top taller, and the white pointer standing on it."""
    c = s.c; c.save(); c.translate(cx, cy); c.scale(scale, scale); oy = 12.0; cols = cols or [COL[k] for k in ('EU', 'AS', 'NA', 'SA', 'OC')]
    def soft(col): return skia.Paint(AntiAlias=True, Color=col, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=2 * corner, StrokeJoin=skia.Paint.kRound_Join)
    for i in range(-(n // 2), n // 2 + 1):
        r0, r1 = R0 + corner, R1 + (up if i == 0 else 0) - corner; k = lambda r: np.degrees((gap / 2 + corner) / r); m = i * step; h = step / 2; p = skia.Path()
        A = [(m - h + k(r1) + (step - 2 * k(r1)) * j / 16, r1) for j in range(17)] + [(m + h - k(r0) - (step - 2 * k(r0)) * j / 16, r0) for j in range(17)]
        p.addPoly([skia.Point(r * np.sin(np.radians(a)), oy - r * np.cos(np.radians(a))) for a, r in A], True); c.drawPath(p, soft(cols[i + n // 2]))
    y = oy - R1 - up - 1.3 - corner; w, h = 3.8 - corner, 4.3 - corner; t = skia.Path(); t.addPoly([skia.Point(-w, y - h), skia.Point(w, y - h), skia.Point(0, y)], True); c.drawPath(t, soft(WHITE)); c.restore(); s.changed()


def wheel_button(s): cx, cy = WHEEL; _K.glass(s, cx - 22, cy - 22, 44, 44); s.changed(); wheel_icon(s, cx, cy)


# ---- the screens -------------------------------------------------------------------
def globe_screen(camera=None, dim=0.0, counts=(19, 23, 164), highlight=None, *, markers='auto', colors=None, visited=None, states=None, **look):
    cam = dict(camera or CAMERA); s = Screen(); g, px = picture(cam, visited, states, **look); s.globe = g; s.blit(px, 0, 0); space(s)
    if markers and (visited is None or len(visited)): _markers(s, markers, highlight)
    if highlight: _B._lift(s, highlight, list(VISITED if visited is None else visited))
    if dim:                                                  # behind a sheet: first a step back, and only what is still too light after that goes darker
        s.changed(); a = stepped(s.snapshot(), min(1., dim / .38)); g0 = np.array([11, 12, 14], np.float32); s.blit((g0 + (a - g0) * min(1., (1 - dim) / .62) + .5).astype(np.uint8), 0, 0); s.changed()
    if counts: counts_row(s, counts, colors=colors)
    return s


def home(camera=None, **kw): s = globe_screen(camera, **kw); wheel_button(s); return s


def _picture_clear(g, *a): return _clear(g, _picture(g, *a))
def _render(g, isos): return _picture_clear(g if isinstance(g, Globe) else Globe(g.w, g.h, g.cx, g.cy, g.R, **{k: g._cam[k] for k in ('lat0', 'lon0')}, roll_deg=g._cam.get('roll_deg', 0)), tuple(isos), tuple(STATES))


# every module imported after this one, and b_common itself, now draws the new globe and the new marker
_B.Globe, _B._render, _B.marker, _B.CAMERA = Globe, _render, marker, CAMERA
_B.HEIGHT = 18; _B.wheel_button = _K.wheel_button = wheel_button


if __name__ == '__main__':
    from PIL import Image
    D = '/home/user/v2/out/v9/'
    Image.fromarray(ball()).save(D + 'ball_home.png'); print('ball_home.png'); Image.fromarray(ball(visited=(), states=())).save(D + 'ball_empty.png'); print('ball_empty.png')

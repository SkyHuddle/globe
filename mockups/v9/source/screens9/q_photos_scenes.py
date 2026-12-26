"""Twelve more stand-in pictures for the photo screens, each a scene of its own, so that no picture stands twice on one screen. They are NOT photographs: small path-traced
scenes built with the tracer of assets/photo_src (read only; its own library and scratch go to out/v9/photos/scenes). 420 x 420 px, made once and kept.
python3 q_photos_scenes.py [name ...]      only the names whose picture is missing; 'draft' first for a quick look"""
import sys, os; sys.path[:0] = ['/home/user/v2/assets/photo_src']
import numpy as np, math, core
DIR = '/home/user/v2/out/v9/photos/scenes/'; os.makedirs(DIR, exist_ok=True); core.WORK = DIR
from city import *
import photo2
from PIL import Image


def base(seed=1): s = Scene(); return s, np.random.default_rng(seed)
def go(s, cam, sun, env, suncol=(12, 10.2, 8), ev=.2, **k):
    dev = {q: k.pop(q) for q in ('sat', 'contrast', 'wb', 'bloom', 'vig') if q in k}; return dict(dict(sc=s, cam=cam, env=env, envprob=1, envstrength=1.0, sun=sun, suncol=suncol, sunsize=.5, depth=5, clamp=10), **k), dict(dict(ev=ev, sat=1.42, contrast=1.20, grain=.009), **dev)


def ridge(x, y, seed, sc):
    """Sharp mountains: ridged noise, 0..1."""
    a = 1 - np.abs(fbm(x / sc, y / sc, 6, seed)) * 1.9; b = .5 + .8 * fbm(x / sc / 2.3 + 9, y / sc / 2.3, 5, seed + 7); return np.clip(a, 0, 1) ** 1.6 * .8 + b * .28


def land(s, name, f, x0, x1, y0, y1, colour, n=420, tn=1024):
    """A height field with its own painted top-down texture: colour(x, y, z, steep) -> rgb linear."""
    x, y = np.meshgrid(np.linspace(x0, x1, n), np.linspace(y0, y1, n)); z = f(x, y); X, Y = np.meshgrid(np.linspace(x0, x1, tn), np.linspace(y0, y1, tn)); Z = f(X, Y); e = (x1 - x0) / tn; e2 = (y1 - y0) / tn
    st = np.hypot(np.gradient(Z, axis=1) / e, np.gradient(Z, axis=0) / e2); s.mat(name, (1, 1, 1), .9, .02, tex=np.clip(colour(X, Y, Z, st), 0, 1).astype(F), nbump=(.02, .2))
    U, V = np.meshgrid((np.arange(n)) / (n - 1), (np.arange(n)) / (n - 1)); s.add(surf(np.stack([x, y, z], -1), np.stack([U * .998 + .001, V * .998 + .001], -1)), name)


def firs(s, P, rn, dark='#1f3a26', name='fir'):
    """Pointed conifers: stacked ragged cones."""
    s.mat(name, dark, .8, .02, transl=.12); ms = []
    for x, y, z, H in P:
        k = 7; T = []
        for i in range(k): a = i / k; r = H * .20 * (1 - a) ** .85 * rn.uniform(.85, 1.15); h0 = z + H * (.10 + .84 * a); T.append(lathe([(r, h0 - H * .05), (r * .35, h0 + H * .07), (0, h0 + H * .20)], 11, lambda th, t, rr, zz: (rr * (1 + .30 * np.sin(th * 5 + i * 2.1)), zz)))
        m = join(T).move(x, y, 0); ms.append(m.tint(np.array([1, 1, 1]) * rn.uniform(.7, 1.35)))
    s.add(join(ms), name)


def water(s, col='#1f7f8c', y0=-400, y1=9000, w=6000, z=0, rough=.09, bump=.30, sc=.25, name='water'): s.mat(name, col, rough, .03, nbump=(sc, bump)); s.add(quads([[(-w, y0, z), (w, y0, z), (w, y1, z), (-w, y1, z)]]), name)


def andes():
    """A white peak over a turquoise laguna, brown grass in front."""
    s, rn = base(3)
    f = lambda x, y: -14 + 26 * ss(0, 1, np.abs(x + 20 + 40 * fbm(y / 200, x * 0, 3, 5)) / 260) + 560 * ss(420, 1500, y) * np.clip(ridge(x + 300, y, 11, 1250), 0, 1.2) * np.exp(-((x - 120) / 900) ** 2) + 460 * np.exp(-(((x - 60) / 330) ** 2 + ((y - 1350) / 420) ** 2)) + 6 * fbm(x / 40, y / 40, 4, 2)
    def col(x, y, z, st):
        n = fbm(x / 60, y / 60, 5, 4); r = ramp(.5 + .5 * n, [(0, '#4a4038'), (.5, '#7d6c5c'), (1, '#a8957e')]); g = ramp(.5 + .6 * n, [(0, '#6d5c2c'), (.5, '#a08a42'), (1, '#c9b264')]); sn = (ss(250, 330, z + 90 * n) * ss(2.6, .9, st))[..., None]; k = ss(60, 170, z + 60 * n)[..., None]; q = g * (1 - k) + r * k; return q * (1 - sn) + hexc('#f6f9fd') * sn
    land(s, 'hill', f, -1500, 1500, 20, 2100, col, 460); water(s, '#0a9aa0', 0, 700, 900, bump=.10, rough=.16)
    sun = azel(-112, 34); env = sky_day(sun=sun, seed=9, zen='#1c56ae', hor='#bcd8ee', cloud=.7, cth=(.08, .5), cscale=.5); return go(s, camera((30, -30, 24), (45, 1000, 262), 47), sun, env, ev=.15, fog=.00010, fogcol=(.62, .76, .92))


def reeds():
    """Titicaca: a reed boat with a curled bow on deep blue water, a reed island and far brown hills."""
    s, rn = base(5); water(s, '#0c4f8f', -60, 9000, 5000, bump=.45, sc=.9, rough=.12); s.mat('reed', '#dfae4c', .85, .02, grunge=(2.2, .5), gst=(1, 6, 1)); s.mat('bind', '#7a5428', .9); s.mat('red', '#c8412f', .8); s.mat('blue', '#2866b0', .8)
    t = np.linspace(-1, 1, 60)
    for dy in (-.75, .75): s.add(tube(np.stack([t * 6.2, dy * (1 - .75 * t ** 2) + 0 * t, .15 + 2.9 * np.abs(t) ** 4.2], 1), .78 * (1 - .72 * np.abs(t) ** 2.2), 20), 'reed')
    for u in np.linspace(-.72, .72, 9): a = np.linspace(0, 2 * np.pi, 24); s.add(tube(np.stack([0 * a + u * 6.2, 1.45 * np.cos(a) * (1 - .5 * u * u), .2 + 2.9 * abs(u) ** 4.2 + .82 * np.sin(a)], 1), .06, 6), 'bind')
    ring = np.linspace(0, 2 * np.pi, 20)
    s.add(lathe(smooth_poly([(1.5, .8), (1.55, 2.0), (1.0, 2.8), (0, 3.5)], 5), 24).scale(1, .8, 1), 'reed'); s.add(cbox(0, -1.22, 1.55, .85, .2, 1.4), 'bind')
    s.add(tube([(2.9, 0, .8), (2.9, 0, 5.2)], .07, 8), 'bind'); s.add(quads([[(2.9, 0, 3.9), (4.6, .3, 4.0), (4.6, .35, 5.0), (2.9, 0, 5.1)]]), 'red'); s.add(quads([[(4.6, .35, 5.0), (4.6, .3, 4.0), (2.9, 0, 3.9), (2.9, 0, 5.1)]]), 'red')
    s.add(heightmesh(lambda x, y: -.3 + 1.0 * ss(1, .72, np.hypot((x + 14) / 20, (y - 34) / 9)) + .12 * fbm(x, y, 3, 2), -36, 8, 22, 46, 90, 60), 'reed')
    for x, y, k in ((-20, 34, 1.5), (-13, 36, 1.8), (-7, 33, 1.3)): s.add(lathe(smooth_poly([(1.9, 0), (1.9, 1.5), (1.2, 2.6), (0, 3.6)], 5), 20).scale(k).move(x, y, .4), 'reed'); s.add(cbox(x, y - 1.85 * k, 1.5, 1.1, .3, 2), 'bind')
    s.mat('far', '#8b7355', .95, .02, grunge=(.004, .5)); s.add(heightmesh(lambda x, y: -20 + 190 * np.clip(.35 + .9 * fbm(x / 800, y / 900, 5, 6), 0, 2) * ss(0, 700, y - 1700), -2600, 2600, 1650, 3400, 200, 60), 'far')
    sun = azel(-140, 40); env = sky_day(sun=sun, seed=12, zen='#1b5cb8', hor='#c4def0', cloud=.85, cth=(.0, .45), cscale=.55); return go(s, camera((3.2, -21, 5.2), (.3, 4, 2.6), 36), sun, env, ev=.12, fog=.00016, fogcol=(.60, .74, .9))


def minaret():
    """A red-earth tower over pink walls with palms, late light."""
    s, rn = base(8); s.mat('earth', '#c06a45', .92, .02, grunge=(.35, .35), nbump=(3, .06)); s.mat('earth2', '#d58a62', .92, .02, grunge=(.35, .3)); s.mat('green', '#1f7f72', .4, .05); s.mat('dk', '#3a1d14', .95); s.mat('gold', '#e6b04a', .25, .5, metal=1); s.mat('palm', '#4c6a2a', .6, transl=.3); s.mat('trunk', '#7a5a3c', .95, grunge=(3, .5)); s.mat('sand', '#c9956a', .95, grunge=(.3, .3))
    s.add(quads([[(-200, -30, 0), (200, -30, 0), (200, 300, 0), (-200, 300, 0)]]), 'sand'); X, Y, w, H = 3.5, 62, 6.4, 46; s.add(box(X - w, Y - w, 0, X + w, Y + w, H), 'earth')
    for z in (12, 23): s.add(cbox(X, Y - w, z, 3.4, .5, 6), 'dk')
    for x in (-3.2, 0, 3.2):
        s.add(cbox(X + x, Y - w - .05, 35, 1.9, .4, 5), 'dk'); a = np.linspace(0, np.pi, 15); s.add(surf(np.stack([np.stack([X + x + k * np.cos(a), 0 * a + Y - w - .32, 37.5 + k * np.sin(a)], -1) for k in (.02, 1.0)]), flat=True), 'dk'); s.add(surf(np.stack([np.stack([X + x + k * np.cos(a), 0 * a + Y - w - .30, 37.5 + k * np.sin(a)], -1) for k in (1.0, 1.45)]), flat=True), 'earth2')
    s.add(box(X - w - .25, Y - w - .25, 41.2, X + w + .25, Y + w, 43.6), 'green')
    for x in np.linspace(-w + .7, w - .7, 7): s.add(cbox(X + x, Y - w + .5, H + .8, 1.05, 1.1, 1.8), 'earth'); s.add(cbox(X - w + .5, Y + x, H + .8, 1.1, 1.05, 1.8), 'earth')
    s.add(cbox(X, Y, H + 4.5, 6, 6, 10), 'earth'); s.add(cbox(X, Y - 3.05, H + 5.5, 1.8, .2, 4.4), 'dk'); s.add(sphere(2.7, 24, 16).move(X, Y, H + 10.2), 'earth2')
    for z, r in ((14.0, .85), (15.7, .65), (17.0, .45)): s.add(sphere(r, 16, 12).move(X, Y, H + z), 'gold')
    s.add(box(-90, 40, 0, 90, 43, 10.5), 'earth2'); 
    for x in np.arange(-60, 60, 2.6): s.add(cbox(x, 40.6, 11.2, 1.4, 1.2, 1.7), 'earth2')
    a = np.linspace(0, np.pi, 21); s.add(cbox(-13, 39.9, 3, 5, .4, 6), 'dk'); s.add(surf(np.stack([np.stack([-13 + k * np.cos(a), 0 * a + 39.68, 6 + k * np.sin(a)], -1) for k in (.02, 2.5)]), flat=True), 'dk'); s.add(surf(np.stack([np.stack([-13 + k * np.cos(a), 0 * a + 39.6, 6 + k * np.sin(a)], -1) for k in (2.5, 3.3)]), flat=True), 'green')
    for px, py, ph in ((-17, 33, 21), (-23, 36, 17), (19, 31, 15), (24, 36, 20)):
        s.add(tube([(px, py, 0), (px + .5, py, ph * .5), (px + .2, py, ph)], [.55, .42, .36], 10), 'trunk'); L = []
        for i in range(26):
            b = rn.random() * 6.283; up = rn.uniform(-.1, 1.0); u = np.linspace(0, 1, 9); R = rn.uniform(5, 6.6); r = R * u; c = np.stack([px + .2 + r * np.cos(b), py + r * np.sin(b), ph + R * (up * u - (.55 + .5 * up) * u ** 2)], 1); sd = np.array([-np.sin(b), np.cos(b), 0]); wd = (.95 * np.sin(np.pi * np.clip(u * .92 + .06, 0, 1)))[:, None]
            for q in (-1, 1): L.append(surf(np.stack([c, c + q * sd * wd - [0, 0, .5] * wd], 0)))
        s.add(join(L), 'palm')
    sun = azel(-128, 24); env = sky_day(sun=sun, seed=4, zen='#2a74c4', hor='#f1dcc0', cloud=.25, cth=(.1, .6)); return go(s, camera((-3, -22, 3), (0, 60, 28.5), 43), sun, env, suncol=(15, 9.8, 5.6), ev=.05, sat=1.3)


def lake():
    """Rocky mountains, dark firs and a lake as green as glass."""
    s, rn = base(4); f = lambda x, y: -10 + 640 * ss(300, 1250, y) * np.clip(ridge(x - 100, y, 23, 1050), 0, 1.25) * (.45 + .75 * ss(60, 700, np.abs(x + 40))) + 70 * ss(110, 330, np.abs(x + 10)) + 5 * fbm(x / 30, y / 30, 4, 3)
    def col(x, y, z, st):
        n = fbm(x / 70, y / 26 + z / 40, 5, 8); r = ramp(.5 + .55 * n, [(0, '#474b52'), (.5, '#7f8389'), (1, '#b7b6b2')]); g = ramp(.5 + .5 * n, [(0, '#152a1c'), (1, '#2f4d2d')]); sn = (ss(300, 380, z + 120 * n) * ss(2.2, .8, st))[..., None]; k = ss(120, 230, z + 90 * n)[..., None]; q = g * (1 - k) + r * k; return q * (1 - sn) + hexc('#f4f8fc') * sn
    land(s, 'hill', f, -1300, 1300, 60, 1900, col, 460); water(s, '#12a79b', 0, 640, 700, bump=.10)
    P = []
    for _ in range(420):
        x, y = rn.uniform(-330, 330), rn.uniform(150, 620); z = float(f(np.array([x]), np.array([y]))[0])
        if z > 1.5: P.append((x, y, z - 1, rn.uniform(16, 30)))
    for x, y, H in ((-34, 46, 30), (-27, 40, 23), (-41, 52, 36), (36, 50, 33), (43, 45, 26), (30, 56, 22)): P.append((x, y, -2, H))
    firs(s, P, rn); sun = azel(-120, 38); env = sky_day(sun=sun, seed=15, zen='#1d5fb6', hor='#c6dff0', cloud=.8, cth=(.05, .48), cscale=.5); return go(s, camera((0, -30, 17), (0, 900, 215), 42), sun, env, ev=.25, fog=.00012, fogcol=(.62, .76, .92))


def harbour():
    """Glass towers on the water, a white-sailed roof, mountains behind: a city by the sea in the morning."""
    s, rn = base(6); water(s, '#1d5f86', -40, 1500, 3000, bump=.30, sc=.35, rough=.10)
    n = 512; yy, xx = np.mgrid[0:n, 0:n] / n; gl = np.minimum(np.abs((xx * 8) % 1 - .5), np.abs((yy * 20) % 1 - .5)); j = rn.random((20, 8)).astype(F)[(yy * 20).astype(int) % 20, (xx * 8).astype(int) % 8]
    tx = ramp(.25 + .6 * j, [(0, '#123a5a'), (.5, '#2a6d95'), (1, '#6fb1cb')]); fr = ((np.abs((yy * 20) % 1 - .5) > .40) | (np.abs((xx * 8) % 1 - .5) > .44))[..., None]; s.mat('glass', (1, 1, 1), .16, .09, tex=np.where(fr, hexc('#eef2f2'), tx).astype(F)); s.mat('white', '#f4f6f6', .5, .04); s.mat('green', '#2f5130', .9, grunge=(.08, .6)); s.mat('quay', '#c9c2b4', .9)
    s.add(box(-420, 300, -2, 420, 900, 3), 'quay')
    for x, y, w, h in ((-150, 360, 15, 92), (-118, 372, 13, 118), (-88, 352, 16, 78), (-55, 380, 14, 138), (-24, 356, 15, 104), (6, 372, 14, 160), (38, 356, 16, 88), (66, 378, 13, 126), (98, 356, 16, 72), (128, 372, 15, 112), (160, 360, 16, 66), (-182, 372, 15, 70), (-215, 360, 18, 48), (195, 372, 16, 90), (232, 365, 17, 58)):
        m = box(x - w, y - w, 3, x + w, y + w, h); m.UV = m.UV / np.array([64, 128], F); s.add(m, 'glass', np.array([1, 1, 1]) * rn.uniform(.8, 1.1)); s.add(cbox(x, y, h + 3, w * 1.1, w, 7), 'white')
    for i in range(6): x = -78 + i * 15; s.add(Mesh([[(x - 7.5, 292, 5), (x + 7.5, 292, 5), (x + 1, 306, 27)], [(x + 7.5, 292, 5), (x + 7.5, 322, 5), (x + 1, 306, 27)], [(x - 7.5, 322, 5), (x - 7.5, 292, 5), (x + 1, 306, 27)]]), 'white')
    s.add(box(-92, 288, 0, 14, 326, 6), 'white'); P = [(rn.uniform(20, 330), rn.uniform(292, 312), 2, rn.uniform(12, 20)) for _ in range(70)] + [(rn.uniform(-330, -100), rn.uniform(292, 312), 2, rn.uniform(12, 20)) for _ in range(60)]; firs(s, P, rn, '#2f5a34')
    f = lambda x, y: -20 + 980 * ss(1900, 3600, y) * np.clip(ridge(x, y, 31, 1900), .1, 1.2)
    def col(x, y, z, st): n = fbm(x / 140, y / 140, 5, 8)[..., None]; k = ss(430, 640, z + 120 * n[..., 0])[..., None]; return hexc('#33566a') * (1 + .4 * n) * (1 - k) + hexc('#eef4fa') * k
    land(s, 'mount', f, -3600, 3600, 1800, 5200, col, 320); 
    for x, y, k in ((-34, 120, 1.0), (52, 170, 1.0)): s.add(Mesh([[(x, y, 2), (x + 9 * k, y, 3), (x, y, 24 * k)], [(x, y, 2), (x, y, 21 * k), (x - 6 * k, y, 3)]]), 'white'); s.add(sphere(1, 16, 10).scale(8 * k, 2, 1.6).move(x + 1, y, 1), 'white')
    sun = azel(-138, 36); env = sky_day(sun=sun, seed=22, zen='#2767bc', hor='#cfe3ef', cloud=.6, cth=(.05, .5)); return go(s, camera((-8, -20, 20), (-8, 340, 66), 41), sun, env, ev=.2, fog=.00013, fogcol=(.62, .76, .9))


def lighthouse():
    """A white lighthouse with a red lantern on a rock, blue sea, a few pines."""
    s, rn = base(9); water(s, '#16608c', -60, 9000, 5000, bump=.6, sc=.6, rough=.12); s.mat('w', '#f6f3ea', .7, .03, grunge=(.8, .12)); s.mat('r', '#cf2f27', .4, .05); s.mat('dk', '#20262c', .3, .08); s.mat('rock', '#7a746a', .95, .02, grunge=(.5, .6), nbump=(.7, .5)); s.mat('lit', (1, 1, 1), .4, emit=(3, 2.4, 1.3), flags=4)
    s.add(heightmesh(lambda x, y: -2 + 7.5 * ss(1, .45, np.hypot((x - 2) / 23, (y - 32) / 15)) + 1.9 * fbm(x / 4, y / 4, 5, 3), -30, 34, 12, 54, 170, 130), 'rock')
    s.add(lathe([(3.3, 4), (2.9, 9), (2.35, 18), (2.2, 21)], 40).move(-2, 32, 0), 'w'); s.add(lathe([(2.2, 21), (3.2, 21.6), (3.2, 22.1), (2, 22.1)], 40).move(-2, 32, 0), 'r'); s.add(lathe([(1.6, 22), (1.6, 24.8)], 24).move(-2, 32, 0), 'dk'); s.add(sphere(.95, 16, 12).move(-2, 30.9, 23.4), 'lit'); s.add(lathe(smooth_poly([(2.1, 24.7), (1.9, 25.4), (.8, 26.6), (.2, 27), (0, 27.8)], 4), 30).move(-2, 32, 0), 'r')
    a = np.linspace(0, 2 * np.pi, 33); s.add(tube(np.stack([-2 + 3.1 * np.cos(a), 32 + 3.1 * np.sin(a), 0 * a + 23.2], 1), .07, 6), 'dk')
    for z in (9.5, 15): s.add(cbox(-1.2, 29.25, z, .9, .7, 1.7), 'dk')
    s.add(box(1.5, 28, 4, 12.5, 37, 9.4), 'w'); s.add(quads([[(1, 27.4, 9.2), (13, 27.4, 9.2), (13, 32.5, 13.2), (1, 32.5, 13.2)], [(13, 37.6, 9.2), (1, 37.6, 9.2), (1, 32.5, 13.2), (13, 32.5, 13.2)]]), 'r'); s.add(quads([[(12.5, 28, 9.3), (12.5, 37, 9.3), (12.5, 32.5, 13), (12.5, 32.5, 13)]]), 'w')
    for x in (4.2, 9.6): s.add(cbox(x, 27.95, 7.2, 1.3, .2, 1.7), 'dk')
    firs(s, [(16.5, 35, 3, 13), (19, 37, 2.2, 10), (14.6, 41, 4, 15), (-13, 38, 2.2, 9)], rn, '#25472c'); s.mat('far', '#4d6a7c', .95); s.add(heightmesh(lambda x, y: -30 + 260 * np.clip(.4 + .8 * fbm(x / 900, y / 900, 5, 16), 0, 2) * ss(0, 900, y - 2600), -3500, 3500, 2500, 4600, 200, 50), 'far')
    sun = azel(-130, 33); env = sky_day(sun=sun, seed=27, zen='#2a70c6', hor='#cde3ef', cloud=.75, cth=(.02, .46), cscale=.6); return go(s, camera((3, -19, 6), (2.5, 32, 14.0), 33), sun, env, ev=.12, fog=.00012, fogcol=(.62, .76, .9))


def wing():
    """Out of an aeroplane window: the wing with a coloured tip over a floor of cloud."""
    s, rn = base(7); s.mat('wing', '#d7dce2', .32, .10, grunge=(.12, .10)); s.mat('tip', '#ff5a3c', .35, .06); s.mat('dk', '#8f969e', .5); s.mat('cloud', '#ffffff', .98, .0, transl=.2)
    s.add(quads([[(-1.6, 3.5, 0), (4.6, 3.5, 0), (15.2, 27, 1.25), (13.0, 27, 1.3)]]), 'wing'); s.add(quads([[(3.9, 3.5, .01), (4.6, 3.5, .012), (15.2, 27, 1.262), (14.85, 27, 1.263)]]), 'dk'); s.add(quads([[(13.0, 27, 1.3), (15.2, 27, 1.25), (17.0, 29.2, 4.3), (16.0, 29.2, 4.4)], [(16.0, 29.2, 4.4), (17.0, 29.2, 4.3), (15.2, 27, 1.25), (13.0, 27, 1.3)]]), 'tip')
    for a, b in ((.30, .012), (.62, .012)): s.add(quads([[(-1.6 + 14.6 * a, 3.5 + 23.5 * a, 1.3 * a + b), (4.6 + 10.6 * a, 3.5 + 23.5 * a, 1.25 * a + b), (4.6 + 10.6 * a, 3.62 + 23.5 * a, 1.25 * a + b), (-1.6 + 14.6 * a, 3.62 + 23.5 * a, 1.3 * a + b)]]), 'dk')
    s.add(heightmesh(lambda x, y: -520 + 330 * (1 - np.abs(fbm(x / 1300, y / 1300, 5, 5)) * 1.7) ** 2 + 120 * fbm(x / 420, y / 420, 5, 9), -9000, 14000, 60, 26000, 640, 640), 'cloud'); s.add(quads([[(-9e5, 9000, -330), (9e5, 9000, -330), (9e5, 2.4e6, -330), (-9e5, 2.4e6, -330)]]), 'cloud')
    sun = azel(-70, 32); env = sky_day(sun=sun, seed=2, zen='#0b4aa8', hor='#9cc7ea', cloud=0, warm=.1); return go(s, camera((-2.2, 0, 3.6), (7.6, 27, 2.6), 46), sun, env, ev=.05, fog=.00006, fogcol=(.72, .84, .95), sat=1.4)


def jet():
    """A tall water jet on a lake, a white steamer, mountains with snow."""
    s, rn = base(10); water(s, '#1a6ea0', -40, 1600, 2600, bump=.35, sc=.4, rough=.10); s.mat('mist', '#ffffff', .95, 0, transl=.55); s.mat('w', '#f7f7f4', .6, .04); s.mat('r', '#d8362a', .5); s.mat('dk', '#2a3440', .4); s.mat('quay', '#cfc8ba', .9); n = 26000
    t = rn.random(n) ** .8; w = .8 + 7.5 * t ** 1.5; x = 46 + 26 * t ** 2.6 + rn.normal(0, 1, n) * w * .55; z = 1 + 118 * (t - .02) - 4 * rn.random(n) * t; y = 330 + rn.normal(0, 1, n) * w * .5; u = rn.random(9000); x = np.r_[x, 74 + 26 * u ** .8 + rn.normal(0, 5, 9000) * (.6 + u)]; z = np.r_[z, 112 - 104 * u ** 1.35 + rn.normal(0, 3, 9000)]; y = np.r_[y, 330 + rn.normal(0, 4, 9000)]
    c = np.stack([x, y, np.maximum(z, .4)], 1); d1, d2 = rn.normal(0, .62, (len(c), 3)), rn.normal(0, .62, (len(c), 3)); s.add(Mesh(np.stack([c - d1, c + d1, c + d2], 1)), 'mist'); s.add(tube([(46, 330, 0), (47, 330, 60), (52, 330, 96)], [.9, 1.3, 2.2], 10), 'mist')
    s.add(rbox(58, 9, 5, 2).move(-10, 210, 2.4), 'w'); s.add(rbox(38, 7.5, 4, 1).move(-8, 210, 6.6), 'w'); s.add(cbox(-8, 206.1, 7, 34, .3, 1.5), 'dk'); s.add(rbox(20, 6, 3.4, 1).move(-6, 210, 10.2), 'w'); s.add(tube([(-6, 210, 11), (-7.5, 210, 19)], 1.7, 14), 'r'); s.add(cbox(-10, 205.3, 1.3, 55, .3, .9), 'r')
    o = new_out(); city_mats(s, lit=0)
    for x in np.arange(-330, 330, 15): house(o, x + rn.uniform(-2, 2), 640, 2, 13, 12, rn.uniform(14, 24), 0, rn, 0, hexc(WALLS[rn.integers(len(WALLS))]), 'hip', False, 4)
    flush(s, o); s.add(box(-500, 612, -2, 500, 900, 2.4), 'quay'); P = [(rn.uniform(-330, 330), 618, 2, rn.uniform(8, 14)) for _ in range(60)]; firs(s, P, rn, '#3f6a35')
    f = lambda x, y: -20 + 1500 * ss(2200, 6400, y) * np.clip(ridge(x + 500, y, 47, 1900) - .12, .04, 1.1)
    def col(x, y, z, st): n = fbm(x / 160, y / 160, 5, 8)[..., None]; k = ss(560, 820, z + 190 * n[..., 0])[..., None]; return hexc('#31566f') * (1 + .4 * n) * (1 - k) + hexc('#f2f6fb') * k
    land(s, 'mount', f, -4600, 4600, 2000, 8000, col, 420)
    sun = azel(-125, 38); env = sky_day(sun=sun, seed=31, zen='#1f62bb', hor='#c9e0ef', cloud=.45, cth=(.12, .55)); return go(s, camera((26, -20, 13), (42, 330, 60), 27), sun, env, ev=.1, fog=.00003, fogcol=(.6, .75, .9))


def beach():
    """Straight down on a beach: sand, two parasols, a towel, a wave coming in."""
    s, rn = base(12); n = 1400; yy, xx = np.mgrid[0:n, 0:n] / n; X = xx * 30 - 15; Y = 15 - yy * 30; e = X * .22 + 1.6 * np.sin(Y / 4.2) + 1.3 * fbm(Y / 5, X / 9, 4, 4) + Y * .55 + 1.5      # > 0: sea
    sand = hexc('#ecd2a0') * (1 + .16 * fbm(X * 1.3, Y * 1.3, 5, 3) + .07 * fbm(X * 9, Y * 9, 3, 6))[..., None]; wet = hexc('#c49c68'); k = ss(-1.6, -.2, e)[..., None]; g = sand * (1 - k) + wet * k; deep = ramp(e / 13, [(0, '#8fe0d0'), (.25, '#3fc6c0'), (.6, '#1597b0'), (1, '#0d6f9c')]); m = ss(-.25, .1, e)[..., None]; g = g * (1 - m) + deep * (1 + .16 * fbm(X * 1.6, Y * 2.6, 5, 8))[..., None] * m
    for a, w, q in ((.15, .42, 1.), (2.6, .30, .85), (6.4, .22, .6)): f = np.exp(-((e - a + .5 * fbm(X * .9, Y * .9, 4, 20 + int(a * 3))) / w) ** 2) * q * ss(-.55, .25, fbm(X * 3.4, Y * 3.4, 4, 13) + .35); g = g * (1 - f[..., None]) + np.array([.95, .97, .97]) * f[..., None]
    s.mat('ground', (1, 1, 1), .8, .03, tex=np.clip(g, 0, 1).astype(F)); s.add(quads([[(-15, -15, 0), (15, -15, 0), (15, 15, 0), (-15, 15, 0)]], [[[0, 1], [1, 1], [1, 0], [0, 0]]]), 'ground'); s.mat('cl', (1, 1, 1), .8, .02)
    for x, y, r, c0 in ((-4.0, -5.2, 2.5, '#ff4f3f'), (3.4, -8.2, 2.3, '#ffc53d')):
        for i in range(10): a = np.linspace(i, i + 1, 7) * 2 * np.pi / 10; R = np.array([0, .4, .8, 1.])[:, None] * r; Z = np.array([1.75, 1.66, 1.38, 1.15])[:, None] + 0 * a; s.add(surf(np.stack([x + R * np.cos(a), y + R * np.sin(a), Z], -1)), 'cl', c0 if i % 2 else '#fbf7ee')
        s.add(sphere(.12, 10, 8).move(x, y, 1.8), 'cl')
    for x, y, a, c0, c1 in ((-.6, -6.4, .35, '#2f7fd0', '#f5f3ea'), (7.2, -8.0, -.2, '#ff7ab8', '#f7f2e6')):
        for i in range(7): s.add(cbox(0, -1.5 + i * .5, .07, 1.7, .5, .08).rz(a).move(x, y, 0), 'cl', (c0, c1)[i % 2])
    sun = azel(-60, 44); env = sky_day(sun=sun, seed=3, cloud=.2); c = camera((0, -1.5, 26), (0, -1.499, 0), 42); return go(s, c, sun, env, ev=-.05, sat=1.3)


def door():
    """A wall of blue tiles beside an old wooden door (assets/photo_src/scene_tiles.py, a scene of version 1 that no screen showed yet)."""
    import scene_tiles; r, d = scene_tiles.build({}); r = dict(r); r.pop('spp', None); r['cam'] = camera((10, -170, 66), (20, 0, 69), 40, .2, 172); return r, {k: v for k, v in d.items() if k in ('ev', 'sat', 'contrast', 'bloom', 'wb')}


def boats():
    """Blue wooden boats in a small port, sand-coloured walls with a round-topped gate tower behind them, white houses, gulls."""
    s, rn = base(14); water(s, '#1b5f7e', -40, 60, 3000, bump=.32, sc=.8, rough=.12); s.mat('blue', '#1f6fc4', .55, .04, grunge=(1.2, .25)); s.mat('blue2', '#2f8fe0', .55, .04, grunge=(1.2, .2)); s.mat('in', '#c9d7dc', .8); s.mat('wood', '#8a5a34', .85, grunge=(2, .4)); s.mat('red', '#d8452f', .7); s.mat('yel', '#f1b93a', .7)
    s.mat('stone', '#cfa873', .93, .02, grunge=(.35, .4), nbump=(2, .10)); s.mat('white', '#f6f2e8', .85, grunge=(.3, .1)); s.mat('sh', '#2b74bd', .6); s.mat('dk', '#3b2a20', .95); s.mat('quay', '#b99c72', .95, grunge=(.4, .4), nbump=(1.5, .1)); s.mat('gull', '#fbfbfa', .8)
    def boat(x, y, a, k, m, mast=True):
        u = np.linspace(-1, 1, 41); v = np.linspace(-1, 1, 17); U, V_ = np.meshgrid(u, v, indexing='ij'); w = 1.25 * np.clip(1 - np.abs(U) ** 2.6, 0, 1) ** .62; h = 1.15 + .85 * np.abs(U) ** 2.4 + .25 * np.clip(U, 0, 1) ** 3
        P = np.stack([U * 4.1 + .35 * np.sign(U) * np.abs(U) ** 6 * (1 - V_ ** 2) * 0, V_ * w, h * (np.abs(V_) ** 2.6) - .35], -1); B = surf(P); I = surf(np.stack([U * 3.95, V_ * w * .93, h * (np.abs(V_) ** 2.6) * .94 - .02], -1)); put = lambda M: M.scale(k).rz(a).move(x, y, .05)
        s.add(put(B), m); s.add(put(I), 'in')
        for q in (-1, 1): s.add(put(tube(np.stack([u * 4.1, q * w[:, 0], h[:, 0] - .35], 1), .085, 7)), 'white' if m == 'blue' else 'red')
        for x_ in (-2.0, -.2, 1.7): s.add(put(cbox(x_, 0, .55, .42, 2.0, .09)), 'wood')
        if mast: s.add(put(tube([(.6, 0, 0), (.6, 0, 5.2)], .08, 7)), 'wood'); s.add(put(tube([(.6, 0, 1.6), (-2.7, 0, 2.5)], .09, 7)), 'red')
        s.add(put(sphere(.42, 14, 10).move(-2.8, .45, .85)), 'yel')
    boat(-1.3, 3.4, .30, 1.15, 'blue'); boat(5.2, 9.6, -.16, 1.1, 'blue2'); boat(-6.6, 10.6, .10, 1.1, 'blue2'); boat(-.6, 16.0, .05, 1.1, 'blue'); boat(8.8, 17.5, .2, 1.1, 'blue'); boat(-10.6, 18.0, -.12, 1.1, 'blue', False)
    s.add(box(-90, 25, -3, 90, 60, 1.9), 'quay'); s.add(box(-90, 34, 0, 90, 38, 9.4), 'stone')
    for x in np.arange(-60, 60, 2.7): s.add(cbox(x, 34.7, 10.1, 1.5, 1.3, 1.6), 'stone')
    X = 5.5; s.add(box(X - 4.6, 31.5, 0, X + 4.6, 40, 17), 'stone'); a = np.linspace(0, np.pi, 21); s.add(cbox(X, 31.4, 3.6, 3.8, .4, 4.4), 'dk'); s.add(surf(np.stack([np.stack([X + r * np.cos(a), 0 * a + 31.18, 5.8 + r * np.sin(a)], -1) for r in (.02, 1.9)]), flat=True), 'dk'); s.add(surf(np.stack([np.stack([X + r * np.cos(a), 0 * a + 31.1, 5.8 + r * np.sin(a)], -1) for r in (1.9, 2.6)]), flat=True), 'white')
    for x in (-3.6, 3.6): s.add(cbox(X + x, 32.4, 18, 1.8, 1.8, 2.2), 'stone')
    for x in (-1.2, 1.2): s.add(cbox(X + x, 32.4, 17.7, 1.3, 1.6, 1.4), 'stone')
    for x, w, h, d in ((-26, 8, 15, 52), (-17.5, 8.4, 18.5, 54), (-9, 8, 14.6, 51), (-1.4, 6.6, 17, 55), (15, 9, 16, 52), (24, 8.6, 19, 55), (33, 9, 15, 52)):
        s.add(box(x - w / 2, d, 0, x + w / 2, d + 9, h), 'white')
        for i in (-1, 1): s.add(cbox(x + i * w * .24, d - .05, h - 3.0, 1.3, .25, 1.9), 'sh')
    for x, y, z, r in ((-6.5, 22, 13.4, .3), (-3.2, 25, 16.0, -.2), (1.2, 20, 14.6, .1)):
        for q in (-1, 1): s.add(Mesh([[(x, y, z), (x + q * 1.0, y + .1, z + .55 + r * q), (x + q * .5, y + .5, z + .15)], [(x + q * 1.0, y + .1, z + .55 + r * q), (x + q * 1.9, y + .2, z + .25 + 1.6 * r * q), (x + q * .5, y + .5, z + .15)]]), 'gull')
        s.add(sphere(.24, 10, 8).scale(1, 2.2, .9).move(x, y + .2, z), 'gull')
    sun = azel(-132, 38); env = sky_day(sun=sun, seed=33, zen='#2a74c4', hor='#d3e4ec', cloud=.55, cth=(.06, .5), cscale=.55); return go(s, camera((-.5, -11.5, 6.6), (.4, 30, 6.4), 44), sun, env, ev=.12, sat=1.45)


def hilltown():
    """White houses under tiled roofs climbing a hill to a clock tower, a river and a stone bridge in front."""
    s, rn = base(16); city_mats(s, lit=0); water(s, '#2a6f86', -60, 128, 3000, bump=.22, sc=.5, rough=.12); s.mat('stone', '#e2d6bd', .9, .02, grunge=(.2, .25)); s.mat('tow', '#f3ead6', .85, grunge=(.3, .14)); s.mat('dk', '#2b2f36', .9); s.mat('face', '#fdfaf0', .6); s.mat('g', '#4c6f33', .9, grunge=(.05, .5)); s.mat('tile', '#c4613a', .85, grunge=(.6, .3)); s.mat('blue', '#2f62ad', .4)
    hc = (6., 300.); f = lambda x, y: 1.6 + 74 * np.exp(-(((x - hc[0]) / 120) ** 2 + ((y - hc[1]) / 105) ** 2) ** 1.15) * ss(112, 190, y) + 3 * fbm(x * .012, y * .012, 3, 4)
    s.add(heightmesh(f, -420, 420, 126, 560, 220, 160), 'g'); s.add(box(-500, 122, -2, 500, 128, 3.4), 'stone'); o = new_out(); at = lambda x, y: float(f(np.array([x]), np.array([y]))[0])
    for i, y in enumerate(np.arange(136, 292, 12.5)):
        x = -170 + rn.uniform(0, 8)
        while x < 175:
            w = rn.uniform(8.5, 13.5)
            if not (abs(x + w / 2 - hc[0]) < 27 and y > 268) and rn.random() > .08: house(o, x + w / 2, y + rn.uniform(-2, 2), at(x + w / 2, y) - 1, w, 10, rn.uniform(7.5, 14) if i else rn.uniform(11, 16), rn.uniform(-.10, .10), rn, 0, hexc(('#f7f1e4', '#f3ead8', '#f9f5ec', '#efdcb8', '#f4e3cf')[rn.integers(5)]), 'hip' if rn.random() < .7 else 'gable', y < 215, 10)
            x += w + rn.uniform(.2, 2.0)
    flush(s, o)
    for _ in range(90): x, y = rn.uniform(-190, 200), rn.uniform(150, 285); tree(s, x, y, at(x, y), rn.uniform(8, 13), rn.uniform(3.4, 5.2), rn, 1600, .42)
    X, Y = hc; z = at(X, Y) - 3; s.add(box(X - 58, Y - 6, z - 12, X + 58, Y + 16, z + 21), 'tow'); s.add(quads([[(X - 60, Y - 8, z + 21), (X + 60, Y - 8, z + 21), (X + 60, Y + 5, z + 28), (X - 60, Y + 5, z + 28)]]), 'tile')
    for x in np.arange(X - 52, X + 53, 8): s.add(cbox(x, Y - 6.1, z + 13, 2.6, .3, 5.4), 'dk'); s.add(cbox(x, Y - 6.1, z + 4.5, 2.6, .3, 4.4), 'dk')
    tx = X + 6; s.add(box(tx - 7, Y - 11, z - 10, tx + 7, Y + 3, z + 52), 'tow'); s.add(cbox(tx, Y - 4, z + 53, 16, 16, 1.8), 'stone'); s.add(box(tx - 5.2, Y - 9, z + 53, tx + 5.2, Y + 1, z + 64), 'tow'); s.add(cbox(tx, Y - 4, z + 64.6, 12, 12, 1.4), 'stone'); s.add(cbox(tx, Y - 9.1, z + 58.6, 3.6, .4, 6.4), 'dk')
    s.add(lathe([(5.4, 0), (4.6, 2.6), (2.0, 5.6), (.6, 7.2), (.25, 11), (0, 13)], 24).move(tx, Y - 4, z + 65), 'tow'); d = disk(4.2, 0, 40).P[..., [0, 2, 1]] * [1, 1, 1]; s.add(cbox(tx, Y - 11.15, z + 43, 8.6, .4, 8.6), 'blue'); a = np.linspace(0, 2 * np.pi, 41); s.add(surf(np.stack([np.stack([tx + r * np.cos(a), 0 * a + Y - 11.45, z + 43 + r * np.sin(a)], -1) for r in (.02, 3.7)]), flat=True), 'face')
    s.add(cbox(tx, Y - 11.6, z + 44.2, .55, .2, 2.6), 'dk'); s.add(cbox(tx + .9, Y - 11.6, z + 43, 2.0, .2, .55), 'dk')
    # the bridge: five arches across the river's near half
    for i in range(7):
        x0 = -78 + i * 26; s.add(box(x0 - 2.6, 92, -3, x0 + 2.6, 99, 8), 'stone'); b = np.linspace(0, np.pi, 17); r = 10.4; q = np.stack([x0 + 13 + r * np.cos(b), 0 * b + 92, 1.5 + 7.4 * np.sin(b)], -1); top = q * [1, 1, 0] + [0, 0, 11.4]; s.add(surf(np.stack([q, top])), 'stone'); s.add(surf(np.stack([q, q + [0, 7, 0]])), 'stone')
    s.add(box(-120, 91.4, 10.8, 120, 99.6, 12.6), 'stone')
    sun = azel(-128, 36); env = sky_day(sun=sun, seed=18, zen='#2b72c4', hor='#d6e5ea', cloud=.6, cth=(.05, .5), cscale=.5); return go(s, camera((-4, -52, 26), (4, 300, 62), 33), sun, env, suncol=(13, 10.6, 7.8), ev=.12, fog=.00025, fogcol=(.70, .80, .9), sat=1.5)


ALL = dict(boats=boats, hilltown=hilltown, andes=andes, reeds=reeds, minaret=minaret, lake=lake, harbour=harbour, lighthouse=lighthouse, wing=wing, jet=jet, beach=beach, door=door)
def make(n, draft=False, seed=5):
    import time; t = time.time(); w = 200 if draft else 640; r, dev = ALL[n](); cm = r['cam']; cm.tanx = cm.tany; r['denoise'] = .55; hdr, _, _ = core.render(**r, size=w, height=w, spp=16 if draft else 56, radius=4)
    out = 210 if draft else 420; core.save(photo2.finish(hdr, (out, out), **dev), f := DIR + n + ('_draft' if draft else '') + '.png'); print(n, round(time.time() - t), 's', f, flush=True)


if __name__ == '__main__':
    a = sys.argv[1:]; d = 'draft' in a
    for n in [x for x in a if x != 'draft'] or ALL:
        if d or not os.path.exists(DIR + n + '.png'): make(n, d)

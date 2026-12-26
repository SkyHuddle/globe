"""Round 2: zoomed into Lisbon at street level, in daylight. The older dark street model (scenes/city2.py), recoloured and relit.
python3 screens/r2_05_zoom_city.py            (q=.35 as an argument gives a quick look at the scene alone)"""
import sys, os, math, ctypes; sys.path.insert(0, '/home/user/v2')
import numpy as np
from scenes import city2 as C2

OUT = '/home/user/v2/out/v9/v3/round2/05-zoom-city.png'; TMP = '/home/user/v2/out/v3/r2zoom/'


class Col(float):                                  # a tone that also carries a colour, for the model's ground painter
    def __new__(cls, h):
        o = float.__new__(cls, .5); o.rgb = tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)); return o


DAY = dict(ground='#EFE6D8', street='#FBF6EC', lane='#F6EFE2', square='#FFF3DC', block='#E6DAC4', park='#A2D584', path='#EFE3C2', far='#B9D79A', water='#3FA9EE')
C2.TONE.update({k: Col(v) for k, v in DAY.items()}); C2._g = lambda v: C2.skia.Color4f(*v.rgb, 1.)


def tones(plan):
    M, A = plan.MAT, plan.AUX; h = (np.sin(A * 12.9898) * 43758.5453) % 1.; out = np.zeros((len(M), 3), np.float32)
    base = {0: '#EFE6D8', 1: '#FFF4E2', 4: '#8DC872', 6: '#FFF4E2', 7: '#FBEBD0'}
    for k, c in base.items(): out[M == k] = C2.lin(c)
    out[M == 1] *= (.93 + .1 * h[M == 1])[:, None]
    P = np.array([C2.lin(c) for c in ('#F3B496', '#EFA585', '#F6C2A6', '#EB9C7C', '#F8D0B6', '#F5E0CA')]); r = (M == 2) | (M == 3); out[r] = P[(h[r] * 5.999).astype(int)]
    plan._c = np.ascontiguousarray(np.clip(out, 0, 1), np.float32); return plan._c


C2.Plan.tones = tones


def finish(hdr):
    m = hdr.max(-1, keepdims=True); k = .55; y = np.where(m < k, m, k + (1 - k) * (1 - np.exp(-(m - k) / (1 - k)))); x = np.clip(hdr * (y / np.maximum(m, 1e-9)), 0, 1)
    l = x @ np.array([.2126, .7152, .0722], np.float32); x = np.clip(l[..., None] + (x - l[..., None]) * 1.04, 0, 1)
    s = np.where(x <= .0031308, x * 12.92, 1.055 * np.maximum(x, 1e-9) ** (1 / 2.4) - .055); return np.clip(s * 255 + .5, 0, 255).astype(np.uint8)


def render(q=1., center=(45, 330), span_m=440., pitch=48., heading=172., fov=30., ax=.5, ay=.52, spp=8, sun_az=62., sun_el=42.):
    W, H = int(1206 * q), int(2622 * q); plan = C2.get_plan(7); L = C2.lib(); f = ctypes.c_float
    cam = C2.camera(plan, W, H, center, span_m, pitch, heading, fov, ax, ay); plan.upload(); ppm = W / span_m
    lo, hi, s = C2._ground_window(cam, max(2.2, ppm * 1.55)); D = C2.DOM
    near = C2.draw_ground(plan, lo[0], lo[1], hi[0] - lo[0], hi[1] - lo[1], s); far = C2.draw_ground(plan, D[0], D[2], D[1] - D[0], D[3] - D[2], .8)
    for i, (a, x, y, z) in enumerate(((near, lo[0], lo[1], s), (far, D[0], D[2], .8))): L.rt_tex(i, a.ctypes.data_as(C2._u8), a.shape[1], a.shape[0], f(x), f(y), f(z))
    sc = C2.CityScene(None, plan, cam, W, H, dict(lights=[])); L.rt_lights(0, C2._fp(np.zeros(15, np.float32)))
    par = {k: cam[k] for k in ('eye', 'right', 'up', 'fwd', 'tanx', 'tany', 'cx', 'cy')}; A = np.array
    par.update(sun=C2._dir(sun_az + heading, sun_el), sun_col=A([1., .90, .74]) * .80, sun_soft=.05, zen=A([.40, .50, .68]) * .80, hor=A([.62, .74, .90]) * .8, horsun=A([.80, .80, .80]) * .8, sky_k=1.5, sky_gain=1., amb_gain=1., bounce=1.,
               fog=A([.55, .76, .95]), fogsun=A([.70, .84, .96]), fog0=cam['dist'] * 1.10, fogd=700., fogp=1.4, wat=C2.lin(DAY['water']), wat_ref=.7, ripple=.03, wat_spec=0., facade=.34, bclamp=1.6)
    buf = []
    for n, k in C2._PAR: buf += list(np.atleast_1d(par[n]).astype(float)) if k == 3 else [float(par[n])]
    buf = np.array(buf, np.float32); hdr, aux, ind = (np.zeros((H, W, k), np.float32) for k in (3, 3, 9))
    L.rt_render(buf.ctypes.data_as(ctypes.c_void_p), W, H, int(spp), ctypes.c_uint32(11), C2._fp(hdr), C2._fp(aux), C2._fp(ind)); L.rt_filter(W, H, C2._fp(aux), C2._fp(ind), C2._fp(hdr), f(1.6 / ppm))
    return sc, finish(hdr)


def main(out=OUT):
    from kit import Screen, status_bar, home_indicator, nav3, T, text, paint, icon, rrect
    from kit import nav
    from kit.text import measure
    from kit.nav4 import add_button4
    from screens.r2_04_zoom_country import pin_big, place_capsule, fades
    from PIL import Image
    q = 2 if FULL else 1
    sc, px = render(q=q, spp=5)
    if q > 1: px = np.asarray(Image.fromarray(px).resize((1206, 2622), Image.BOX))
    s = Screen(); s.blit(np.ascontiguousarray(px), 0, 0); fades(s, 130, 90)
    P = lambda x, y, z: [v / 3 / q for v in sc.project(x, y, z)]
    for x, y, z in SPOTS[1:]: pin_big(s, *P(x, y, z), r=8.2)
    x, y = P(*SPOTS[0]); pin_big(s, x, y, r=12.5, fill=0xFFFFC53D); s.changed()
    n = 'Pastelaria Aurora'; w = measure(n, size=17, weight='semibold') + 30; tx = min(max(x - w / 2, 16), 402 - 16 - w); ty = y - 12.5 * 3.05 - 9 - 40
    nav.dark_glass(s, tx, ty, w, 40, tint=.62); text(s, n, tx + 15, ty + 26, size=17, weight='semibold')
    place_capsule(s, 'Lisbon', '38 places'); nav3.tab_bar3(s, 0); add_button4(s); nav3.report(); status_bar(s); home_indicator(s); print(s.save(out))


FULL = 'draft' not in sys.argv
# metres on the model's plan and height of the pin's tip: the selected café first
SPOTS = [(-22, 338, 12), (110, 640, 1), (160, 330, 2), (-150, 392, 12), (-40, -20, 12)]

if __name__ == '__main__':
    if len(sys.argv) > 1 and '=' in sys.argv[1]:
        from PIL import Image
        Image.fromarray(render(**eval('dict(%s)' % sys.argv[1]))[1]).save(TMP + (sys.argv[2] if len(sys.argv) > 2 else 'try') + '.png')
    else: main()

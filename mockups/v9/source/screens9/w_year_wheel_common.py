"""Year wheel on the shared kit (u_kit). Data, globes and markers come from t_year_wheel_common; the wheel, its hub and the lines are new."""
from t_year_wheel_common import *
from t_year_wheel_common import planet, sink, pins, wedge, mix, ratio, YEARS, CITIES
from kit.icons import icon
from u_kit import *

OUT = '/mnt/project-files/mockups/v7/year-wheel/'; os.makedirs(OUT, exist_ok=True)
CX, CY = 201, 858
R0, R1, GROW, STEP, BEZ = 118, 196, 12, 24., 17                 # hub edge, wedge edge, how far the chosen year stands out, degrees a year, dial
HUB, LINE, ENDS = 815, 618, 664                                 # button centre, the year's line (baseline), corner buttons
# the same hue in four steps, nearest year first. Yellow and orange step towards amber, because yellow only made darker turns olive.
STEPS = {COL['NA']: (0xFFFF6A5A, 0xFFF26253, 0xFFD6503F, 0xFFB03E30), COL['EU']: (0xFFFFC53D, 0xFFF7B934, 0xFFE3A126, 0xFFC4861A),
         COL['SA']: (0xFF34D17F, 0xFF30C577, 0xFF28A865, 0xFF1F8650), COL['AF']: (0xFFFF9A3D, 0xFFF39036, 0xFFD67823, 0xFFAF5D16),
         COL['AS']: (0xFF9B8CFF, 0xFF9184F2, 0xFF7B6ED6, 0xFF6055B0)}
NONE = (0xFF464A55, 0xFF343740, 0xFF2B2D35, 0xFF23252B)         # a year with nothing new
LOOSE_C = 0xFF565B69                                            # 'Sometime': no continent's colour


def year(s, words, x, y, style='row', color=WHITE, align='left', strong=False):
    """put(), but with the face's ordinary figures. Rule 11 is broken here on purpose: the equal-width wide figures have a slashed zero
    and a slab 1, so 2014 looked like code and unlike the big counts. No column here needs them: every year starts with 20."""
    st = dict(TYPE[style]); st.update(dict(width='semiexpanded', weight='bold', tracking_em=-.006) if strong else {})
    text(s, str(words), x, y, color=color, align=align, tnum=False, **st); s.changed()


class Even(Globe):
    """One hue for each continent: Spain no longer reads as Africa, Mexico no longer as another red (reviewers, point 10)."""
    shade = dict(Globe.shade, ESP='#FFBE34', DEU='#FFC53D', MEX='#F75F51', CAN='#FF7A68')


def planet(camera, visited, states):
    g = Even(1206, 2622, **camera)
    f = '/home/user/v2/out/v7/year-wheel/g-' + hashlib.md5(repr((sorted(camera.items()), sorted(visited), sorted(states))).encode()).hexdigest()[:10] + '.npy'
    if not os.path.exists(f): np.save(f, g.render(list(visited), list(states)))
    return g, np.load(f)


CAM_WHOLE = dict(cx=603, cy=358 * 3, radius=555, lat0=26, lon0=-42, roll_deg=0)      # the globe whole, margin to margin: x 16..386, y 173..543


def step_of(cols, i): return cols[min(3, max(0, i))]


def wheel(s, at, slots, cy=CY, level=None, words=1, shadow=.5, loose=False, pointer=True):
    """slots: [(label, [continents])]. at: which one is at the pointer. level: how full that wedge is, 0..1 (None = full).
    words: labels this many places to either side. loose: the first slot is 'Sometime', exactly two years wide, so the years stay on the dial's marks."""
    c = s.c; R = R1 + BEZ
    if shadow: c.drawCircle(CX, cy, R + 2, paint(T.BLACK, shadow, blur=14))
    c.drawCircle(CX, cy, R, paint(0xFF101115)); c.drawCircle(CX, cy, R - .5, paint(WHITE, .22, stroke=1.))
    mid = [0.] + [i + 1.5 for i in range(len(slots) - 1)] if loose else list(range(len(slots)))
    u = mid[at]
    for i in range(-30, 31):                                                     # the dial: five marks a year, all the way round
        a = i / 5 * STEP + (STEP / 2 if loose and at == 0 else 0)
        if abs(a) > 100: continue
        yr = i % 5 == 0; f = max(.35, 1 - abs(a) / 120)
        if abs(a) > (STEP * (2 if loose and at == 0 else 1)) / 2 - .2:
            c.save(); c.translate(CX, cy); c.rotate(a); c.drawLine(0, -(R - 4), 0, -(R - (11 if yr else 8)), paint(WHITE, (.80 if yr else .36) * f, stroke=1.6 if yr else 1.1)); c.restore()
    low = 99
    for i, (label, ks) in enumerate(slots):
        a = (mid[i] - u) * STEP; off = abs(i - at)
        if abs(a) > 106: continue
        lone = loose and i == 0; half = STEP * (2 if lone else 1) / 2 - (2.6 if lone else .7)
        r1 = R1 + (GROW if off == 0 else 0); cols = [LOOSE_C] if lone else [step_of(STEPS[COL[k]], off) for k in ks] or [step_of(NONE, off)]
        p = wedge(a - half, a + half, R0, r1, cy, 6.); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); u_ = sorted(set(cols), key=cols.index); w = 2 * half / len(u_)
        if off == 0 and level is not None:                                       # filling: grey like a year with nothing in it, and the colour rises through it as one piece
            c.drawPath(wedge(a - half - 1, a + half + 1, R0 - 2, r1 + 2, cy, 0), paint(NONE[0])); top = R0 + 46 + (r1 - R0 - 46) * level
            c.drawPath(wedge(a - half - 1, a + half + 1, R0 - 2, top, cy, 0), paint(cols[0])); c.drawPath(wedge(a - half - 1, a + half + 1, top - 2.2, top, cy, 0), paint(0xFFFFF1C4))
        else:
            for j, col in enumerate(u_): c.drawPath(wedge(a - half + j * w - .2, a - half + (j + 1) * w + .2, R0 - 2, r1 + 2, cy, 0), paint(col))
        c.restore()
        if off <= words:
            ink = INK if ks and not lone else WHITE; low = min(low, ratio(ink, cols[0])); st = 'row' if not off else 'body'
            c.save(); c.translate(CX, cy); c.rotate(a); year(s, label, 0, -(R0 + (34 if off else 36)), st, ink, 'center', strong=True); c.restore()
    c.drawCircle(CX, cy, R0 - 4, paint(0xFF17181C)); c.drawCircle(CX, cy, R0 - 4.5, paint(WHITE, .12, stroke=1.))
    y = cy - R1 - GROW - 5; tri = skia.Path().addPoly([skia.Point(CX - 10, y - 11), skia.Point(CX + 10, y - 11), skia.Point(CX, y + 1)], True)
    if pointer: c.drawPath(tri, paint(T.BLACK, .5, blur=3)); q = paint(WHITE); q.setPathEffect(skia.CornerPathEffect.Make(2.5)); c.drawPath(tri, q)
    s.changed(); print('   lowest wheel label contrast %.1f' % low)


def play(s, on=False, cy=HUB - 5, d=62):
    """The hub's one white button: play, or pause while it plays."""
    c = s.c; c.drawCircle(CX, cy, d / 2, paint(WHITE))
    if on:
        for x in (-10, 3): c.drawRoundRect(skia.Rect.MakeXYWH(CX + x, cy - 11.5, 7, 23), 2, 2, paint(INK))
    else:
        t = skia.Path().addPoly([skia.Point(CX - 8, cy - 13), skia.Point(CX + 14.5, cy), skia.Point(CX - 8, cy + 13)], True); q = paint(INK); q.setPathEffect(skia.CornerPathEffect.Make(4)); c.drawPath(t, q)
    s.changed()


def hub_button(s, label):
    w = wide(label, 'body', True) + 34; primary_button(s, label, CX - w / 2, HUB - 25, w)


def names(s, items, y=LINE):
    """The year's countries on one line, 17 wide bold: (name, landed?). White once it has landed, quiet while it is still to come. Longer lines scroll."""
    gap = 20; W = [wide(n, 'body', True) for n, _ in items]; tot = sum(W) + gap * (len(W) - 1); x = 201 - tot / 2
    for i, ((n, on), w) in enumerate(zip(items, W)):
        put(s, n, x, y, 'body', WHITE if on else T.rgba(WHITE, .58), strong=True); x += w
        if i < len(items) - 1: s.c.drawCircle(x + gap / 2, y - 5.6, 1.8, paint(WHITE, .6))
        x += gap
    s.changed(); print('   names', round(tot), 'pt')


def closer(s): round_button(s, 'x', 38, ENDS)


def bar(s, dy, icons=1., words=1.):
    """The kit's bar and plus, dy points from their place, on their way out or in. Drawn before the wheel, which passes in front of them."""
    def faded(k, draw):
        s.changed(); a = s.snapshot().astype(np.float32).copy(); draw(); s.changed()
        if k < 1: b = s.snapshot(); b[...] = (a + (b.astype(np.float32) - a) * k + .5).astype(np.uint8); s.changed()
    x, y, w, h = BAR; y += dy; ax, ay, d = ADD; ay += dy; st = (w - 8) / 3
    glass(s, x, y, w, h); glass(s, ax, ay, d, d); s.c.drawPath(capsule(x + 4, y + 4, st, h - 8), paint(WHITE, .17)); s.changed()
    def signs():
        for i, (_, n, z) in enumerate(nav3.TABS3): icon(s, n, tab_x(i), y + 22, z - 1, WHITE if i == 0 else T.rgba(WHITE, .84), weight='fill')
        q, cx, cy = 10.6, ax + d / 2, ay + d / 2; p = paint(WHITE, stroke=3.3); s.c.drawLine(cx - q, cy, cx + q, cy, p); s.c.drawLine(cx, cy - q, cx, cy + q, p)
    def names_():
        for i, (l, *_) in enumerate(nav3.TABS3): put(s, l, tab_x(i), y + 49.6, 'label', WHITE if i == 0 else T.rgba(WHITE, .84), 'center')
    if icons: faded(icons, signs)
    if words: faded(words, names_)


def done(s, name): nav.report(); status_bar(s); home_indicator(s); s.changed(); s.save(OUT + name); print(name)

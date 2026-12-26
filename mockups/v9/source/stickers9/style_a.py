"""Country stickers, style A: an illustrated scene in a die-cut shape, in the drawing language of the city stickers."""
import math, os, sys, functools
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import skia
from stickers.pen import *
from stickers.core import _shadow, _gloss

CREAM = '#FFF3DC'
BORDER = 2.8                      # white edge, in art units (the art is about 100 wide)
OUT = '/home/user/v2/out/v9/v3/stickers2'

# ---------------------------------------------------------------- lettering
# A small hand-drawn alphabet: heavy, waisted stems, cap height 12. (outline, counter, width)
G = {
 'J': ('M3.4 0H8Q7.4 3.6 7.4 7.4C7.4 10.9 5.6 12.2 3.2 12.2C1.6 12.2 .4 11.7 -.4 10.9L.8 7.9C1.4 8.6 2 9 2.7 9C3.7 9 4 8.3 4 7.1Q4 3.4 3.4 0Z', None, 8),
 'A': ('M-.4 12Q2.4 6 3.3 0H7.3Q8.2 6 11 12H7.1L6.6 9.8H4L3.5 12Z', 'M5.3 3.6L6.1 7.3H4.5Z', 10.6),
 'P': ('M0 0H5.3C8.6 0 10 1.7 10 4.1C10 6.8 8.3 8.4 5.5 8.4H4Q4.05 10.4 4.5 12H-.1Q.5 6 0 0Z', 'M4 2.8H5.1C6.1 2.8 6.6 3.4 6.6 4.2C6.6 5.1 6.1 5.7 5.1 5.7H4Z', 9.8),
 'N': ('M0 0H3.8L7.1 6.1Q7.1 3 6.7 0H10.4Q9.9 6 10.4 12H6.8L3.2 5.6Q3.2 9 3.7 12H0Q.5 6 0 0Z', None, 10.4),
 'M': ('M.6 0H4.1L6.3 5.2L8.5 0H12Q12.1 6 12.9 12H9.2Q9 9 8.9 6L7 10.4H5.6L3.7 6Q3.6 9 3.4 12H-.3Q.5 6 .6 0Z', None, 12.6),
 'E': ('M0 0H7.7V3.3Q5.8 2.8 4 2.8V4.6H6.8V7.2H4V9.2Q6 9.2 8 8.6V12H0Q.5 6 0 0Z', None, 8),
 'X': ('M0 0H4.1L5.4 3L6.8 0H10.6Q8.7 3 7.3 5.9Q8.8 9 11 12H6.8L5.2 8.7L3.6 12H-.4Q1.9 9 3.4 6Q1.9 3 0 0Z', None, 10.6),
 'I': ('M0 0H4.4Q3.9 6 4.4 12H0Q.5 6 0 0Z', None, 4.4),
 'C': ('M9.4 1L8.9 4.3C8 3.4 7.1 3 6.2 3C4.6 3 3.8 4.2 3.8 6C3.8 7.9 4.7 9 6.3 9C7.3 9 8.2 8.6 9.1 7.9L9.6 11C8.5 11.8 7.1 12.2 5.6 12.2C2 12.2 -.1 9.8 -.1 6C-.1 2.2 2.2 -.2 5.8 -.2C7.2 -.2 8.5 .2 9.4 1Z', None, 9.4),
 'O': ('M5.6 -.2C9.2 -.2 11.3 2.2 11.3 6C11.3 9.8 9.2 12.2 5.6 12.2C2 12.2 -.1 9.8 -.1 6C-.1 2.2 2 -.2 5.6 -.2Z', 'M5.6 3C4.4 3 3.8 4.1 3.8 6C3.8 7.9 4.4 9 5.6 9C6.8 9 7.4 7.9 7.4 6C7.4 4.1 6.8 3 5.6 3Z', 11.2)}

def glyph(ch):
    o, i, w = G[ch]
    return (minus(o, i) if i else P(o)), w

def arc_text(t, cx, cy, r, cap, track=1.4):
    """Letters standing on a circle, centred at the top."""
    k = cap / 12; gs = [glyph(c) for c in t]
    kern = [dict(JA=-.4, PA=-2.2, AN=-.4, AP=-.5).get(t[i:i+2], 0) * k + track for i in range(len(t) - 1)] + [0]
    total = sum(w for _, w in gs) * k + sum(kern)
    out, s = skia.Path(), -total / 2
    for (g, w), kn in zip(gs, kern):
        th = (s + w * k / 2) / r
        out.addPath(xf(xf(g, -w * k / 2, -cap, 0, k), cx + r * math.sin(th), cy - r * math.cos(th), math.degrees(th)))
        s += w * k + kn
    out.setFillType(skia.PathFillType.kEvenOdd)
    return out

WOVEN = {'P': '111110 111111 110011 111111 111110 110000 110000', 'E': '111111 111111 110000 111100 110000 111111 111111',
         'R': '111110 111111 110011 111110 111110 110111 110011', 'U': '110011 110011 110011 110011 110011 111111 011110'}
def woven(t, cx, y, cell, gap=1.5):
    """Letters counted out in stitches."""
    rows = {c: WOVEN[c].split() for c in t}; w = (6 * len(t) + gap * (len(t) - 1)) * cell; x = cx - w / 2
    ps = []
    for c in t:
        for j, row in enumerate(rows[c]):
            i = 0
            while i < 6:
                if row[i] == '1':
                    n = i
                    while n < 6 and row[n] == '1': n += 1
                    ps.append(R(x + i * cell, y + j * cell, x + n * cell, y + (j + 1) * cell + .01)); i = n
                else: i += 1
        x += (6 + gap) * cell
    return union(*ps)

# ---------------------------------------------------------------- Japan: a tall arch
def blossom(a, x, y, r, c, rot=0, pop=True, core='#D6336C'):
    for i in range(5):
        a.f(c, xf(f'M0 0C{-r*.12} {-r*.14} {-r*.5} {-r*.36} {-r*.44} {-r*.72}C{-r*.4} {-r*.94} {-r*.18} {-r*1.02} {-r*.08} {-r*1.02}L0 {-r*.92}L{r*.08} {-r*1.02}C{r*.18} {-r*1.02} {r*.4} {-r*.94} {r*.44} {-r*.72}C{r*.5} {-r*.36} {r*.12} {-r*.14} 0 0Z', x, y, rot + 72 * i), pop)
        a.f(core, xf(line(f'M0 0V{-r*.4}', r * .09), x, y, rot + 72 * i), pop)
    a.f(core, O(x, y, r * .2), pop)

def japan():
    a = Art(P('M0 50C0 22.4 22.4 0 50 0C77.6 0 100 22.4 100 50V119C100 127 94 133 86 133H14C6 133 0 127 0 119Z'))
    a.wash('#7466E3', '#FFC9C4', 6, 92)
    a.f('#FF4F45', O(50, 51, 26.4))
    # the mountain: lit slope, shaded slope, snow
    mt = lambda d: xf(d, 44 - 50 * 1.22, 46 - 53 * 1.22, 0, 1.22)
    body = mt('M-30 116C4 100 28 78 41 55Q42.6 52.4 45.4 53.2L50 52.4L55 53.4Q57.6 52.4 59 55C72 78 96 100 130 116V130H-30Z'); a.f('#4B3E9C', body)
    a.f('#372C7E', mt('M59 55C72 78 96 100 130 116V130H60C66 106 58 96 62 84C57 76 61 64 55 53.4Q57.6 52.4 59 55Z'))
    a.f('#FFFBF2', both(body, mt('M20 50H80V76L71 72.8L65.4 70.6L62.6 76.6L57 70.8L50.6 80L46 71.4L40.6 77.8L36.2 70.8L29 73L20 76Z')))
    a.f('#CFC6F7', both(body, mt('M55 53.4V48H80V76L71 72.8L65.4 70.6L62.6 76.6L57 70.8C59.6 66 58 58.6 55 53.4Z')))
    # flat ribbons of mist
    a.f('#FFE3DC', union(R(-20, 88, 34, 92.6, 2.3), R(-20, 92.4, 22, 97, 2.3), R(74, 80, 120, 84.6, 2.3), R(84, 84.4, 120, 89, 2.3)))
    # far shore and water
    a.f('#2A235E', hump([(-20, 101), (6, 98), (24, 101), (46, 103), (74, 100), (96, 97), (120, 100)]))
    a.f('#1F8F9C', R(-20, 104, 120, 160)); a.f('#17707F', hump([(-20, 119), (20, 121), (55, 118), (90, 121), (120, 119)], 170))
    a.f('#8ED8D2', join(R(6, 108.4, 20, 109.8, .7), R(27, 112, 38, 113.4, .7), R(86, 108, 97, 109.4, .7)))
    # the gate, standing in the water
    x0 = len(a.ops); x = 54; red, dk = '#FF4F45', '#C52F3C'
    a.f('#C52F3C', join(R(x - 16.4, 117, x - 9.6, 119, 1), R(x + 9.6, 117, x + 16.4, 119, 1)))
    a.f('#FF8F7E', join(R(x - 15, 121, x - 10, 122.4, .7), R(x + 10, 121, x + 15, 122.4, .7), R(x - 14, 124.4, x - 11, 125.6, .6), R(x + 11, 124.4, x + 14, 125.6, .6)))
    for s in (-1, 1):
        a.f(red, P(f'M{x+s*10.6-2.2} 80H{x+s*10.6+2.2}L{x+s*12.8+2.5} 118H{x+s*12.8-2.5}Z'))
        a.f(dk, P(f'M{x+s*10.6+.6} 80H{x+s*10.6+2.2}L{x+s*12.8+2.5} 118H{x+s*12.8+.8}Z'))
    a.f(red, R(x - 19, 89, x + 19, 93)); a.f(dk, R(x - 19, 92, x + 19, 93)); a.f(red, R(x - 2, 82, x + 2, 90))
    a.f(red, P(f'M{x-22} 77Q{x} 82 {x+22} 77L{x+21} 82.6Q{x} 86 {x-21} 82.6Z'))
    a.f('#2A235E', P(f'M{x-25.6} 72.4Q{x} 80 {x+25.6} 72.4L{x+23.6} 78.2Q{x} 83 {x-23.6} 78.2Z'))
    for n in range(x0, len(a.ops)):
        p, *rest = a.ops[n]; a.ops[n] = (xf(p, 69.5 - 54 * .86, 122 - 119 * .86, 0, .86), *rest)
    # lettering, on the same centre as the sun and the arch
    a.f(CREAM, arc_text('JAPAN', 50, 51, 30.6, 13.6, 1.5))
    # a blossom branch reaching in from the left, over the edge
    br = '#3B1F4D'
    a.s(br, 'M-2 126C4 116 4 106 12 98', 2.4); a.s(br, 'M5 109C3 101 4 95 2 88', 1.7); a.s(br, 'M3.6 116C10 114 14 113 19 114.6', 1.6)
    blossom(a, 14, 96, 8.5, '#FFB3CF', 10); blossom(a, 1.4, 86, 7.8, '#FFD0E1', -20); blossom(a, 21, 115.6, 7.2, '#FFD0E1', 30)
    blossom(a, 4.4, 104, 7.4, '#FF93BC', 40); blossom(a, 5, 122, 8.5, '#FFB3CF', 0)
    return a

# ---------------------------------------------------------------- Mexico: a soft square
def mexico():
    a = Art(P('M50 0C86 0 100 11 100 42V78C100 109 86 120 50 120C14 120 0 109 0 78V42C0 11 14 0 50 0Z'))
    a.wash('#FF5F54', '#FFB07E', 10, 92)
    a.f('#FFD36B', O(27, 60, 17))
    a.f('#D9474F', 'M-20 92L-4 76L8 82L22 70L38 84L60 74L78 84L92 72L120 90V120H-20Z')
    # stepped pyramid: lit front, shaded side, one stair
    lit, lip, sh, shl = '#FBE3B4', '#FFF6E2', '#B8573F', '#D67B52'
    n = 6; top, foot = 57, 99; h = (foot - top) / n
    for i in range(n):
        y0 = top + i * h; f0, f1 = 47 - i * 6.4, 63 + i * 3.6; s1 = 73 + i * 6.2
        a.f(sh, P(f'M{f1} {y0}H{s1}L{s1+1.8} {y0+h+.2}H{f1}Z')); a.f(shl, R(f1, y0, s1 + .3, y0 + 1.7))
        a.f('#F0BE7C', P(f'M{f0} {y0}H{f1}V{y0+h+.2}H{f0-1.8}Z')); a.f(lip, R(f0 - .3, y0, f1, y0 + 1.7))
    # stair, widening towards us
    a.f(lit, 'M49.6 57H59.4L64 99H43Z')
    for i in range(12):
        y = 58.8 + i * 3.4; t = (y - 57) / 42
        a.f('#C9783F', R(51 - 5.4 * t, y, 58 + 4.6 * t, y + 1.1))
    a.f(lip, join('M49.6 57H51.2L45.6 99H43Z', 'M57.8 57H59.4L64 99H61.4Z'))
    # temple
    a.f(sh, R(63, 46.4, 70.4, 57.2)); a.f('#F0BE7C', R(49, 46.4, 63.2, 57.2)); a.f('#5C2150', join(R(53.4, 49.6, 58.6, 57), R(65.4, 49.6, 68, 57)))
    a.f(lip, R(47.4, 44, 63.2, 47.2)); a.f(shl, R(63, 44, 72, 47.2))
    # ground
    a.f('#F6B73C', hump([(-20, 97), (16, 99), (52, 97.4), (84, 99), (120, 96)], 160))
    a.f('#E5892B', hump([(-20, 110), (24, 107), (60, 111), (120, 105)], 160))
    # organ-pipe cactus on the right
    D, M, L = '#0F5F55', '#17826B', '#35AD7D'
    for x, y0, w in ((93, 74, 8), (84.4, 84, 7)):
        a.f(M, R(x - w/2, y0, x + w/2, 124, w/2)); a.f(D, both(R(x - w/2, y0, x + w/2, 124, w/2), R(x + w*.16, y0, x + w, 124)))
        a.f(L, R(x - w*.27, y0 + 3.4, x - w*.12, 122, .5))
        a.f('#FF3F78', O(x, y0 - .4, 1.9, 1.5))
    # agave, front left, breaking the edge
    def leaf(rot, ln, w, c1, c2, pop):
        q = f'M{-w*.5} 0C{-w*1.05} {-ln*.42} {-w*.34} {-ln*.8} 0 {-ln}C{w*.34} {-ln*.8} {w*1.05} {-ln*.42} {w*.5} 0Z'
        a.f(c1, xf(q, 20, 116, rot), pop); a.f(c2, xf(both(q, R(0, -ln - 1, 20, 1)), 20, 116, rot), pop)
    a.f(D, O(20, 114.6, 8, 3.4), True)
    for rot, ln, w in ((-74, 25, 6), (76, 27, 6), (-52, 30, 6.6), (54, 31, 6.6)): leaf(rot, ln, w, M, D, True)
    for rot, ln, w in ((-31, 34, 7), (33, 34, 7)): leaf(rot, ln, w, '#2FA08A', M, True)
    for rot, ln, w in ((-13, 35, 7), (14, 34, 7)): leaf(rot, ln, w, '#4DB898', '#1F8F78', True)
    leaf(1, 39, 7.4, '#8ADBB6', '#4DB898', True)
    a.f('#1F8F78', P('M14 113Q20 108.6 26 113L24 118.6Q20 119.6 16 118.6Z'), True)
    # cut-paper bunting, one letter to a sheet
    sag = lambda x: 9.4 + 6 * (1 - ((x - 50) / 50) ** 2)
    te, pl, cr, mg = ('#0F8F8C', CREAM), ('#5C2150', CREAM), (CREAM, '#D42F5B'), ('#C9265A', CREAM)
    cols = [pl, te, cr, pl, te, mg]
    fw, pitch = 14.8, 16.1
    for i, (ch, (c, ink)) in enumerate(zip('MEXICO', cols)):
        cx = 50 + (i - 2.5) * pitch; cy = sag(cx); ang = math.degrees(math.atan2(sag(cx + 1) - sag(cx - 1), 2)); w = fw / 2
        d = f'M{-w} 0H{w}V17.4' + ''.join(f'Q{w-fw/4*(j+.5)} 21.6 {w-fw/4*(j+1)} 17.4' for j in range(4)) + 'Z'
        holes = [poly((-w + fw/4*(j+.5), 15.4), (-w + fw/4*(j+.5) + 1, 16.6), (-w + fw/4*(j+.5), 17.8), (-w + fw/4*(j+.5) - 1, 16.6)) for j in range(4)]
        a.f(c, xf(minus(d, *holes), cx, cy, ang), True)
        g, gw = glyph(ch); k = 11 / 12; kx = min(k, 11.6 / gw)
        a.f(ink, xf(xf(g, -gw * kx / 2, 2.6, 0, kx, k), cx, cy, ang), True)
    a.s('#3E1238', f'M1 {sag(1)}Q50 {2*sag(50)-sag(1)} 99 {sag(99)}', 1.4, True)
    return a

# ---------------------------------------------------------------- Peru: a disc with a woven band
def peru():
    a = Art(O(50, 59, 50, 59))
    a.wash('#4CCFA0', '#EAF9DA', 4, 76)
    a.f('#FFCF4D', O(81, 34, 11))
    a.f('#8FD9C0', 'M-20 70L-2 54L10 60L30 50L50 66L62 56L78 66L90 55L120 72V120H-20Z')
    a.f('#FFFBF2', 'M90 55L98 59.6L94.4 60L90.6 63.6L87.4 60L84 60.4Z')
    # the steep peak: shaded rock, lit face, one middle plane
    a.f('#0B4F4A', 'M-20 96L-4 86C4 80 7 74 9 66L12.4 59C15 51 15 41 18.6 32L20.6 26C22.4 20 25.6 16.4 29 16.6L33.4 19.4C36.4 23 37.4 30 40 37L43.6 43C46 52 50 59 56 66L66 75L96 92V120H-20Z')
    a.f('#1B8A6B', 'M-20 96L-4 86C4 80 7 74 9 66L12.4 59C15 51 15 41 18.6 32L20.6 26C22.4 20 25.6 16.4 29 16.6L26.4 25L29.4 33L24.6 43L27.6 53L20 64L23 74L14 90Z')
    a.f('#126656', 'M29 16.6L33.4 19.4L32 28L35.4 36L32 46L36 56L31 66L36 76L30 92L14 90L23 74L20 64L27.6 53L24.6 43L29.4 33L26.4 25Z')
    # mist
    a.f('#EAF9DA', union(R(-20, 57, 17, 60.8, 1.9), R(-20, 60.6, 9, 64.4, 1.9), R(82, 50, 120, 53.4, 1.7)))
    # terraces, lit lip over dark wall
    for i in range(9):
        y = 69 + i * 5.4
        pts = lambda o: [(-20, y - 4 + o), (4, y + .4 + o), (26, y + 4 + o), (52, y + 5 + o), (84, y + 2 + o), (120, y - 5 + o)]
        a.f('#A6E36B' if i % 2 == 0 else '#6FCB5C', hump(pts(0), 140)); a.f('#2B8F52', hump(pts(2.9), 140))
    # roofless stone houses, coursed walls
    for x, y, k in ((37.4, 81, .9), (3.5, 79.6, .95), (18, 82.4, 1.12)):
        T = lambda p: xf(p, x, y, 0, k)
        a.f('#C39A68', T('M9 3V-7L11 -7.4L14.6 -7L20 -7.6V3Z')); a.f(CREAM, T('M0 3V-8L4.5 -15L9 -8V3Z'))
        a.f('#E3C79B', T(join(R(.8, -6, 2.6, -5), R(5.4, -9, 7.6, -8), R(6.6, -3, 8.4, -2), R(.6, -1, 2.2, 0), R(3.4, -11.4, 5, -10.4))))
        a.f('#A67D4F', T(join(R(10.6, -4.8, 13.4, -3.8), R(15.4, -4.8, 18.6, -3.8), R(12.6, -1.6, 16, -.6))))
        a.f('#5A4330', T('M3 3L3.4 -5.4H5.8L6.2 3Z'))
    # llama, facing left
    n0 = len(a.ops)
    W, S = '#FFFBF2', '#E3D2BB'
    a.f(W, 'M57 62C56 54 58 44 59 36C59.6 31 61 27 65 25.4C69 24.4 72 27 72.4 32C73 39 71 46 74 49.6C78 52 86 49.6 92 51.4C97.6 53 100 57.6 99.4 63C101 65 101 69 98.6 71C98 74 97 78 96 81H60C58.4 75 57.4 69 57 62Z', True)
    a.f(W, 'M64.6 25.6C58 24.4 51.6 28 50.4 31.6C49.8 34 51.4 35.8 54.4 36.2C58 36.6 60 38 62 38L70 32Z', True)
    a.f(W, join('M63 27C61 21.6 61.6 16.6 63.6 13.6C66.6 16.6 67.4 22 66.8 26Z', 'M67.4 27C67.4 21.4 69 17 71.6 14.6C73.6 18.6 73 24 71 28Z'), True)
    a.f('#F2A7A0', join('M64 24.6C63 21.4 63.2 18.8 64 16.8C65.4 19 65.8 22 65.6 24.6Z'), True)
    a.f('#2B2140', join(O(59.6, 29.8, 1.25), 'M50.3 31.6C51 30 52.4 29.4 53.4 30C53.6 31.4 52.2 32.6 50.3 32.8Z'), True)
    a.s('#2B2140', 'M51.4 34.4Q54 34.8 56 33.6', .7, True)
    a.f(S, 'M72.4 32C73 39 71 46 74 49.6L75.4 50.4C72.6 50.6 69.6 47 69 43C68.6 39 70.6 36 69.6 30Z', True)
    # topknot, collar with bells, saddle blanket
    a.f(W, 'M61.6 26.4C61.4 22.6 63.6 20.8 65.6 21.8C67 20 70 20.6 70.4 23C72.6 23.6 73 26.6 71.4 28Z', True)
    a.f('#E8364F', 'M58.6 41.4Q64.6 45 71.6 42.2L71.4 45.6Q64.6 48.4 58.2 44.8Z', True)
    for i, x in enumerate((60, 63.4, 66.8, 70)): a.f('#FFB52E', O(x, 47.6 + (.7 if i in (1, 2) else 0), 1.25), True)
    bl = P('M75 49.4C80 50.4 85 49.6 90.4 51L92.4 72H75.4Z')
    a.f('#E8364F', bl); a.f('#FFB52E', both(bl, join(R(70, 55, 96, 57), R(70, 66.4, 96, 68.4))))
    a.f('#2B2A6B', both(bl, join(*[poly((78.8 + j * 4.9, 58.3), (81 + j * 4.9, 61.7), (78.8 + j * 4.9, 65.1), (76.6 + j * 4.9, 61.7)) for j in range(3)])))
    for n in range(n0, len(a.ops)):
        p, c, sh, pop = a.ops[n]; a.ops[n] = (xf(p, 70.4 - 75 * 1.05, 86 - 71 * 1.05, 0, 1.05), c, sh, False)
    # the woven band
    x0, x1, y0, y1 = -3, 103, 82, 106; red, navy, gold = '#D92B48', '#2B2A6B', '#FFB52E'
    for i in range(8):
        yy = y0 + .8 + i * 2.95
        for s, x in ((-1, x0), (1, x1)): a.f(gold if i % 2 else red, R(min(x, x + s * 4.6), yy, max(x, x + s * 4.6), yy + 1.8, .9), True)
    a.f(red, R(x0, y0, x1, y1), True)
    for y in (y0, y1 - 3.8): a.f(navy, R(x0, y, x1, y + 3.8), True)
    u = .95
    for k in range(19):
        x = x0 + 2.2 + k * 5.65
        for yb in (y0 + .5, y1 - 3.3): a.f(gold, join(R(x - u*.5, yb, x + u*.5, yb + 2.8), R(x - u*1.5, yb + .93, x + u*1.5, yb + 1.87)), True)
    a.f(CREAM, woven('PERU', 50, 87, 2), True)
    for cx in (9.5, 90.5):
        for r, c in ((3, gold), (2, navy), (1, gold)):
            q = join(*[R(cx - 1.55 * (r - abs(j)) - .78, 94 + j * 1.55 - .78, cx + 1.55 * (r - abs(j)) + .78, 94 + j * 1.55 + .79) for j in range(-r, r + 1)])
            a.f(c, q, True)
    return a

MAKE = dict(japan=japan, mexico=mexico, peru=peru)

@functools.lru_cache(maxsize=None)
def _built(country):
    a = MAKE[country](); body = a.shape
    for p, c, s, pop in a.ops:
        if pop: body = union(body, p)
    white = union(body, line(body, 2 * BORDER))
    # close pinholes and soften inside corners, as a cutter would
    r = 2.2; fat = union(white, line(white, 2 * r)); white = union(white, minus(fat, line(fat, 2 * r)))
    b = white.computeTightBounds()
    keep = skia.Path()                                     # drop any holes left inside the outline
    m = skia.PathMeasure(white, True)
    while True:
        q = skia.Path()
        if m.getSegment(0, m.getLength(), q, True): q.close(); keep = union(keep, q)
        if not m.nextContour(): break
    return a, body, keep, b

def height(country, size):
    b = _built(country)[3]; return size * b.height() / b.width()

def draw(canvas, country, cx, cy, size):
    """One country sticker centred at (cx, cy); size is its width in pt, white edge included."""
    a, body, white, b = _built(country); k = size / b.width(); n = canvas.save()
    canvas.translate(cx, cy); canvas.scale(k, k); canvas.translate(-b.centerX(), -b.centerY())
    _shadow(canvas, white, 104)
    canvas.drawPath(white, skia.Paint(AntiAlias=True, Color=0xFFFFFFFF))
    canvas.drawPath(white, skia.Paint(AntiAlias=True, Color=col('#1B2638', .12), Style=skia.Paint.kStroke_Style, StrokeWidth=.35))
    for p, c, sh, pop in a.ops:
        canvas.save()
        if not pop: canvas.clipPath(a.shape, doAntiAlias=True)
        pt = skia.Paint(AntiAlias=True, Color=c)
        if sh: pt.setShader(sh); pt.setColor(0xFFFFFFFF)
        canvas.drawPath(p, pt); canvas.restore()
    canvas.restoreToCount(n)

def _canvas(w, h):
    s = skia.Surface(w, h); s.getCanvas().clear(col('#F6F1E7')); return s

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    s = _canvas(1206, 540); c = s.getCanvas(); c.scale(3, 3)
    for name, x in (('japan', 70), ('mexico', 201), ('peru', 332)):
        size = min(114, 114 * 150 / height(name, 114)); draw(c, name, x, 90, size); print(name, round(size, 1), round(height(name, size), 1))
    s.makeImageSnapshot().save(f'{OUT}/style-a.png', skia.kPNG)
    s = _canvas(900, 900); c = s.getCanvas(); c.scale(3, 3); draw(c, 'japan', 150, 148, 266 * 114 / height('japan', 114))
    s.makeImageSnapshot().save(f'{OUT}/style-a-japan.png', skia.kPNG)
    if len(sys.argv) > 1:                                  # proof: the other two, large, to a path of your choosing
        s = _canvas(1800, 900); c = s.getCanvas(); c.scale(3, 3); draw(c, 'mexico', 150, 148, 220); draw(c, 'peru', 450, 148, 235)
        s.makeImageSnapshot().save(sys.argv[1], skia.kPNG)

"""Places idea: The big index. Every city as large coloured type, A to Z, under giant letters, with search and continent filters.
python3 /home/user/v2/screens9/c_places_3.py [out.png]"""
from c_places_common import *
import unicodedata

plain = lambda t: ''.join(k for k in unicodedata.normalize('NFD', t) if unicodedata.category(k) != 'Mn')
SIZE, PITCH, LX, TX, RIGHT = 23, 37, 16, 76, 372       # type size; line pitch; letter column; words from here to here


def entries():
    """[(sort name, name, continent, iso if it is a country)]"""
    E = [(plain(c['name']), c['name'], CONT[c['country']], None) for c in cities()] + [(plain(n), n, CONT[i], i) for i, n in NAME.items()]
    return sorted(E, key=lambda e: e[0].lower())


def search(s, y=110):
    s.c.drawPath(capsule(M, y, 370, 44), paint(0xFF24262C)); s.changed(); g = T.rgba(WHITE, .74)
    icon(s, 'magnifying-glass', M + 23, y + 22, 18, g); text(s, 'Find a city or country', M + 41, y + 28, size=17, color=g)


def chips(s, y=166, h=36):
    n = {}
    for c in cities(): n[CONT[c['country']]] = n.get(CONT[c['country']], 0) + 1
    x = M
    for q in ('NA', 'EU', 'SA', 'AF', 'AS'):
        t = CNAME[q]; st = dict(size=15, weight='semibold'); w = measure(t, **st) + 26 + 7 + measure(str(n[q]), **st)
        s.c.drawPath(capsule(x, y, w, h), paint(COL[q])); text(s, t, x + 13, y + 23.6, color=INK, **st)
        text(s, str(n[q]), x + w - 13, y + 23.6, size=15, weight='medium', color=INK, align='right'); x += w + 8
        if x > 402: break
    s.changed()


def rail(s, letters, now='A', y0=226, y1=776):
    """The letters you have been to, and only those: drag to jump."""
    p = (y1 - y0) / (len(letters) - 1)
    for i, l in enumerate(letters):
        text(s, l, 388, y0 + i * p + 4.4, size=12.5, weight='bold' if l == now else 'semibold', color=WHITE if l == now else SOFT, align='center')
    s.changed()


def main(out=OUT + '03-big-index.png'):
    s = Screen(bg=GROUND); E = entries(); y = 222; f = font(SIZE, 100, 700); G = {}
    for e in E: G.setdefault(e[0][0].upper(), []).append(e)
    for l, L in G.items():
        if y > 860: break
        big(s, l, LX, y + 62 * CAP + 4, 62, WHITE, 100); x, line = TX, 0; base = lambda: y + 4 + SIZE * CAP + line * PITCH
        for _, name, q, iso in L:
            b = ink_bounds(name, f); w = b.width(); wide = w + (46 if iso else 0)
            if x + wide > RIGHT: x = TX; line += 1
            if iso: pass
            s.c.drawString(name, x - b.left(), base(), f, paint(COL[q]))
            if iso: sticker(s, iso, x + w + 24, base() - SIZE * CAP / 2 - .5, 37, tilt=-4)
            x += wide + 17
        y += max(2, line + 1) * PITCH + 20
    big(s, 'Places', M, 82 + 34 * CAP / 2, 34)
    search(s); chips(s); s.changed(); print(''.join(G)); chrome(s); rail(s, list(G)); print(s.save(out))


if __name__ == '__main__': main(*sys.argv[1:])

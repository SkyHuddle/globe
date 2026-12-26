"""The whole app on one board, from the pictures as they are now. Safe to run at any time: it only reads finished PNGs, renders no globe, and a new or
missing screen simply appears or drops out.   python3 /home/user/v2/screens9/q_app_board.py
Reads /mnt/project-files/mockups/v9/<folder>/*.png, writes /mnt/project-files/mockups/v9/00-whole-app.png. Left out: tests/, and in every folder its own
board (00-…-board, 00-…-row) and its tests of a ground colour (…-test, …-tests)."""
import fnmatch, os, re, time
from PIL import Image, ImageDraw, ImageFont
D = '/mnt/project-files/mockups/v9/'; OUT = D + '00-whole-app.png'; F = '/home/user/v2/fonts/static/MonaSans-'
# heading, then (folder, which files); '!' in front takes files out again
GROUPS = [
    ('First launch', [('first-launch', '*')]),
    ('Map', [('map-tab', '*', '!03*')]),
    ('Add a place and Pull a pin', [('map-tab', '03*'), ('pull-a-pin', '*')]),
    ('Places', [('places-tab', '*')]),
    ('Passport', [('passport', '*')]),
    ('Stick it in yourself', [('stick-it-in', '*')]),
    ('A photo behind each sticker', [('sticker-photo', '*')]),
    ('Year wheel', [('year-wheel', '*')]),
    ('Photos', [('photos', '*', '!09-*'), ('photos', '09-*')]),
    ('Share', [('share', '*')]),
    ('Settings and large text', [('settings', '*'), ('large-text', '*')]),
    ('Price (a proposal)', [('price', '*')]),
    ('Widgets', [('widgets', '*')]),
    ('App Store pictures', [('app-store', '*')])]
# Labels come from the file names; only these need another word (an apostrophe, or a name that says too little)
SAY = {'first-launch/01-wheres-home': 'Where’s home?', 'first-launch/09-country-with-no-cities': 'A country with no cities', 'map-tab/03-add': 'Add a place',
       'share/story-first-week': 'For a story: three countries', 'sticker-photo/04b-japan': 'The same, for Japan', 'sticker-photo/08b-share-both-story': 'Share both, for a story', 'sticker-photo/07-wall-hint': 'The wall, when five have a photo',
       'price/04-in-settings': 'In settings, after buying', 'price/04b-in-settings-before': 'In settings, before',
       'share/picture-first-week': 'Picture: three countries', 'year-wheel/07b-share-first-week': 'Share, three countries', 'year-wheel/09-clip': 'Clip: a later idea',
       'photos/09a-wall-before': 'Choice: the wall before', 'photos/09-wall-with-photos': 'Choice: ticked by photos',
       'app-store/01-everywhere-youve-been': 'Everywhere you’ve been', 'large-text/01-map-large': 'Map, large text', 'large-text/02-places-large': 'Places, large text'}
SKIP = ('00-*-board.png', '00-*-row.png', '*-test.png', '*-tests.png')
W, H, G, M, BETWEEN, FULL = 300, 652, 44, 90, 116, 5820          # a phone; the air beside it; the margin; the air between two groups on one line; a line's width
HEAD, FOOT, LINE = 84, 92, 64                                   # heading above the pictures, label under them, air below
BG, WHITE, GREY, EDGE = (24, 24, 28), (245, 245, 247), (184, 184, 192), (70, 70, 78)
f_title, f_sub, f_head, f_num, f_lab = (ImageFont.truetype(F + n + '.ttf', z) for n, z in (('SemiExpanded-Bold', 108), ('Normal-Medium', 40), ('SemiExpanded-Bold', 48), ('SemiExpanded-Bold', 23), ('Normal-Medium', 23)))


def load(p):
    """A picture may be in the middle of being written by someone else: wait a moment and try again."""
    for i in range(5):
        try:
            with Image.open(p) as im: return im.convert('RGB')
        except (OSError, SyntaxError) as e: err = e; time.sleep(2)
    print('left out, could not be read:', p, err); return None


def files(parts):
    for folder, *rules in parts:
        d = D + folder
        if not os.path.isdir(d): print('no folder', d); continue
        for n in sorted(os.listdir(d)):
            if not n.endswith('.png') or n.startswith('.') or any(fnmatch.fnmatch(n, k) for k in SKIP): continue
            if any(fnmatch.fnmatch(n, r[1:]) for r in rules if r[0] == '!') or not any(fnmatch.fnmatch(n, r) for r in rules if r[0] != '!'): continue
            yield folder + '/' + n[:-4]


def label(key):
    """'pull-a-pin/02b-turn-the-globe' -> ('2b', 'Turn the globe')"""
    m = re.match(r'(\d+)([a-z]?)-(.+)', key.split('/')[1]); num, words = (m[1].lstrip('0') + m[2], m[3]) if m else ('', key.split('/')[1])
    if words.startswith('picture-'): words = 'picture: ' + words[8:]
    if words.startswith('story-'): words = 'for a story: ' + words[6:]
    words = SAY.get(key) or words.replace('-', ' ').replace('us states', 'US states').replace('united states', 'United States').replace('canada', 'Canada').replace('australia', 'Australia')
    return num, words[0].upper() + words[1:]


def wrap(d, words, first):
    """At most two lines, W wide; the first one starts after the number."""
    out, cur = [], ''
    for w in words.split():
        t = (cur + ' ' + w).strip(); room = W + 6 - (0 if out else first)
        if cur and d.textlength(t, f_lab) > room: out.append(cur); cur = w
        else: cur = t
    out.append(cur)
    if len(out) > 2: print('label too long:', words)
    return out[:2]


def tile(key):
    """The picture at board size: W wide, or for a wide one as many places as it needs."""
    im = load(D + key + '.png')
    if im is None: return None
    if im.width < im.height * .8: w = W; h = min(H, round(W * im.height / im.width))
    else: n = max(2, round((H * im.width / im.height + G) / (W + G))); w = n * W + (n - 1) * G; h = round(w * im.height / im.width); w, h = (round(H * w / h), H) if h > H else (w, h)
    r = 41 if im.size == (1206, 2622) else 14
    m = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), r * 3, fill=255); return key, im.resize((w, h), Image.LANCZOS), m.resize((w, h), Image.LANCZOS), r


def main():
    lines, x = [[]], 0
    for head, parts in GROUPS:
        T = [t for t in map(tile, files(parts)) if t]
        if not T: print('empty group:', head); continue
        rows, cur, w = [], [], 0
        for t in T:                                              # a group longer than a line goes on in the next one
            if cur and w + G + t[1].width > FULL: rows.append((cur, w)); cur, w = [], 0
            w += (G if cur else 0) + t[1].width; cur.append(t)
        rows.append((cur, w))
        for i, (cur, w) in enumerate(rows):
            if lines[-1] and (i or x + BETWEEN + w > FULL): lines.append([]); x = 0
            if lines[-1]: x += BETWEEN
            lines[-1].append((x, head if not i else head + ', continued', cur)); x += w
        print(f'{head}: {len(T)}')
    lines = [l for l in lines if l]; wide = max(x + sum(t[1].width for t in c) + G * (len(c) - 1) for l in lines for x, _, c in l); top = 296
    b = Image.new('RGB', (wide + 2 * M, top + len(lines) * (HEAD + H + FOOT + LINE) + 20), BG); d = ImageDraw.Draw(b)
    d.text((M, 150), 'The whole app', font=f_title, fill=WHITE, anchor='ls'); d.text((M + 4, 216), 'Everything here is sample data: the names, dates, numbers, photos and places.', font=f_sub, fill=GREY, anchor='ls')
    for i, l in enumerate(lines):
        y = top + i * (HEAD + H + FOOT + LINE)
        for x0, head, cur in l:
            x = M + x0; d.text((x, y + 46), head, font=f_head, fill=WHITE, anchor='ls')
            for key, im, m, r in cur:
                t = y + HEAD; b.paste(im, (x, t), m); d.rounded_rectangle((x - 1, t - 1, x + im.width, t + im.height), r + 1, outline=EDGE, width=1)
                num, words = label(key); n = d.textlength(num + '  ', f_num) if num else 0; ly = t + im.height + 36; d.text((x + 4, ly), num, font=f_num, fill=WHITE, anchor='ls')
                for j, part in enumerate(wrap(d, words, n)): d.text((x + 4 + (0 if j else n), ly + j * 30), part, font=f_lab, fill=GREY, anchor='ls')
                x += im.width + G
    tmp = OUT + '.part'; b.save(tmp, 'PNG', optimize=False); os.replace(tmp, OUT); print(OUT, b.size, sum(len(c) for l in lines for _, _, c in l), 'pictures', round(os.path.getsize(OUT) / 1e6, 1), 'MB')


if __name__ == '__main__': main()

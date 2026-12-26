"""Boards. python3 q_places_board.py"""
from PIL import Image, ImageDraw, ImageFont
F = '/usr/share/fonts/opentype/inter/'


def board(out, D, S, cols=None, w=402, m=56, g=34, bg='#1C1C1E'):
    """Screens side by side, rows if there are many, a short label under each; at most 3000 wide."""
    cols = cols or len(S); w = min(w, (3000 - 2 * m - (cols - 1) * g) // cols); h = round(w * 2622 / 1206); rows = -(-len(S) // cols); lab = max(104, round(w * .19))
    B = Image.new('RGB', (2 * m + cols * w + (cols - 1) * g, m + rows * (h + lab) + 10), bg); d = ImageDraw.Draw(B)
    A, C = ImageFont.truetype(F + 'InterDisplay-SemiBold.otf', max(21, round(w * .058))), ImageFont.truetype(F + 'Inter-Regular.otf', max(16, round(w * .040)))
    k = Image.new('L', (w * 3, h * 3), 0); ImageDraw.Draw(k).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), round(w * .13) * 3, fill=255); k = k.resize((w, h), Image.LANCZOS)
    for i, (f, t, u) in enumerate(S):
        x, y = m + (i % cols) * (w + g), m + (i // cols) * (h + lab); B.paste(Image.open(D + f + '.png').convert('RGB').resize((w, h), Image.LANCZOS), (x, y), k)
        d.text((x + 4, y + h + 16), t, font=A, fill='#F4F4F2'); d.text((x + 4, y + h + 18 + A.size * 1.35), u, font=C, fill='#A2A2A8'); n = d.textlength(u, font=C)
        if n > w: print('LABEL TOO LONG', t, n, w)
    B.save(D + out, optimize=True); print(D + out, B.size)


if __name__ == '__main__':
    board('00-places-tab-board.png', '/mnt/project-files/mockups/v9/places-tab/', [
        ('01-list', '1  The list', 'No arrows. The whole tile opens'), ('02-canada', '2  Canada, opened', 'Provinces fill in from your cities'), ('03-australia', '3  Australia, opened', 'No date yet, so last; one state, unfolded'),
        ('04-province', '4  A province, unfolded', 'Ontario, its cities and a close map'), ('05-country-open', '5  A country without regions', 'The one arrow is here, and it closes'), ('06-united-states', '6  The United States', 'The same pattern as Canada'),
        ('07-search', '7  Searching', 'A country as a tile, cities as rows'), ('08-by-continent', '8  By continent', 'Each name in its land’s colour'),
        ('09-country-menu', '9  The “…” menu', 'Remove country: last, apart, in red'), ('10-order-menu', '10  The order menu', 'Three orders'), ('11-no-date-yet', '11  The first week', 'Countries still without a date'), ('12-one-country', '12  One country, one city', 'The same card, one invitation'),
        ('13-remove-a-place', '13  Swipe a city left', 'The row slides: change the date, or remove'), ('13b-removed', '13b  Removed', 'Undo, and the country stays'), ('14-place-sheet', '14  Tap a city', 'Every visit is a pill, and one adds another')], cols=5, w=550)

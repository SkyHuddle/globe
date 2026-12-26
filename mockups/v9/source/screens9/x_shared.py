"""Four shared pieces, one agreed way each. Import, never edit:   from x_shared import *      (AFTER your other imports; it brings u_kit with it)

date_sheet(s, place, top=None, year=None, month=None, color=None) -> (x, y, w, h)
    The one date sheet: "When were you / in <place>?". Year first; months appear only once a year is picked.
    RECTANGLE   x 8 to 394 (w 386). It always ENDS at y 849, clear of the home indicator, and grows upward when the months appear:
                year=None   top 566, height 283        nothing chosen, Save grey (not live), no months yet
                year=2026   top 379, height 470        "Just the year" is chosen until a month is; Save live
                So frame your globe or list for the space above y 379 (y 566 as it opens). top= moves the whole sheet; leave it None.
    INSIDE      words, chips and buttons run x 32 to 370. Title: two lines, headline 26, baselines top + 44 and top + 75.
    CHIPS       five columns, 62.8 wide, 44 high, 6 apart. Years from top + 95. "Month, if you know it" at top + 218; months from top + 232.
    BUTTONS     y 775 to 825 in BOTH states, so they never jump: "Not now" x 32 to 156 (quiet), "Save" x 164 to 370 (white once a year is picked).
    place       a city or a country: 'Sydney', 'Costa Rica', 'United Kingdom' ("the" is added by itself for the countries that need it).
    year        any number. 2026 to 2018 are on the first page; "Earlier" turns to 2017 to 2010, and so on, with "Later" to come back.
    month       'Jan' ... 'Dec' or 1 ... 12. Tapping the lit month again goes back to "Just the year".
    color       the chosen chips' colour. Left None it is the place's continent colour, looked up from the sample data (white if unknown).
    It draws no dimming of what is behind, no status bar and no home indicator. Do not draw the tab bar or the plus under it.

search_field(s, x, y, w, text=None, placeholder='Search', active=False, *, ghost='', icon_name='magnifying-glass') -> (x, y, w, 44)
    The one search field: 44 high, radius 22 (a full capsule), solid: dark grey on near-black, navy where the page or sheet it lies on is navy.
    y is its TOP. Icon centre x + 24, words from x + 44, baseline y + 28.1 (body 17 medium). Clear button centre x + w - 22 (44 touch area).
    active=True adds the white line, the white caret and, when there is text, the clear x. active=True with no text: the caret, then the placeholder.
    ghost       the grey rest of a word the field is completing: text='Chi', ghost='cago'.
    In the result rows under it: the matching letters in bold white, the rest of the name in medium.

person_button(s, cx=364, cy=84) -> (x, y, 44, 44)
    The small round name-and-settings button, 44 glass, a person inside. (364, 84) is the top right corner: right edge on the 16 margin, y 62 to 106.

keyboard(s, y=576, ret='search')
    The one keyboard, letters centred on the screen. ret='go' on Where's home. It takes the place of b_country_stack_4.keyboard and w_places_list_common.keyboard.

Proof: python3 x_shared.py  ->  /home/user/v2/out/v9/ukit/00-shared-pieces.png
"""
from u_kit import *

_THE = {'United States', 'United Kingdom', 'Bahamas', 'Netherlands', 'Philippines', 'Maldives', 'Czech Republic', 'Dominican Republic', 'United Arab Emirates'}
_MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
_L, _R, _GAP = 32, 370, 6
_CW = (_R - _L - 4 * _GAP) / 5
_FIELD = 0xFF2B2D33


def _place_color(place):
    try:
        from scenes import globe4b as G
        iso = dict(Sydney='AUS', Australia='AUS').get(place) or next((c['country'] for c in cities() if c['name'] == place), None)
        if not iso:
            iso = next((k for k, *r in COUNTRIES if place in r), None)
        return COL[G.CONT[iso]] if iso in G.CONT else WHITE
    except Exception: return WHITE


def _chip(s, words, x, y, w, on=False, col=WHITE):
    s.c.drawPath(capsule(x, y, w, 44), paint(col) if on else paint(WHITE, .11)); s.changed()
    b = y + 27.4; st = dict(TYPE['caption'], **(dict(width='semiexpanded', weight='bold', tracking_em=-.006) if on else {}))
    text(s, words, x + w / 2, b, color=INK if on else WHITE, align='center', **st); s.changed()      # ordinary figures: a chip is not a column


def date_sheet(s, place, top=None, year=None, month=None, color=None):
    h = 283 if year is None else 470; top = 849 - h if top is None else top; x, w = 8, 386
    if color is None: color = _place_color(place)
    if isinstance(month, int): month = _MONTHS[month - 1]
    box = nav._sdf; glass(s, x, top, w, h, RADIUS.sheet, sdf=lambda X, Y, W, H, rt, rb: box(X, Y, W, H, RADIUS.sheet, RADIUS.sheet_bottom))
    who = f"in {'the ' if place in _THE else ''}{place}?"
    if wide(who, 'headline') > _R - _L: print(f'   DATE SHEET: "{who}" is too long for one line')
    put(s, 'When were you', _L, top + 44, 'headline'); put(s, who, _L, top + 75, 'headline', max_w=_R - _L)
    page = 0 if year is None or year >= 2018 else (2017 - year) // 8 + 1
    if page == 0: items = [str(v) for v in range(2026, 2017, -1)] + ['Earlier']
    else: a = 2017 - 8 * (page - 1); items = ['Later'] + [str(v) for v in range(a, a - 8, -1)] + ['Earlier']
    y = top + 95; at_ = lambda k: (_L + (_CW + _GAP) * (k % 5), (44 + _GAP) * (k // 5))
    for i, t in enumerate(items): dx, dy = at_(i); _chip(s, t, dx, y + dy, _CW, t == str(year), color)
    by = top + h - 24 - 50
    if year is not None:
        put(s, 'Month, if you know it', _L, top + 218, 'caption', TEXT_2); y = top + 232
        _chip(s, 'Just the year', _L, y, 3 * _CW + 2 * _GAP, not month, color)
        for i, t in enumerate(_MONTHS): dx, dy = at_(i + 3); _chip(s, t, dx, y + dy, _CW, t == month, color)
    quiet_button(s, 'Not now', _L, by, 124)
    if year is not None: primary_button(s, 'Save', _L + 132, by, _R - _L - 132)
    else:
        s.c.drawPath(capsule(_L + 132, by, _R - _L - 132, 50), paint(WHITE, .10)); s.changed(); put(s, 'Save', (_L + 132 + _R) / 2, by + 31.1, 'body', T.rgba(WHITE, .42), 'center', strong=True)
    return x, top, w, h


def search_field(s, x, y, w, text=None, placeholder='Search', active=False, *, ghost='', icon_name='magnifying-glass'):
    import q_kit_glass as G
    p = G.page_tone(s, x, y, w, 44, 8); k = min(1., max(0., (float(p[2] - p[0]) - .06) / .10)); a = G.body_of(p, .05); field = T.mix(_FIELD, 0xFF000000 | int(a[0] * 255) << 16 | int(a[1] * 255) << 8 | int(a[2] * 255), k)      # on a navy page or sheet: navy, a step lighter
    c = s.c; c.drawPath(capsule(x, y, w, 44), paint(field))
    if active: c.drawPath(capsule(x + .75, y + .75, w - 1.5, 42.5), paint(WHITE, .92, stroke=1.5))
    else: c.drawPath(capsule(x + .5, y + .5, w - 1, 43), paint(WHITE, .10, stroke=1))
    s.changed(); icon(s, icon_name, x + 24, y + 22, 19, WHITE if active or text else TEXT_2, weight='fill' if icon_name == 'house' else 'bold'); s.changed()
    tx, b, end = x + 44, y + 28.1, x + w - (44 if text else 18); n = 0
    if text: n = put(s, text, tx, b, 'body', max_w=end - tx)
    if active: c.drawPath(capsule(tx + n + (0 if n else -1), y + 11.5, 2.2, 21), paint(WHITE)); s.changed()
    if text and ghost: put(s, ghost, tx + n + 3.3, b, 'body', TEXT_2)
    if not text: put(s, placeholder, tx + (5 if active else 0), b, 'body', TEXT_2, max_w=end - tx)
    if text and active:
        cx, cy = x + w - 22, y + 22; c.drawCircle(cx, cy, 9.5, paint(0xFFC9CACE)); q = paint(field, stroke=2.1)
        c.drawLine(cx - 3.3, cy - 3.3, cx + 3.3, cy + 3.3, q); c.drawLine(cx - 3.3, cy + 3.3, cx + 3.3, cy - 3.3, q); s.changed()
    return x, y, w, 44


def keyboard(s, y=576, ret='search'):
    """The one keyboard. Ten keys fill the first row from margin to margin (4), so the pitch is 40.04; the second and third rows stand in the middle of it, the
    third with the same air to shift as to delete. ret: the word on the light key."""
    A, B, KB = 0xFF6B6D73, 0xFF46484E, 0xFF2A2B2F; c = s.c; c.drawPath(rrect(0, y, 402, 874 - y + 30, (26, 26, 0, 0)), paint(KB)); y += 11
    def key(x, w, t=None, ic=None, col=A, size=23, ink=WHITE):
        c.drawPath(rrect(x, y + 1.2, w, 43, 8), paint(T.BLACK, .45)); c.drawPath(rrect(x, y, w, 43, 8), paint(col))
        if t: text(s, t, x + w / 2, y + (29.5 if size > 18 else 27.5), size=size, align='center', color=ink)
        if ic: icon(s, ic, x + w / 2, y + 21.5, 22, WHITE, weight='regular')
    kw = 33.6; pitch = (402 - 2 * 4 - kw) / 9
    def row(letters):
        x0 = 201 - (pitch * (len(letters) - 1) + kw) / 2
        for i, ch in enumerate(letters): key(x0 + i * pitch, kw, ch)
    row('qwertyuiop'); y += 53; row('asdfghjkl'); y += 53
    key(4, 44, ic='arrow-fat-up', col=B); row('zxcvbnm'); key(354, 44, ic='backspace', col=B); y += 53
    key(4, 92, '123', col=B, size=17); key(102, 198, 'space', size=17); key(306, 92, ret, col=0xFFF4F4F6, size=17, ink=INK)
    icon(s, 'smiley', 38, 830, 27, 0xFFD5D7DB, weight='regular'); icon(s, 'microphone', 364, 830, 26, 0xFFD5D7DB, weight='regular'); s.changed()


def person_button(s, cx=364, cy=84):
    glass(s, cx - 22, cy - 22, 44, 44); icon(s, 'user', cx, cy, 21, WHITE, weight='fill'); s.changed(); return cx - 22, cy - 22, 44, 44


def _proof():
    S = Screen(1290, 910, 2, bg=GROUND); q = lambda t, x, y: put(S, t, x, y, 'caption', TEXT_2)
    for i, (t, a) in enumerate((('As it opens', ('Sydney', None, None, None)), ('A year is picked', ('Costa Rica', None, 2025, None)), ('A month too', ('United Kingdom', None, 2014, 'Jul')))):
        p = Screen(402, 874, 2); p.c.clear(0xFF14406F); p.changed(); date_sheet(p, *a); S.blit(p.snapshot()[330 * 2:, :, :3], 14 + i * 430, 60); S.changed(); q(t, 22 + i * 430, 40)
    for i, k in enumerate((dict(placeholder='Search your places'), dict(placeholder='City or country', active=True), dict(text='Lis', active=True), dict(text='Chi', ghost='cago', active=True, icon_name='house'))):
        search_field(S, 22 + i * 286, 700, 270, **k); q(('Empty', 'Focused', 'With text', 'Completing a word')[i], 22 + i * 286, 684)
    q('Person button', 1170, 684); person_button(S, 1192, 722)
    glass(S, 22, 780, 370, 100, RADIUS.sheet); search_field(S, 38, 808, 338, 'Lis', active=True); search_field(S, 420, 808, 370, 'Portugal'); q('On glass, and with text but not focused', 812, 836)
    print(S.save('/home/user/v2/out/v9/ukit/00-shared-pieces.png'))


if __name__ == '__main__': _proof()

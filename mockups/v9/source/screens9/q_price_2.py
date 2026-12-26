"""02 The price page. It rises over whatever you reached for. Free first, on the passport's own paper; then four extras, one payment."""
from q_price_common import *
TOP_ = 58


def free_card(s, y, h):
    c = s.c; p = rrect(MARGIN, y, CONTENT_W, h, RADIUS.card); drop_shadow(c, p, 6, 12, .35); c.drawPath(p, paint(PAPER)); s.changed()
    for i, t_ in enumerate(('Countries, states, regions, cities', 'Your passport and every sticker', 'iCloud sync and Save a copy')):
        m = y + h / 2 + (i - 1) * 30; c.drawCircle(INSET + 10, m, 10, paint(INK)); s.changed(); icon(s, 'check', INSET + 10, m, 11.5, PAPER, weight='bold'); s.changed(); w = put(s, t_, INSET + 30, m + 5.4, 'caption', INK); print('   free line ends', round(INSET + 30 + w))
    for k, x, yy, w, t in (('japan', 335, y + h / 2, 78, 6),): Q.stick(c, k, x, yy, w, t, 3, shade=0xFF2A1F08); s.changed()


if __name__ == '__main__':
    a = Image.open(OUT_P + '01-reaching-for-an-extra.png').convert('RGBA') if os.path.exists(OUT_P + '01-reaching-for-an-extra.png') else Image.open(V8_ + 'share/01-share-from-passport.png').convert('RGBA')
    s = Screen(); c = s.c; s.blit(np.asarray(a).copy(), 0, 0); s.changed(); c.drawRect(skia.Rect.MakeWH(402, 874), paint(*NAVY_VEIL)); s.changed()
    p = rrect(0, TOP_, 402, 900, (RADIUS.sheet, RADIUS.sheet, 0, 0)); shadow(s, p, dy=-6, blur=20, alpha=.5); sheet_ground(s, TOP_); c.drawPath(capsule(201 - 18, TOP_ + 7, 36, 5), paint(WHITE, .3)); s.changed()
    put(s, 'Your passport is free', MARGIN, 111, 'title'); print('title', wide('Your passport is free', 'title')); put(s, 'It always will be', MARGIN, 134, 'caption', TEXT_2)
    free_card(s, 150, 116)
    put(s, NAME, MARGIN, 309, 'headline'); put(s, 'Four extras, one payment', MARGIN, 331, 'caption', TEXT_2)
    y, h, g = 347, 190, 8; w = (CONTENT_W - g) / 2
    for i, e in enumerate(EXTRAS): tile(s, MARGIN + (i % 2) * (w + g), y + (i // 2) * (h + g), w, h, *e)
    b = 751; quiet_button(s, 'Not now', MARGIN, b, 124); primary_button(s, f'Unlock for {PRICE}', MARGIN + 132, b, CONTENT_W - 132)
    put(s, 'Restore purchase', 201, 831, 'caption', TEXT_2, 'center'); status_bar(s); home_indicator(s); print(s.save(OUT_P + '02-price.png'))

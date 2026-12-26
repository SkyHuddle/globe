"""The six store pictures side by side as a store page shows them: today's row above, the proposed one below."""
from p_store_lib import *
from PIL import ImageDraw
F = ['01-everywhere-youve-been', '02-every-country-is-a-sticker', '03-stick-it-in-yourself', '04-drop-a-pin', '05-all-50-states', '06-watch-your-years']; NEW = {0: 'after-store-1.png', 1: 'after-store-2.png', 4: 'after-store-5.png'}
W, H, G, B = 480, round(480 * 2796 / 1290), 60, 24; S = Image.new('RGB', (6 * W + 5 * B + 2 * G, 2 * (H + 124) + 40 + G), (11, 12, 14)); m = Image.new('L', (W * 4, H * 4)); ImageDraw.Draw(m).rounded_rectangle((0, 0, W * 4 - 1, H * 4 - 1), 140, fill=255); m = m.resize((W, H), Image.LANCZOS)
for r, t in enumerate(('Now', 'Proposed')):
    y = r * (H + 124 + 40); cap_(S, t, G, y + 88)
    for i, f in enumerate(F): S.paste(Image.open(OUT9 + NEW[i] if r and i in NEW else NOW + 'app-store/' + f + '.png').convert('RGB').resize((W, H), Image.LANCZOS), (G + i * (W + B), y + 124), m)
S.save(OUT9 + 'ba-store-row.png'); print(S.size)

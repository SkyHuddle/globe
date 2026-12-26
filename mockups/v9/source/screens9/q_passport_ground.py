"""ground-test: the open Overview on three grounds, side by side: near-black (the Map and Places ground), the violet it stood on until v8, and the navy with its glow that the owner chose."""
from q_passport_common import *
from q_passport_2 import overview
from PIL import Image
if __name__ == '__main__':
    G = (('Near-black (Map, Places)', GROUND), ('Violet (until v8)', 0xFF1B1444), ('Navy with a glow (chosen)', GROUND8)); I = []
    for i, (n, bg) in enumerate(G): end8(overview(bg), f'g{i}.png', SCR); I.append(Image.open(SCR + f'g{i}.png').convert('RGB'))
    W, H = 780, round(780 * 2622 / 1206); s = Screen((3 * W + 4 * 60) / 3, (H + 190) / 3, 3, bg=0xFF8C8E94)
    for i, a in enumerate(I): s.blit(np.asarray(a.resize((W, H), Image.LANCZOS)), (60 + i * (W + 60)) / 3, 20)
    for i, (n, bg) in enumerate(G): text(s, n, (60 + i * (W + 60)) / 3, H / 3 + 20 + 28, size=15, width='semiexpanded', weight='bold', color=INK)
    s.changed(); print(s.save(OUT8 + 'ground-test.png'))

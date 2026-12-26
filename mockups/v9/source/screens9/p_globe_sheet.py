"""p_globe_sheet.py ba-name.png folder/today.png after.png : today's screen and the proposed one side by side, 60 px of the app's ground, a caption above each."""
from p_globe_use import *
import skia, numpy as np
from u_kit import *
from PIL import Image
def sheet(out, now, new):
    W, H, G, CAP = 1206, 2622, 60, 54; top = G + 62 + 34; B = Image.new('RGB', (2 * W + 3 * G, top + H + G), (0x0B, 0x0C, 0x0E))
    for i, (f, w) in enumerate(((now, 'Now'), (new, 'Proposed'))):
        s = Screen(); ground(s); text(s, w, 10, 30, size=CAP / 3, width='normal', weight='semibold', color=WHITE); s.changed(); a = np.asarray(s.snapshot()[..., :3]); a = a[:180, :900]
        ink = np.where(np.abs(a.astype(int) - a[-1, -1]).max(-1) > 12); x0 = ink[1].min(); base = 90                                  # the caption's ink starts on the picture's edge
        x = G + i * (W + G); im = Image.open(f).convert('RGB'); assert im.size == (W, H), im.size
        B.paste(Image.fromarray(a[base - 48:base + 18, x0:x0 + 600]), (x, G)); B.paste(im, (x, top))
    B.save(out); print(out, B.size)
if __name__ == '__main__': sheet(OUT9 + sys.argv[1], '/mnt/project-files/mockups/v9/' + sys.argv[2], OUT9 + sys.argv[3])

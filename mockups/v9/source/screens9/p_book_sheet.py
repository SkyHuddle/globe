"""Sheets: columns of screens with a plain caption above each. sheet(out, [(caption, path), ...]); rows(out, [(caption, [paths])], scale)."""
import sys; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9']
import numpy as np
from PIL import Image
from kit.canvas import Screen
from kit.text import text
from u_kit import *
NOW = '/mnt/project-files/mockups/v9/'; G = 60; HEAD = 170
def rows(out, R_, scale=1.0):
    w, h = round(1206 * scale), round(2622 * scale); n = max(len(p) for _, p in R_); one = all(isinstance(t, str) for t, _ in R_)
    W = n * w + (n + 1) * G; H = len(R_) * (h + HEAD) + G; s = Screen(W / 3, H / 3, 3, bg=0xFF0B0C0E)
    for j, (cap, P) in enumerate(R_):
        y = j * (h + HEAD) + HEAD
        for i, p in enumerate(P):
            im = Image.open(p).convert('RGB'); im = im if scale == 1 else im.resize((w, h), Image.LANCZOS); s.blit(np.asarray(im), (G + i * (w + G)) / 3, y / 3)
        s.changed()
        for i, t in enumerate([cap] if isinstance(cap, str) else cap): text(s, t, (G + i * (w + G)) / 3, (y - 58) / 3, size=18, width='semiexpanded', weight='bold', color=0xFFFFFFFF)
    s.changed(); print(s.save(out), W, H)
def sheet(out, cols): rows(out, [([c for c, _ in cols], [p for _, p in cols])])

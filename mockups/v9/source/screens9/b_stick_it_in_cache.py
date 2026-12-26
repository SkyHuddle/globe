"""Render the Australia vinyl sticker once to the same cache format as the other nineteen."""
import sys; sys.path.insert(0, '/home/user/v2/stickers9')
import vinyl_oceania, skia
S, k = 300, 3; s = skia.Surface(S * k, S * k); cv = s.getCanvas(); cv.clear(0); cv.scale(k, k); vinyl_oceania.draw(cv, 'australia', S / 2, S / 2, 200)
s.makeImageSnapshot().save('/home/user/v2/out/v5/stick-it-in/st_australia.png', skia.kPNG)

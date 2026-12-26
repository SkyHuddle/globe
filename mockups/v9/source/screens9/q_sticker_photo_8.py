"""08 A share picture (1080 x 1920): the sticker and its other side, lying together, in the year pictures' own style (their figures, margins and foot).
08b The same for a story app: nothing to read under the top 250 px or the bottom 340 px, which that app covers with its own controls."""
from q_sticker_photo_common import *
import q_share_common as Q
def both(name, story=False):
    s = Q.canvas(COL['EU']); SH = Q.SHADE[COL['EU']]; Q.head_year(s, '2019', 'First visit', 'Stayed one coffee longer.', Q.INK, Q.STORY_DY * story); b = Back('portugal', 338, photo='tram')
    if story: b.t = (b.t[0], ''); w = wide(b.t[0], 'headline'); b.y1 = b.middle(w, w, one=True)[0]; b.keep = b.keep[:1]; b.img = b.make(True, None)      # smaller here: the cities would be under 11 pt on a phone, so the strip says only where and when
    (x, y, w), (u, v, z) = ((246, 386, 186), (114, 318, 168)) if story else ((224, 453, 240), (120, 280, 200))
    b.lay(s, x, y, 6, w / 338, shade=SH, deep=1.)               # the photo first: the front may lie on its corner, but nothing lies on the country's name
    Q.stick(s.c, 'portugal', u, v, z, -7, 3, shade=SH); s.changed(); Q.foot(s, f'{len(b.cities)} cities so far', 'Skyler', Q.INK, Q.INK, Q.STORY_FOOT if story else Q.FOOT_Y); print(s.save(OUTP + name))
if __name__ == '__main__': both('08-share-both.png'); both('08b-share-both-story.png', True)

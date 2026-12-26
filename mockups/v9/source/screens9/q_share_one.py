"""picture-one-sticker: what "Share sticker" gives you, a sticker with nothing round it, laid on your own photo (a stand-in picture)."""
from q_share_common import *
a = Image.open('/home/user/v2/assets/photos2/viewpoint-dusk.png').convert('RGB').crop((0, 420, 1206, 420 + 2144)).resize((1080, 1920), Image.LANCZOS)
s = canvas(0xFF000000); s.blit(np.asarray(a)); stick(s.c, 'portugal', 122, 512, 186, -7, 3, shade=0xFF080414, lift=1.1, deep=1.25); s.changed(); print(s.save(OUT + 'picture-one-sticker.png'))

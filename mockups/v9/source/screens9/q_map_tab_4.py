"""Map tab 4: the moment "23 states" is tapped. A pressed capsule under the number, the other two counts step back, and on the ball only the 23 states stay lit.
The markers fade for this moment, so that nothing stands on the states being counted. Then the passport's states page opens."""
from q_map_tab_common import *
from w_first_launch_common import DIM
if __name__ == '__main__':
    s = globe_screen(counts=None, markers=None); g = s.globe; x0, y0, x1, y1 = g._ground()['box']; m = np.zeros((2622, 1206), np.float32)
    for k in STATES: m[y0:y1, x0:x1] = np.maximum(m[y0:y1, x0:x1], g._cover(g._path(q_globe._state_rings(k))))
    edge = np.clip(ndi.gaussian_filter(m, 2.2) * 2.2, 0, 1); glow = np.clip(ndi.gaussian_filter(m, 20) * 1.3, 0, 1) * (1 - edge)
    a = s.snapshot()[..., :3].astype(np.float32); step_back(s, 1., keep=edge, stay=a + (255 - a) * .07); dim = s.snapshot()[..., :3].astype(np.float32)      # every other land takes its evening colour, never brick or brown
    dim = dim + (np.float32([255, 106, 90]) - dim) * (glow * .20)[..., None]
    s.blit(np.clip(dim + .5, 0, 255).astype(np.uint8), 0, 0); s.changed()
    wheel_button(s); s.c.drawPath(capsule(201 - 54, 58, 108, 68), paint(WHITE, .20)); s.changed(); counts_row(s, colors=(DIM, WHITE, DIM)); chrome(s, 0); save(s, OUT + '04-count.png')

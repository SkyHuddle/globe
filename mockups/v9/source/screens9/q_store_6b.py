"""Store 6: Watch your years fill in. The ball of year-wheel/03 (Brazil pouring in, 2022) inside the phone, and the new
wheel, drawn by its own code, wider than the phone. Its white foot is cut to the smaller ball it holds here. flock /tmp/globe.lock python3 screens9/q_store_6b.py"""
import q_year_wheel_3 as W3
import q_year_wheel_common as YW
from q_store_common import *
K = 1.15                                                     # the wheel against its size on the screen; the phone stands at .776


def screen():
    s, n = W3.scene(); assert n[:2] == [13, 23]; YW.counts_row(s, n); YW.line(s, [(YW.NAME[k], 1) for k in YW.new_in(W3.Y)], over=f'New in {W3.Y}'); YW.closer(s); YW.status_bar(s); s.changed()
    f = SCR + 'screen-6b.png'; s.save(f); return f


if __name__ == '__main__':
    s = page(COL['NA'], ('Watch your', 'years fill in.')); pt, z = phone(s, screen()); c = s.c; low = YW.BY + YW.BR; x, y = pt(YW.BX, low); cy = y + (YW.CY - low) * K; R = (YW.R1 + YW.BEZ) * K
    c.drawCircle(x, cy + 6, R + 3, paint(0xFF2B0A06, .42, blur=16)); YW.BR = YW.BR * z / K; YW.BY = low - YW.BR      # the ball as the wheel's foot sees it
    c.save(); c.translate(x, y); c.scale(K, K); c.translate(-YW.BX, -low); YW.dial(s, YW.YEARS.index(2022), YW.slots(), level=.5); YW.key(s, on=True, cy=YW.CY - 50); c.restore(); s.changed(); print('wheel centre', x, cy, 'radius', R)
    done(s, '06-watch-your-years.png')

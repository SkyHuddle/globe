"""widgets/01 with the one continent bar (p_store_bar.bar) in place of the loose capsules, and the share picture at its size in share/01."""
import runpy
import q_widgets_common as W
import p_store_bar as B
from p_store_lib import *
def band(s, x, y, w, h, gap=2, r=3, line=None): k = {14: 16, 7: 11}[h]; B.bar(s, x - 1, y + h / 2 - k / 2, w + 2, k, shade=0xFF000000 if not line else 0xFF2A1F08)
W.band = band; W.OUT = OUT9 + '_w'; import os; os.makedirs(OUT9, exist_ok=True)
runpy.run_path('/home/user/v2/screens9/q_widgets_1.py', run_name='__main__')
os.replace(OUT9 + '_w01-home-screen.png', OUT9 + 'after-bar-widgets.png'); ba_sheet(NOW + 'widgets/01-home-screen.png', OUT9 + 'after-bar-widgets.png', 'ba-bar-widgets.png')

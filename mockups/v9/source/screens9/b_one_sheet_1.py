"""One sheet 1: home, the sheet at rest."""
from b_one_sheet_common import *
s = globe_screen(); wheel_button(s); sheet(s, 'rest'); save(s, OUT + '01-home.png')

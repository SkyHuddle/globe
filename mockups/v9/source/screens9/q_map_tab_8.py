"""Map tab 8: December. The home screen with one quiet message; it opens the year's share picture. The figures are the sample data's own: no new US state in 2026."""
from q_map_tab_common import *
if __name__ == '__main__':
    s = home(); toast(s, 'Your 2026 is ready', '6 countries · 23 cities', 'chevron'); chrome(s, 0); save(s, OUT + '08-your-year.png')

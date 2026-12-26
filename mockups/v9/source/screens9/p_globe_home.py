"""map-tab/01-home on the lit globe and sky."""
from p_globe_use import *
from q_map_tab_common import *
if __name__ == '__main__': s = home(); chrome(s, 0); save(s, sys.argv[1] if len(sys.argv) > 1 else OUT9 + 'after-01-home.png')

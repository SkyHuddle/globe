"""The three tabs side by side, in the style of screens/v3_board.py.   cd /home/user/v2 && python3 screens/v3_tabs_board.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
from screens import v3_board as v

v.ALL = [('01-map', 'Map'), ('06-places', 'Places'), ('02-passport', 'Passport')]

if __name__ == '__main__':
    v.main(sys.argv[1] if len(sys.argv) > 1 else v.V3 + '00-tabs.png')

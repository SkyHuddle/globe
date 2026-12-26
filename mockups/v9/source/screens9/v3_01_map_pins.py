"""Version 3, the Map screen with pins only, no stickers.  python3 /home/user/v2/screens9/v3_01_map_pins.py [out.png]"""
import sys; sys.path.insert(0, '/home/user/v2')
from screens import v3_01_map_refined as m

# base() only draws names in PINS, so the four former sticker places join the list
m.PINS = list(m.PINS) + [i[1] for i in m.STICKERS]

if __name__ == '__main__':
    m.main(sys.argv[1] if len(sys.argv) > 1 else m.OUT, items=[])

"""Import FIRST: every later `import q_globe` / `from q_globe import *` in this process gets the proposed globe (p_globe_globe.py)."""
import sys; sys.dont_write_bytecode = True; sys.path[:0] = ['/home/user/v2', '/home/user/v2/screens9', '/home/user/v2/stickers9']
import p_globe_globe as QG
sys.modules['q_globe'] = QG
OUT9 = '/home/user/v2/out/v9t/globe/'

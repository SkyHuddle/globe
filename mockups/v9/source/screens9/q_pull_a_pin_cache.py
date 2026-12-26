"""Pull a pin, v8: every globe this flow needs, one after the other, once.   flock /tmp/globe.lock python3 screens/q_pull_a_pin_cache.py"""
from q_pull_a_pin_common import *
from b_common import _free
from q_pull_a_pin_7 import DATE, PICKED
for cam, *x in ((LANDED,), (LANDED, 'AUS'), (CROSSING,), (CLOSE,), (DATE, 'AUS'), (PICKED, 'AUS')): g, a = globe(cam, *x); print(cam['radius'], x, a.shape, flush=True); _free()
